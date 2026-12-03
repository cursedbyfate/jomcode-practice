#Work examlpe 4: Totals and early exit

views = [3, 0, 7]
total = 0

for value in views:
    total += value

print(total)

for value in views:
    if value == 0:
        print("Unviewed post found")
        break
