import json
import requests

URL = "https://dummyjson.com/posts/add"

session = requests.Session()
session.headers.update({"Accept": "application/json"})

# 1. Build the new resource as a normal Python dictionary
new_post = {
    "title": "Day 23 NetDevOps Lab",
    "body": "Learning HTTP POST and JSON payloads",
    "userId": 1,
}

# 2. Send it with POST using json= (automatically converts dict -> JSON text)
response = session.post(URL, json=new_post, timeout=10)

# 3. Check the status code (201 = Created)
print("Status Code:", response.status_code)

# 4. Inspect the JSON the server sent back (notice the new "id": 101)
created_post = response.json()
print("\nServer Response:")
print(json.dumps(created_post, indent=2))