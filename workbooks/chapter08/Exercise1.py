#Exercise 1: Typed sumary

def post_summary(post: dict[str, str]) -> str:
    return post["title"].strip()

post = {"title": " Hi "}
print(post_summary(post))  # Hi
print(post)                # {'title': ' Hi '}