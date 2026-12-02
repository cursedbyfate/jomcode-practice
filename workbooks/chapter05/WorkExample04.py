#Work example 4: Copies and shared references

post = {"title": "Original"}
alias = post
copy = post.copy()
alias["title"] = "Changed"
print(post["title"])
print(copy["title"])
