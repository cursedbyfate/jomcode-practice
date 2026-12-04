#Work example 4: Check the active interpreter

import sys
from importlib.metadata import PackageNotFoundError, version
print(sys.executable)
try:
	print(version("fastapi"))
except PackageNotFoundError:
	print("FastAPI is not installed in this interpreter")