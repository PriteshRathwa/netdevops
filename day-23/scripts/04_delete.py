import json
import requests

URL = "https://dummyjson.com/posts/1"

session = requests.Session()
session.headers.update({"Accept": "application/json"})

# Send DELETE request
response = session.delete(URL, timeout=10)
print("DELETE Status Code:", response.status_code)

# DummyJSON returns 200 OK with the deleted object and an "isDeleted" flag
# (Note: many real APIs return 204 No Content with an empty body)
if response.text:
    print("DELETE Response:")
    print(json.dumps(response.json(), indent=2))
