import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    response = requests.get(url, timeout=10)

    print("Status Code:", response.status_code)

    response.raise_for_status()

    data = response.json()

    print("User ID:", data["userId"])
    print("Post ID:", data["id"])
    print("Title:", data["title"])

except requests.exceptions.Timeout:
    print("Error: API request timed out")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to API")

except requests.exceptions.RequestException as error:
    print("Request Error:", error)