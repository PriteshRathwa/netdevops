# Day 22 – REST API Fundamentals

## Objective

Learn REST API fundamentals and understand how network automation systems communicate using HTTP requests, headers, authentication, and JSON responses.

## Lab Environment

| Component | Technology |
| --- | --- |
| Host OS | CachyOS |
| Language | Python |
| HTTP Client | Requests |
| API Testing | curl, jq |
| Data Format | JSON |
| Test APIs | httpbin.org, JSONPlaceholder |

## Practical Exercises

* Explored REST API fundamentals and HTTP method idempotency (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`).
* Executed `GET` requests with query parameters using `curl`.
* Inspected HTTP response headers and status lines (`curl -i`).
* Sent JSON payloads using `POST` requests with custom `Authorization` headers and filtered responses with `jq`.
* Extracted HTTP status codes (`200`, `401`, `404`) and tested Basic Authentication (`-u admin:secret`) using `curl`.
* Built a Python REST API client using `requests` to query JSONPlaceholder.
* Implemented request timeouts and exception handling (`Timeout`, `HTTPError`, `ConnectionError`, `RequestException`).

## API Testing Commands

Inspect headers and query parameters (`GET`):

```bash
curl -i -s -X GET "https://httpbin.org/get?device=spine1&role=core" \
  -H "Accept: application/json"
```

Send a JSON payload (`POST`) and filter output with `jq`:

```bash
curl -s -X POST "https://httpbin.org/post" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer my-fake-token-123" \
  -d '{"interface": "Ethernet1", "ip": "10.0.0.1/30", "enabled": true}' \
  | jq '{url: .url, auth: .headers.Authorization, payload: .json}'
```

Extract HTTP status codes and test Basic Auth:

```bash
curl -s -o /dev/null -w "Status Code: %{http_code}\n" https://httpbin.org/status/404
curl -s -o /dev/null -w "Status Code: %{http_code}\n" https://httpbin.org/basic-auth/admin/secret
curl -s -o /dev/null -w "Status Code: %{http_code}\n" https://httpbin.org/basic-auth/admin/secret -u admin:secret
```

## Python API Client

The script retrieves a post from JSONPlaceholder, validates the HTTP status code, parses the JSON response, and displays its user ID, post ID, and title with full exception handling.

Run:

```bash
python scripts/api_client.py
```

## Key Concepts Learned

* REST API architecture
* Client-server communication
* HTTP methods and idempotency
* API endpoints and query parameters
* HTTP headers and status codes (`2xx`, `4xx`, `5xx`)
* API authentication patterns (Basic Auth, API Key/Token, Bearer/JWT)
* JSON data handling and filtering with `jq`
* Python `requests` library
* API timeout and exception handling

## Screenshots

### Inspect headers and query parameters (GET)
![Day 22 GET REQUEST](screenshots/GET_REQUEST_INSPECTION.png)

### Send a JSON payload (POST) and filter output with jq
![Day 22 GET REQUEST](screenshots/POST.png)

### Extract HTTP status codes and test Basic Auth
![Day 22 GET REQUEST](screenshots/status_codes.png)

### Python script
![Day 22 GET REQUEST](screenshots/script.png)

## Outcome

Successfully tested REST API endpoints using `curl` and `jq`, built a Python API client with error handling, and learned how REST APIs exchange structured JSON data.

