#Work example3: Configuration defaults

import os
origin = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")
print(origin)
print(bool(os.getenv("SUPABASE_DB_URL")))