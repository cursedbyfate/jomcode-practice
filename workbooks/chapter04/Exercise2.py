#Exercise 2: Image size decision

max_bytes = 5 * 1024 * 1024

size_bytes = None
if size_bytes is None:
    print("Missing")
elif size_bytes <= max_bytes:
    print("Acceptable")
else:
    print("Too large")

size_bytes = 5 * 1024 * 1024
if size_bytes is None:
    print("Missing")
elif size_bytes <= max_bytes:
    print("Acceptable")
else:
    print("Too large")

size_bytes = 5 * 1024 * 1024 + 1
if size_bytes is None:
    print("Missing")
elif size_bytes <= max_bytes:
    print("Acceptable")
else:
    print("Too large")
