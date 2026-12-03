#Exercise 1: Title validator

def valid_title(text):
    length = len(text.strip())
    return 1 <= length <= 160

print(valid_title("   "))      # False
print(valid_title("a" * 160))  # True
print(valid_title("a" * 161))  # False