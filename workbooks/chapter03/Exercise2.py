#Exercise 2: File-size report

email = "  Ada@Example.COM  "
size_bytes = 2500000
title = "  My  Story  "

clean_email = email.strip().lower()
size_mb = size_bytes / 1000000
clean_title = title.strip()

print(f"Email: {clean_email}")
print(f"Size: {size_mb} MB")
print(f"Title: {clean_title}")