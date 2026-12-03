#Work example 3: Annotations and optional values

def image_label(path: str | None) -> str:
    return "No image" if path is None else path

print(image_label(None))
print(image_label("a/photo.png"))

