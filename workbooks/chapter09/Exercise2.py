#Exercise 2: Regression checks

def clean_title(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Title is required")
    if len(cleaned) > 160:
        raise ValueError("Title exceeds 160 characters")
    return cleaned


# 1. Normal title should succeed
normal = clean_title("  Hello JomCode  ")
assert normal == "Hello JomCode"

# 2. Invalid cases (blank and 161-character titles) should raise ValueError
invalid_titles = [
    "",
    "   ",
    "a" * 161,
]

for bad_title in invalid_titles:
    try:
        clean_title(bad_title)
        raise AssertionError(f"Expected ValueError for input length {len(bad_title)}")
    except ValueError:
        pass

print("Regression checks passed")