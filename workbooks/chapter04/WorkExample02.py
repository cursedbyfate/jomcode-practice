#Work Example 02: Choose one status

views = 25
if views == 0:
    label = "New"
elif views < 100:
    label = "Growing"
else:
    label = "Popular"
print(label)