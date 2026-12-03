#Work example 1: Import a standard module

from pathlib import Path
path = Path("posts") / "draft.json"
print(path.name)
print(path.suffix)
