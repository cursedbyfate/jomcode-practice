#Exercise 1: Search titles

titles = ["Python Tips", "Git Basics", "HTML Guide"]
search = "py"

matches = []
for title in titles:
    if search.lower() in title.lower():
        matches.append(title)

print(matches)