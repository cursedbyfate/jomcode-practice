#Work example 4: Guard clauses

def can_edit(user_id, author_id):
    if user_id is None:
        return False
    return user_id == author_id

print(can_edit(None, "a"))
print(can_edit("a", "a"))
