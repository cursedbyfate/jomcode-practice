#Work example 2: Methods and intent

operations = {"GET": "read", "POST": "create",
              "PUT": "replace/update", "DELETE": "remove"}
for method, intent in operations.items():
	print(method, intent)