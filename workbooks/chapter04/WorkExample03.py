#Work Example 03: Ownership decision

signed_in = True
user_id = "user-a"
author_id = "user-b"
can_edit = signed_in and user_id == author_id
print(can_edit)
print(not signed_in)
