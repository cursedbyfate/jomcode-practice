#Work example 1: A reusable preview

def preview(text, limit=5):
    return text.strip()[:limit]

print(preview(" Hello world "))
print(preview(" Hello world ", limit=8))
