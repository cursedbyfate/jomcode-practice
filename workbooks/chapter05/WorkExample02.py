#Work example 2: A post dictionary

post = {"id": "p1", "title": "Hello"}
post["title"] = "Updated"
print(post["title"])
print(post.get("image_path"))
print("title" in post)
