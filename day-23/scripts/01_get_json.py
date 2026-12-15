import json
import requests

URL = "https://jsonplaceholder.typicode.com/posts"

session = requests.Session()
session.headers.update({"Accept": "application/json"})

# 1. GET a single resource (post #1)
response = session.get(f"{URL}/1", timeout=10)
print("Status Code:", response.status_code)

# 2. Convert the JSON response text into a Python dictionary
post = response.json()
print("Type:", type(post))

# 3. Pretty-print the dictionary as formatted JSON
print("\nFormatted JSON:")
print(json.dumps(post, indent=2))

# 4. Safely extract fields using .get()
clean_post = {
    "id": post.get("id"),
    "author_id": post.get("userId"),
    "title": post.get("title", "No title"),
    "missing_field": post.get("nonexistent_key", "N/A"),
    "body": post.get("body", "No body text"),
}

# 5. Save the Python dictionary to a .json file on disk
with open("post_1.json", "w") as f:
    json.dump(clean_post, f, indent=2)

print("\nSaved clean JSON to day23/post_1.json")