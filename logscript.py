# Day 1 - strings
# I learned: slicing, split, and that variables don't update on their own

from urllib.parse import unquote

req = "GET /login?user=ade&role=admin HTTP/1.1"

method, full_path, version = req.split()     # 3 pieces -> 3 variables at once
path, query = full_path.split("?")
params = query.split("&")

print(f"Method:  {method}")
print(f"Path:    {path}")
print(f"Version: {version}")
print("Parameters:")
for pair in params:
    name, value = pair.split("=")
    print(f"  {name} = {unquote(value)}")
