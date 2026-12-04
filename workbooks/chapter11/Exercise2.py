#Exercise 2: API contract

# Model expected response for GET /posts
get_posts_response = {
    "status": 200,
    "body": [
        {"id": "p1", "title": "Hello", "views": 12},
        {"id": "p2", "title": "Launch", "views": 25},
    ],
}

# Model expected response for DELETE /posts/{id}
delete_post_response = {
    "status": 204,
    "body": None,
}

assert get_posts_response["status"] == 200
assert isinstance(get_posts_response["body"], list)
assert delete_post_response["status"] == 204
assert delete_post_response["body"] is None

print("GET /posts status:", get_posts_response["status"], "| count:", len(get_posts_response["body"]))
print("DELETE status:", delete_post_response["status"], "| body:", delete_post_response["body"])