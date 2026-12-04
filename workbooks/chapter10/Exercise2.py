#Exercise 2: Required setiing

import os


def require_setting(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise ValueError(f"Missing required setting: {name}")
    return value


# 1. Missing or empty value raises ValueError without printing the secret value
for test_name, test_val in [("MISSING_KEY", None), ("EMPTY_KEY", "")]:
    if test_val is None:
        os.environ.pop(test_name, None)
    else:
        os.environ[test_name] = test_val

    try:
        require_setting(test_name)
        raise AssertionError(f"Expected ValueError for {test_name}")
    except ValueError as error:
        print("Caught expected error:", error)

# 2. Present value returns successfully
os.environ["APP_ENV"] = "development"
loaded_env = require_setting("APP_ENV")
assert loaded_env == "development"
print("Loaded setting successfully")