#Work example 3: Local scope

title = "Outside"
def label():
    title = "Indide"
    return title

print(label())
print(title)
