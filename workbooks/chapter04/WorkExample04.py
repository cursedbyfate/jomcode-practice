#Work Example 04: Misiing and empty values

image_path = None
if image_path is None:
    print("No image")
    title = ""
    if not title:
        print("Blank title")
        print(image_path == title)
        