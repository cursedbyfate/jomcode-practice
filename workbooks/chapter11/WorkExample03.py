#Work example 3: Status and body

import json
status = 201
body = '{"id": "p1", "title": "Hello"}'
if 200 <= status < 300:
    post = json.loads(body)
    print(post["title"])
print(status == 204)