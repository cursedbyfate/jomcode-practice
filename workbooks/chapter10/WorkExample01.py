#Work example 1: JSON round trip

import json
post = {"title": "Hello", "image": None}
encoded = json.dumps(post)
decoded = json.loads(encoded)
print(encoded)
print(decoded == post)