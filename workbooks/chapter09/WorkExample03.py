#Work example 3: Boundary assertions

def allowed_size(size):
    return 0 < size <= 5 * 1024 * 1024

assert not allowed_size(0)
assert allowed_size(5 * 1024 * 1024)
assert not allowed_size(5 * 1024 * 1024 + 1)
print("3 checks passed")

