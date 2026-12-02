# Exercise 1: Post summary 

title = "  My Story  "
views = "12"
extra_views = "8"
published = True
image_path = None

preview = title.strip()[:5]
total_views = int(views) + int(extra_views)

print(f"Preview: {preview}")
print(f"Total views: {total_views}")
print(f"Published: {published} | Image: {image_path}")

short_title = "  Go  "
print(f"Short preview: {short_title.strip()[:5]}")