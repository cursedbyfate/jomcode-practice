#Work example 2: Return several results

def clean_fields(title, body):
    return title.strip(), body.strip()

title, body = clean_fields(" Hi ", " Welcome ")
print(title)
print(body)
