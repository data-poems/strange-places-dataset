#!/usr/bin/env python3
"""Build Strange Places v6.0 from v5.2.

v6.0 removes text and records taken from sites that do not license reuse,
credits each category to the source it really came from, and repairs fields
that v5.2 carried broken.

Inputs
  --v52 PATH              strange_places_v5.2.json (the file at commit e8d20ed)
  build/raw/osm_*.json    Overpass responses written by build/fetch_osm.py
  build/raw/usgs_volcanoes.json
                          https://volcanoes.usgs.gov/hans-public/api/volcano/getUSVolcanoes
  build/raw/ne_10m_admin_0_countries.geojson
                          Natural Earth 1:10m countries (public domain)
  build/sources/meteorite_landings.csv
                          NASA Open Data Portal "Meteorite Landings" (the
                          Meteoritical Society's catalog), a 2015 export with
                          the columns this build uses. Supplies the mass that
                          v5.2 had lost. NASA no longer serves the table.

Outputs
  strange_places_v6.0.json
  build/summary_v6.json   counts the README quotes

Run with the project environment: build/.venv/bin/python build/build_v6.py --v52 PATH

--named-burial-mounds-only drops the burial mounds that have no name in
OpenStreetMap (most of the category).
"""
import argparse, collections, csv, datetime, hashlib, json, pathlib, re

import shapely
from shapely.geometry import shape

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "build" / "raw"
OSM_SOURCE = "OpenStreetMap contributors"

# layer -> (label used in the description, name for an unnamed feature)
OSM_LAYERS = {
    "osm_megaliths": ("Megalith", "Unnamed Megalith"),
    "osm_burial_mounds": ("Burial mound", "Unnamed Burial Mound"),
    "osm_hill_forts": ("Hill fort", "Unnamed Hill Fort"),
    "osm_petroglyphs": ("Rock carving", "Unnamed Rock Carving"),
    "osm_rune_stones": ("Rune stone", "Unnamed Rune Stone"),
}
RENAMED = {"noaa_thermal_springs": "osm_hot_springs", "noaa_shipwrecks": "osm_shipwrecks"}


def label(value):
    return value.replace("_", " ").strip().capitalize()


def osm_rows(category):
    kind, unnamed = OSM_LAYERS[category]
    data = json.loads((RAW / f"{category}.json").read_text())
    rows = []
    for el in data["elements"]:
        tags = el.get("tags", {})
        lat = el.get("lat", el.get("center", {}).get("lat"))
        lon = el.get("lon", el.get("center", {}).get("lon"))
        if lat is None or lon is None:
            continue
        description = kind
        if category == "osm_megaliths" and tags.get("megalith_type"):
            description = label(tags["megalith_type"].split(";")[0])
        row = {
            "latitude": lat,
            "longitude": lon,
            "name": tags.get("name") or tags.get("name:en") or unnamed,
            "description": description,
            "category": category,
            "date": None,
            "country": None,
            "osm_id": el["id"],
            "osm_type": el["type"],
            "source": OSM_SOURCE,
        }
        for tag, field in (("megalith_type", "megalith_type"), ("wikidata", "wikidata"),
                           ("wikipedia", "wikipedia"), ("heritage", "heritage")):
            if category != "osm_megaliths" and tag == "megalith_type":
                continue
            if tags.get(tag):
                row[field] = tags[tag]
        rows.append(row)
    return rows, data["osm3s"]["timestamp_osm_base"]


def assign_countries(rows):
    """ISO 3166-1 alpha-2 code by location, from Natural Earth 1:10m boundaries."""
    features = json.loads((RAW / "ne_10m_admin_0_countries.geojson").read_text())["features"]
    geoms, codes = [], []
    for f in features:
        p = f["properties"]
        code = p.get("ISO_A2_EH") if p.get("ISO_A2_EH") not in (None, "-99") else p.get("ISO_A2")
        if code in (None, "-99"):
            continue
        geoms.append(shape(f["geometry"]))
        codes.append(code)
    tree = shapely.STRtree(geoms)
    points = shapely.points([r["longitude"] for r in rows], [r["latitude"] for r in rows])
    hit = {}
    for pi, gi in zip(*tree.query(points, predicate="within")):
        hit.setdefault(int(pi), codes[int(gi)])
    missing = [i for i in range(len(rows)) if i not in hit]
    if missing:  # coast and small islands: nearest country within about 5 km
        near = tree.query_nearest(points[missing], max_distance=0.05)
        for qi, gi in zip(*near):
            hit.setdefault(missing[int(qi)], codes[int(gi)])
    for i, r in enumerate(rows):
        r["country"] = hit.get(i)
    return len(hit)


def volcano_rows():
    rows = []
    for v in json.loads((RAW / "usgs_volcanoes.json").read_text()):
        elev = v.get("elevation_meters")
        parts = [v["region"]] if v.get("region") else []
        if elev is not None:
            parts.append(f"elevation {elev} m")
        if v.get("nvews_threat"):
            parts.append(v["nvews_threat"])
        rows.append({
            "latitude": v["latitude"], "longitude": v["longitude"],
            "name": v["volcano_name"], "description": "; ".join(parts),
            "category": "usgs_volcanoes", "date": None, "country": "US",
            "elevation_m": elev, "region": v.get("region"),
            "threat_level": v.get("nvews_threat") or None,
            "usgs_volcano_number": v.get("vnum"),
        })
    return rows


def meteorite_masses():
    """name -> mass in grams (None where the catalog has none)."""
    path = ROOT / "build" / "sources" / "meteorite_landings.csv"
    with open(path, newline="", encoding="utf-8") as f:
        return {row["name"]: (float(row["mass_g"]) if row["mass_g"].strip() else None,
                              row["recclass"], row["fall"])
                for row in csv.DictReader(f)}


def plain(x):
    return f"{x:,.3f}".rstrip("0").rstrip(".")


def fix_existing(r, stats, masses):
    c = r["category"]
    if c == "megalithic_portal":
        stats["megalithic_portal rows removed"] += 1
        return None
    if c == "usgs_volcanoes":
        return None  # rebuilt from the USGS list
    if c in RENAMED:
        r["category"] = RENAMED[c]
        r["source"] = OSM_SOURCE
    elif c == "haunted_places":
        r["description"] = "Reported haunting"
        stats["haunted_places descriptions replaced"] += 1
    elif c == "bigfoot_sightings":
        number = re.match(r"Report (\d+):", r["name"]).group(1)
        cls = re.match(r"Class ([ABC])", r["description"])
        r["name"] = f"BFRO report {number}"
        r["report_number"] = int(number)
        r["report_class"] = cls.group(1) if cls else None
        r["description"] = f"Class {cls.group(1)}" if cls else ""
        stats["bigfoot_sightings titles removed"] += 1
    elif c == "ufo_sightings":
        parts = []
        if r.get("shape"):
            parts.append(f"Shape: {r['shape']}")
        if r.get("duration_seconds") is not None:
            parts.append(f"duration: {r['duration_seconds']:g} s")
        r["description"] = "; ".join(parts)
        stats["ufo_sightings summaries removed"] += 1
    elif c == "usgs_earthquakes":
        ms = int(r["date"].split("-")[0])
        when = datetime.datetime.fromtimestamp(ms / 1000, tz=datetime.timezone.utc)
        r["date"] = when.strftime("%Y-%m-%d")
        r["time_utc"] = when.strftime("%Y-%m-%dT%H:%M:%SZ")
        stats["usgs_earthquakes dates repaired"] += 1
    elif c == "nasa_meteorites":
        fall = "Fell" if r.get("fall_type") == "Fell" else "Found"
        mass, recclass, catalog_fall = masses[r["name"]]
        assert recclass == r["meteorite_class"] and catalog_fall == r["fall_type"], r["name"]
        r["mass_g"] = mass
        size = ""
        if mass:
            size = f" Mass: {plain(mass / 1000)} kg." if mass >= 1000 else f" Mass: {plain(mass)} g."
            stats["nasa_meteorites mass restored"] += 1
        r["description"] = f"Meteorite {r['name']} - {r['meteorite_class']}.{size} {fall}."
        stats["nasa_meteorites descriptions repaired"] += 1
    elif c == "nasa_fireballs" and "None" in r["description"]:
        r["description"] = "Peak brightness altitude not reported"
        stats["nasa_fireballs descriptions repaired"] += 1
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--v52", required=True)
    ap.add_argument("--named-burial-mounds-only", action="store_true")
    args = ap.parse_args()

    v52_bytes = pathlib.Path(args.v52).read_bytes()
    old = json.loads(v52_bytes)
    stats = collections.Counter()
    masses = meteorite_masses()
    fixed = [r for r in (fix_existing(r, stats, masses) for r in old) if r is not None]
    # Rows that repeat another row exactly carry nothing: 535 came that way from
    # the sources, and the rest became identical when the report text was removed.
    seen_rows, out = set(), []
    for r in fixed:
        key = json.dumps(r, sort_keys=True)
        if key in seen_rows:
            stats[f"repeated rows removed: {r['category']}"] += 1
            continue
        seen_rows.add(key)
        out.append(r)

    volcanoes = volcano_rows()
    out.extend(volcanoes)

    seen, new_rows, pulled = set(), [], {}
    for category in OSM_LAYERS:
        rows, stamp = osm_rows(category)
        pulled[category] = stamp
        for r in rows:
            if (args.named_burial_mounds_only and category == "osm_burial_mounds"
                    and r["name"].startswith("Unnamed")):
                stats["unnamed burial mounds left out"] += 1
                continue
            key = (r["osm_type"], r["osm_id"])
            if key not in seen:
                seen.add(key)
                new_rows.append(r)
    with_country = assign_countries(new_rows)
    out.extend(new_rows)

    # checks
    cats = collections.Counter(r["category"] for r in out)
    assert "megalithic_portal" not in cats and not any(k.startswith("noaa_thermal") for k in cats)
    assert {r["description"] for r in out if r["category"] == "haunted_places"} == {"Reported haunting"}
    assert all(re.fullmatch(r"BFRO report \d+", r["name"]) for r in out if r["category"] == "bigfoot_sightings")
    assert all(re.fullmatch(r"\d{4}-\d\d-\d\d", r["date"]) for r in out if r["category"] == "usgs_earthquakes")
    assert all(-90 <= r["latitude"] <= 90 and -180 <= r["longitude"] <= 180 for r in out)
    assert not any("Unknown" in r["name"] for r in volcanoes)
    assert len({json.dumps(r, sort_keys=True) for r in out}) == len(out)

    target = ROOT / "strange_places_v6.0.json"
    target.write_text(json.dumps(out, ensure_ascii=False))

    named = collections.Counter()
    for r in out:
        if r["name"] and not r["name"].startswith("Unnamed"):
            named[r["category"]] += 1
    summary = {
        "version": "6.0",
        "records": len(out),
        "categories": {k: {"records": n, "named": named[k]} for k, n in cats.most_common()},
        "largest_category_share": round(max(cats.values()) / len(out), 3),
        "v52_sha256": hashlib.sha256(v52_bytes).hexdigest(),
        "v52_records": len(old),
        "changes": dict(stats),
        "osm_layers_fetched": pulled,
        "new_osm_rows": len(new_rows),
        "new_osm_rows_with_country": with_country,
        "usgs_volcanoes": len(volcanoes),
    }
    (ROOT / "build" / "summary_v6.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
