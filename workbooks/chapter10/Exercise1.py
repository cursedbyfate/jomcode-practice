#Exercise 1: Store a draft

import json
from pathlib import Path
from tempfile import TemporaryDirectory

post = {
    "title": "Berita Hari Ini ✨",
    "image": None,
}

with TemporaryDirectory() as folder:
    draft_path = Path(folder) / "draft.json"

    # Write JSON with UTF-8 and ensure_ascii=False so Unicode text stays readable
    draft_path.write_text(json.dumps(post, ensure_ascii=False, indent=2), encoding="utf-8")

    # Read back and parse JSON
    loaded_post = json.loads(draft_path.read_text(encoding="utf-8"))

assert loaded_post["title"] == "Berita Hari Ini ✨"
assert loaded_post["image"] is None

print("Title verified:", loaded_post["title"])
print("Image value:", loaded_post["image"])