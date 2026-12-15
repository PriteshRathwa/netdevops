import json
import requests

URL = "https://dummyjson.com/posts/1"

session = requests.Session()
session.headers.update({"Accept": "application/json"})

# --- 1. PUT (Full Update) ---
full_update = {
    "title": "Updated Full Post Title",
    "body": "Replaced the entire body content via PUT.",
    "userId": 1,
}
put_res = session.put(URL, json=full_update, timeout=10)
print("PUT Status Code:", put_res.status_code)
print("PUT Response:")
print(json.dumps(put_res.json(), indent=2))

# --- 2. PATCH (Partial Update - title only) ---
partial_update = {
    "title": "Patched Title Only"
}
patch_res = session.patch(URL, json=partial_update, timeout=10)
print("\nPATCH Status Code:", patch_res.status_code)
print("PATCH Response:")
print(json.dumps(patch_res.json(), indent=2))