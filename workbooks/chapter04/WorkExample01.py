#Work Example 01: Title length rules

title = " Hello ".strip()
valid = 1 <= len(title) <= 160
if valid:
    print("Ready")
else:
    print("Check title")