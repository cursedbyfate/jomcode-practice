#Work example2: A class and instance

class Post:
    def __init__(self, title: str):
        self.title = title.strip()

    def preview(self) -> str:
        return self.title[:5]

post = Post(" Hello world ")
print(post.preview())
