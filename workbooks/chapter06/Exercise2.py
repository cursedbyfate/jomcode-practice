#Exercise 2: Author counts

authors = ["Ada", "Lin", "Ada"]
counts = {}

for author in authors:
    counts[author] = counts.get(author, 0) + 1

print(counts)