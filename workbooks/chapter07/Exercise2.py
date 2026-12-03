#Exercise 2: Safe list default

def add_title(title, titles=None):
    if titles is None:
        titles = []
    titles.append(title)
    return titles

print(add_title("Post 1"))
print(add_title("Post 2"))

my_list = ["Intro"]
print(add_title("Post 3", my_list))