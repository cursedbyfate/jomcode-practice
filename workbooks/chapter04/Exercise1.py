#Exercise 1: Publishing decision

signed_in = True
title = " Hello ".strip()
can_publish = signed_in and 1 <= len(title) <= 160

if can_publish:
    print("Publish allowed")
else:
    print("Publish denied")

signed_in = False
title = " Hello ".strip()
print("Signed out:", signed_in and 1 <= len(title) <= 160)

signed_in = True
title = "   ".strip()
print("Whitespace title:", signed_in and 1 <= len(title) <= 160)
