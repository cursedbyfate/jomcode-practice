#Exercise 1: Nonnegative counts

def parse_nonnegative_count(text: str) -> int | None:
    try:
        value = int(text)
    except ValueError:
        return None

    if value < 0:
        return None

    return value


print(parse_nonnegative_count("0"))    # 0
print(parse_nonnegative_count("-1"))   # None
print(parse_nonnegative_count("abc"))  # None