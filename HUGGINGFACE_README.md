---
license: odbl
task_categories:
  - feature-extraction
language:
  - en
tags:
  - geography
  - ufos
  - meteorites
  - earthquakes
  - geospatial
  - phenomena
  - mapping
pretty_name: Strange Places v6.0
size_categories:
  - 100K<n<1M
---

# Strange Places v6.0

330K georeferenced places and events: caves, burial mounds, tornadoes, UFO reports, meteorites

330,386 georeferenced places and events from OpenStreetMap, NASA, NOAA and USGS, with dates and locations of UFO, bigfoot and haunted-place reports. Every record comes from a named public source.

Includes caves, burial mounds, megaliths, hill forts, rock carvings, rune stones, ghost towns, shipwrecks, hot springs, tornadoes, storms, earthquakes, volcanoes, meteorite landings, fireballs, UFO sightings, bigfoot reports and haunted places.

Released under the Open Database License 1.0. Nine categories are © OpenStreetMap contributors.

## Dataset Structure

See `demo_notebook.ipynb` for data exploration examples.

## Usage

```python
from datasets import load_dataset

# Load the dataset
dataset = load_dataset("lukeslp/strange-places-mysterious-phenomena")

# Or load from local files
import json
with open('strange_places_v6.0.json') as f:
    data = json.load(f)
```

## Citation

```bibtex
@dataset{strange_places_mysterious_phenomena_2026,
  title = {Strange Places v6.0},
  author = {Steuber, Luke},
  year = {2026},
  url = {https://huggingface.co/datasets/lukeslp/strange-places-mysterious-phenomena}
}
```


## Distribution

- **Kaggle**: [lucassteuber/strange-places-mysterious-phenomena](https://www.kaggle.com/datasets/lucassteuber/strange-places-mysterious-phenomena)

## Author

**Luke Steuber**
- Website: [lukesteuber.com](https://lukesteuber.com)
- Bluesky: [@lukesteuber.com](https://bsky.app/profile/lukesteuber.com)
- Email: luke@lukesteuber.com

## License

CC-BY-4.0
