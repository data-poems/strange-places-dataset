---
license: odbl
language:
  - en
tags:
  - geography
  - geospatial
  - archaeology
  - openstreetmap
  - meteorites
  - earthquakes
  - volcanoes
  - tornadoes
  - caves
  - megaliths
  - burial-mounds
  - shipwrecks
  - ghost-towns
  - ufo
  - bigfoot
  - haunted-places
pretty_name: Strange Places v6.0
size_categories:
  - 100K<n<1M
configs:
  - config_name: default
    data_files:
      - split: train
        path: strange_places_v6.0.json
---

# Strange Places v6.0

330,386 places and events with coordinates, in 18 categories: caves, burial mounds, megaliths, tornadoes, meteorites, ghost towns, shipwrecks, UFO reports and more. Every record comes from a named public source.

## Categories

| Category | Key | Records | Source |
|---|---|---|---|
| Tornadoes | `noaa_tornadoes` | 71,346 | NOAA |
| Caves | `osm_caves` | 70,242 | OpenStreetMap |
| UFO sightings | `ufo_sightings` | 60,107 | NUFORC |
| Meteorite landings | `nasa_meteorites` | 32,186 | NASA |
| Ghost towns | `osm_ghost_towns` | 18,154 | OpenStreetMap |
| Megaliths | `osm_megaliths` | 15,618 | OpenStreetMap |
| Storm events | `noaa_storm_events` | 14,731 | NOAA |
| Burial mounds | `osm_burial_mounds` | 14,608 | OpenStreetMap |
| Haunted places | `haunted_places` | 9,050 | Shadowlands Haunted Places Index |
| Hot springs | `osm_hot_springs` | 4,999 | OpenStreetMap |
| Hill forts | `osm_hill_forts` | 4,574 | OpenStreetMap |
| Bigfoot sightings | `bigfoot_sightings` | 3,797 | BFRO |
| Earthquakes | `usgs_earthquakes` | 3,741 | USGS |
| Shipwrecks | `osm_shipwrecks` | 3,653 | OpenStreetMap |
| Rock carvings | `osm_petroglyphs` | 2,051 | OpenStreetMap |
| Fireballs | `nasa_fireballs` | 863 | NASA |
| Rune stones | `osm_rune_stones` | 496 | OpenStreetMap |
| Volcanoes | `usgs_volcanoes` | 170 | USGS |

## Changes since v5.2

- The 60,028 Megalithic Portal records are gone. Five categories from OpenStreetMap take their place: megaliths, burial mounds, hill forts, rock carvings and rune stones.
- UFO, bigfoot and haunted-place rows no longer carry any report text. The dates, places and classifications remain.
- The license is now ODbL 1.0.
- Hot springs and shipwrecks are credited to OpenStreetMap, their real source, and their keys are now `osm_hot_springs` and `osm_shipwrecks`.
- Meteorite mass and volcano names are restored, and earthquake dates are repaired.
- 1,703 repeated rows were removed.

Code that reads the old keys `megalithic_portal`, `noaa_thermal_springs` or `noaa_shipwrecks` needs updating.

## Usage

```python
from datasets import load_dataset

places = load_dataset("lukeslp/strange-places-mysterious-phenomena", split="train")
megaliths = places.filter(lambda r: r["category"] == "osm_megaliths")
```

Or download the JSON file and read it directly:

```python
import json

with open("strange_places_v6.0.json", encoding="utf-8") as f:
    places = json.load(f)
```

`demo_notebook.ipynb` has worked examples.

## Fields

Every record has `category`, `latitude`, `longitude`, `name`, `description` and `date`. Other fields depend on the category:

- Ancient sites: `country`, `osm_id`, `osm_type` and, where mapped, `wikidata`, `wikipedia` and `heritage`
- UFO sightings: `city`, `state`, `shape`, `duration_seconds`
- Bigfoot sightings: `report_number`, `report_class`
- Meteorites: `mass_g`, `meteorite_class`, `fall_type`
- Earthquakes: `magnitude`, `depth_km`, `time_utc`
- Volcanoes: `elevation_m`, `region`, `threat_level`

## Limits

- OpenStreetMap coverage follows its mappers, so a dense region can mean more mapping, not more sites.
- UFO, bigfoot and haunted-place rows are reports, not confirmed events. They cover the United States and nearby, as do the NOAA and USGS rows.
- Burial mounds include only those with a name. OpenStreetMap maps about 92,000 more without one.
- `magnitude` is a number for earthquakes and text for tornadoes and storms. Filter by category before you use it.
- Dates come in the form each source uses, and some categories have none.

## License

The database is released under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/) because nine of its categories come from OpenStreetMap. If you publish something built from those categories, credit "© OpenStreetMap contributors" and share any database you derive from them under ODbL. NASA, NOAA and USGS records are public domain. [LICENSE.md](LICENSE.md) lists the terms for each source.

## Citation

```bibtex
@dataset{strange_places_mysterious_phenomena_2026,
  title = {Strange Places v6.0},
  author = {Steuber, Luke},
  year = {2026},
  url = {https://huggingface.co/datasets/lukeslp/strange-places-mysterious-phenomena}
}
```

## Links

- [Source and build script](https://github.com/data-poems/strange-places-dataset)
- [Kaggle copy](https://www.kaggle.com/datasets/lucassteuber/strange-places-mysterious-phenomena)
- [Strange Places Explorer](https://datapoems.io/datavis/interactive/strange-places/), an interactive United States map that draws on some of the same sources

By [Luke Steuber](https://lukesteuber.com)
