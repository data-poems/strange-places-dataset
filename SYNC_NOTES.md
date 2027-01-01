# Sync Notes

## Locations

1. **~/datasets/strange-places-mysterious-phenomena/** (master)
   - Source: HuggingFace clone
   - File: `strange_places_v6.0.json` (330,386 records, 103 MB)
   - Keep synced with HuggingFace

2. **~/html/datavis/data_trove/published/hf/strange-places-mysterious-phenomena/**
   - Purpose: Data trove catalog entry
   - Should have: README.md + full dataset file
   - Update when HuggingFace updates

3. **~/html/datavis/interactive/strange-places/data/phenomena.json**
   - Purpose: Optimized for web visualization
   - File: 27MB processed version
   - Manually updated as needed for viz

## When to Update

- HuggingFace updated → clone to ~/datasets/ → copy to data_trove
- Interactive viz needs refresh → process dataset → update phenomena.json

## Publishing

`python3 build/stage_release.py` checks the data and writes `dist/huggingface/` and `dist/kaggle/`. Upload from those folders only.

- Hugging Face: upload the folder and delete `strange_places_v5.2.json`, `HUGGINGFACE_README.md`, `SYNC_NOTES.md` and `dataset-metadata.json` from the repository.
- Kaggle: a new version carries the files. The title, license and tags change only with a separate `kaggle datasets metadata --update`.
