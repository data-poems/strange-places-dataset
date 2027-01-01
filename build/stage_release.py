#!/usr/bin/env python3
"""Check v6.0 and write the upload folders dist/huggingface and dist/kaggle."""
import collections
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = "strange_places_v6.0.json"
FOLDERS = {
    "huggingface": {DATA: DATA, "HUGGINGFACE_README.md": "README.md",
                    "LICENSE.md": "LICENSE.md", "demo_notebook.ipynb": "demo_notebook.ipynb"},
    "kaggle": {DATA: DATA, "dataset-metadata.json": "dataset-metadata.json",
               "LICENSE.md": "LICENSE.md"},
}


def check(ok, message):
    if not ok:
        raise SystemExit(f"Stopped: {message}")


def main():
    rows = json.loads((ROOT / DATA).read_text(encoding="utf-8"))
    summary = json.loads((ROOT / "build" / "summary_v6.json").read_text())
    counts = collections.Counter(r["category"] for r in rows)
    check(len(rows) == summary["records"], "record count differs from summary_v6.json")
    check(counts == {k: v["records"] for k, v in summary["categories"].items()},
          "category counts differ from summary_v6.json")
    check(all(abs(r["latitude"]) <= 90 and abs(r["longitude"]) <= 180 for r in rows),
          "a record has coordinates out of range")
    check(len({json.dumps(r, sort_keys=True) for r in rows}) == len(rows), "a record repeats")
    check("megalithic_portal" not in counts, "Megalithic Portal records are present")

    meta = json.loads((ROOT / "dataset-metadata.json").read_text(encoding="utf-8"))
    card = (ROOT / "HUGGINGFACE_README.md").read_text(encoding="utf-8")
    check(6 <= len(meta["title"]) <= 50, "Kaggle title must be 6 to 50 characters")
    check(20 <= len(meta["subtitle"]) <= 80, "Kaggle subtitle must be 20 to 80 characters")
    check([l["name"] for l in meta["licenses"]] == ["ODbL-1.0"], "Kaggle license is not ODbL-1.0")
    check(1 <= len(meta["keywords"]) <= 5, "Kaggle needs 1 to 5 keywords")
    check("\nlicense: odbl\n" in card and "CC-BY" not in card, "Hugging Face license is not ODbL")
    for key, n in counts.items():
        line = f"`{key}` | {n:,} |"
        check(line in card and line in meta["description"], f"a page has the wrong count for {key}")

    for folder, files in FOLDERS.items():
        out = ROOT / "dist" / folder
        shutil.rmtree(out, ignore_errors=True)
        out.mkdir(parents=True)
        for source, target in files.items():
            shutil.copyfile(ROOT / source, out / target)
        print(f"dist/{folder}: {', '.join(sorted(files.values()))}")


if __name__ == "__main__":
    main()
