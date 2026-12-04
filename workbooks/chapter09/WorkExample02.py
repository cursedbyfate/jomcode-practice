#Work example 2: Raise a useful error

def clean_title(text):
    title = text.strip()
    if not title:
        raise ValueError("Title is required")
    return title

try:
    clean_title("   ")
except ValueError as error:
    print(error)
