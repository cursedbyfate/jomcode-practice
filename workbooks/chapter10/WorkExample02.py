#Work example 2: A temporary text file

from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as folder:
    path = Path(folder) / "draft.txt"
    with path.open("w", encoding="utf-8") as file:
     file.write("Hello, JomCode")
    print(path.read_text(encoding="utf-8"))