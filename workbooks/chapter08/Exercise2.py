#Exercise 2: Client-shaped object

class Counter:
    def __init__(self) -> None:
        self.count = 0

    def increment(self) -> None:
        self.count += 1

counter_a = Counter()
counter_b = Counter()

counter_a.increment()

print(counter_a.count)  # 1
print(counter_b.count)  # 0