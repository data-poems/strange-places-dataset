---
license: odbl
task_categories:
  - feature-extraction
language:
  - en
tags:
  - earth-science
  - geography
  - geospatial
  - natural-disasters
  - archaeology
  - ufo
  - meteorites
  - caves
  - tornadoes
  - earthquakes
  - volcanoes
  - ghost-towns
  - megaliths
  - shipwrecks
  - bigfoot
  - haunted-places
pretty_name: Strange Places v6.0 - Real-World Mysterious Phenomena
size_categories:
  - 100K<n<1M
dataset_info:
  features:
    - name: category
      dtype: string
    - name: latitude
      dtype: float64
    - name: longitude
      dtype: float64
    - name: name
      dtype: string
    - name: description
      dtype: string
    - name: date
      dtype: string
  splits:
    - name: train
      num_examples: 330386
---

# Strange Places v6.0

[![License: ODbL 1.0](https://img.shields.io/badge/License-ODbL%201.0-lightgrey.svg)](LICENSE.md)
[![Records](https://img.shields.io/badge/Records-330%2C386-brightgreen)](https://github.com/lukeslp/strange-places-dataset)
[![Categories](https://img.shields.io/badge/Categories-18-blue)](https://github.com/lukeslp/strange-places-dataset)
[![HuggingFace](https://img.shields.io/badge/%F0%9F%A4%97-HuggingFace-yellow)](https://huggingface.co/datasets/lukeslp/strange-places-mysterious-phenomena)
[![Kaggle](https://img.shields.io/badge/Kaggle-Dataset-20BEFF)](https://www.kaggle.com/datasets/lucassteuber/strange-places-mysterious-phenomena)

330,386 georeferenced places and events: tornadoes, caves, burial mounds, UFO reports, meteorites, ghost towns, megaliths, shipwrecks and more. Every record comes from a named public source, listed below with its terms.

Part of the [Data Trove](https://dr.eamer.dev/datavis/data_trove/) collection at [dr.eamer.dev](https://dr.eamer.dev).

## What's Inside

- 330,386 records across 18 categories
- No two records are identical
- Every record has coordinates
- Largest category is 22% of the file
- Global coverage for the OpenStreetMap and NASA categories; United States and nearby for the NOAA, USGS, UFO, bigfoot and haunted-place categories

## Categories

| Category | Key | Count | Named | Source |
|----------|-----|-------|-------|--------|
| Tornadoes | `noaa_tornadoes` | 71,346 | | NOAA |
| Caves | `osm_caves` | 70,242 | 50,280 | OpenStreetMap |
| UFO Sightings | `ufo_sightings` | 60,107 | | NUFORC |
| Meteorite Landings | `nasa_meteorites` | 32,186 | | NASA |
| Ghost Towns | `osm_ghost_towns` | 18,154 | 15,877 | OpenStreetMap |
| Burial Mounds | `osm_burial_mounds` | 14,608 | 14,608 | OpenStreetMap |
| Megaliths | `osm_megaliths` | 15,618 | 10,938 | OpenStreetMap |
| Storm Events | `noaa_storm_events` | 14,731 | | NOAA |
| Haunted Places | `haunted_places` | 9,050 | | Shadowlands Index |
| Hot Springs | `osm_hot_springs` | 4,999 | 3,311 | OpenStreetMap |
| Hill Forts | `osm_hill_forts` | 4,574 | 3,575 | OpenStreetMap |
| Bigfoot Sightings | `bigfoot_sightings` | 3,797 | | BFRO |
| Earthquakes | `usgs_earthquakes` | 3,741 | | USGS |
| Shipwrecks | `osm_shipwrecks` | 3,653 | 1,469 | OpenStreetMap |
| Rock Carvings | `osm_petroglyphs` | 2,051 | 1,535 | OpenStreetMap |
| Fireballs | `nasa_fireballs` | 863 | | NASA |
| Rune Stones | `osm_rune_stones` | 496 | 343 | OpenStreetMap |
| Volcanoes | `usgs_volcanoes` | 170 | | USGS |

"Named" counts the OpenStreetMap features that carry a name. The rest are real mapped features called "Unnamed Cave", "Unnamed Burial Mound" and so on. Burial mounds are limited to the 14,608 that carry a name; OpenStreetMap maps about 92,000 more without one.

## Visualizations

I built several interactive visualizations using this data:

- [**Keep Looking**](https://dr.eamer.dev/datavis/poems/keep-looking/) -- a visual poem about UFO sightings and wonder
- [**Strange Places Explorer**](https://dr.eamer.dev/datavis/interactive/strange-places/) -- interactive map of all phenomena
- [**Big Foot**](https://dr.eamer.dev/datavis/poems/bigfoot/big-foot.html) -- BFRO sighting patterns

## Record Format

Every record has `category`, `latitude`, `longitude`, `name`, `description` and `date`. Other fields depend on the category.

```json
{
  "category": "osm_megaliths",
  "latitude": 51.1788293,
  "longitude": -1.8260749,
  "name": "Stonehenge",
  "description": "Stone circle",
  "date": null,
  "country": "GB",
  "osm_id": 37118074,
  "osm_type": "way",
  "source": "OpenStreetMap contributors",
  "megalith_type": "stone_circle",
  "wikidata": "Q39671",
  "wikipedia": "en:Stonehenge",
  "heritage": "1"
}
```

- The five ancient-site categories carry `country` (ISO 3166-1 alpha-2, assigned by location from Natural Earth 1:10m boundaries), `osm_id`, `osm_type` and, where OpenStreetMap has them, `wikidata`, `wikipedia` and `heritage`.
- UFO rows carry `city`, `state`, `shape` and `duration_seconds`. Bigfoot rows carry `report_number` and `report_class`. Neither carries the report text; look a report up at its source.
- Haunted-place rows carry the place name and coordinates only.
- Earthquake rows carry `date` and `time_utc`. Volcano rows carry `elevation_m`, `region`, `threat_level` and `usgs_volcano_number`.
- Meteorite rows carry `mass_g` (grams) for 32,050 of 32,186 meteorites. It is empty for 118 the catalog gives no mass for and 0 for 18 the catalog lists at zero.
- A row that repeated another row exactly was removed (1,703 rows). 535 came that way from the sources, among them one Alaska earthquake that USGS lists under two IDs. The rest were UFO and haunted-place rows that became identical once the report text was gone: UFO reports with the same date, place, shape and duration, and several entries for one haunted place.

## Usage

```python
import json

with open('strange_places_v6.0.json') as f:
    data = json.load(f)

print(f"Total: {len(data):,} records")

# Filter by category
megaliths = [r for r in data if r['category'] == 'osm_megaliths']
in_france = [r for r in megaliths if r.get('country') == 'FR']
```

## Sources & Licenses

The database is released under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/) because nine of its categories come from OpenStreetMap. If you publish something built from those categories, credit "© OpenStreetMap contributors" and keep it under ODbL. See [LICENSE.md](LICENSE.md).

| Source | Categories | Terms |
|--------|-----------|-------|
| OpenStreetMap | Burial mounds, caves, ghost towns, megaliths, hot springs, hill forts, shipwrecks, rock carvings, rune stones | ODbL 1.0, © OpenStreetMap contributors |
| NASA | Meteorites (the Meteoritical Society's catalog, from NASA's Open Data Portal), fireballs | Public domain |
| NOAA | Tornadoes, storm events | Public domain |
| USGS | Earthquakes, volcanoes | Public domain |
| NUFORC | UFO sightings | Date, place, shape and duration only; no report text |
| BFRO | Bigfoot sightings | Report number, class, date and location only; no report text |
| Shadowlands Haunted Places Index | Haunted places | Place name and location only; no report text |

`build/build_v6.py --named-burial-mounds-only` produces this file from v5.2 and the sources above. `build/sources/meteorite_landings.csv` is the copy of NASA's meteorite table that the mass values come from, kept here because NASA no longer serves it. `build/summary_v6.json` holds the counts quoted here.

## Versions

- **v6.0** (2026-12): Rights and accuracy release. Removed the Megalithic Portal records and all report text from the UFO, bigfoot and haunted-place rows. Added five ancient-site categories from OpenStreetMap. Credited hot springs and shipwrecks to OpenStreetMap, their real source. Restored volcano names and meteorite mass, repaired earthquake dates, removed repeated rows, and moved the license to ODbL 1.0. 330K records, 18 categories.
- **v5.2** (2026-02): Added bigfoot sightings (BFRO, 3,797) and haunted places (Shadowlands, 9,717). 354K records, 14 categories.
- **v5.1** (2026-01): Removed waterfalls (separate dataset), 341K records
- **v5.0** (2025-12): Added storm events, thermal springs
- **v4.0** (2025-11): Initial release

## Related

- [Data Trove](https://dr.eamer.dev/datavis/data_trove/) -- full dataset catalog
- [lukesteuber.com](https://lukesteuber.com) -- portfolio
- [Kaggle](https://www.kaggle.com/datasets/lucassteuber/strange-places-mysterious-phenomena)
- [HuggingFace](https://huggingface.co/datasets/lukeslp/strange-places-mysterious-phenomena)

## Author

[Luke Steuber](https://lukesteuber.com) -- [@lukesteuber.com](https://bsky.app/profile/lukesteuber.com) on Bluesky

## Structured Data (JSON-LD)

```json
{
  "@context": "https://schema.org",
  "@type": "Dataset",
  "name": "Strange Places v6.0",
  "description": "330,386 georeferenced places and events from OpenStreetMap, NASA, NOAA and USGS, with dates and locations of UFO, bigfoot and haunted-place reports.",
  "url": "https://www.kaggle.com/datasets/lucassteuber/strange-places-mysterious-phenomena",
  "sameAs": "https://huggingface.co/datasets/lukeslp/strange-places-mysterious-phenomena",
  "license": "https://opendatacommons.org/licenses/odbl/1-0/",
  "creator": {
    "@type": "Person",
    "name": "Luke Steuber",
    "url": "https://lukesteuber.com"
  },
  "keywords": ["UFO", "bigfoot", "haunted places", "caves", "megaliths", "burial mounds", "hill forts", "ghost towns", "meteorites", "earthquakes", "volcanoes", "tornadoes", "geospatial", "mysterious phenomena"],
  "temporalCoverage": "1950/2026",
  "spatialCoverage": {
    "@type": "Place",
    "name": "Global"
  },
  "distribution": [
    {
      "@type": "DataDownload",
      "encodingFormat": "application/json",
      "contentUrl": "https://www.kaggle.com/datasets/lucassteuber/strange-places-mysterious-phenomena"
    }
  ]
}
```
