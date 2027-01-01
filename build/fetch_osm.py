#!/usr/bin/env python3
"""Fetch the OpenStreetMap ancient-site layers used by Strange Places v6.

Writes one raw Overpass response per layer to build/raw/ (not committed).
Data (c) OpenStreetMap contributors, ODbL 1.0.
"""
import json, pathlib, sys, time, urllib.parse, urllib.request

LAYERS = {
    "osm_megaliths": 'nwr["archaeological_site"="megalith"];',
    "osm_burial_mounds": 'nwr["archaeological_site"="tumulus"];',
    "osm_hill_forts": 'nwr["fortification_type"="hill_fort"];',
    "osm_petroglyphs": 'nwr["archaeological_site"="petroglyph"];',
    "osm_rune_stones": 'nwr["historic"="rune_stone"];',
}
ENDPOINTS = ["https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter"]
RAW = pathlib.Path(__file__).parent / "raw"
UA = {"User-Agent": "strange-places-dataset-build/6.0"}

def fetch(query):
    body = urllib.parse.urlencode({"data": f"[out:json][timeout:600];({query});out center tags;"}).encode()
    last = None
    for attempt in range(4):
        for ep in ENDPOINTS:
            try:
                raw = urllib.request.urlopen(urllib.request.Request(ep, data=body, headers=UA), timeout=700).read()
                data = json.loads(raw)
                if "elements" in data and not data.get("remark"):
                    return data
                last = data.get("remark")
            except Exception as e:  # network or gateway error: try the next endpoint
                last = str(e)[:120]
            time.sleep(10)
    raise SystemExit(f"fetch failed: {last}")

if __name__ == "__main__":
    RAW.mkdir(exist_ok=True)
    for name, q in LAYERS.items():
        out = RAW / f"{name}.json"
        if out.exists() and "--force" not in sys.argv:
            print(name, "cached"); continue
        data = fetch(q)
        out.write_text(json.dumps(data))
        print(name, len(data["elements"]), data.get("osm3s", {}).get("timestamp_osm_base"), flush=True)
        time.sleep(5)
