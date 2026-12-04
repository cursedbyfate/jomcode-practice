#Exercise 1: Response classifier

def classify_status(status: int) -> str:
    if 200 <= status < 300:
        return "success"
    elif 400 <= status < 500:
        return "client error"
    elif 500 <= status < 600:
        return "server error"
    return "other"


print(200, classify_status(200))
print(204, classify_status(204))
print(401, classify_status(401))
print(500, classify_status(500))