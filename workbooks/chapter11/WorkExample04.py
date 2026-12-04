#Work example 4: HEaders and origins

headers = {"Content-Type": "application/json"}
origin = "http://localhost:5173"
api_origin = "http://localhost:8000"
print(headers["Content-Type"])
print(origin == api_origin)