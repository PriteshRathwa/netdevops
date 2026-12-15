### Day 23 – HTTP Methods, JSON and Python Requests

#### Objective
Master HTTP CRUD operations (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`), JSON serialization/deserialization, and reusable session-based API clients using Python `requests`.

#### Lab Environment
| Component | Technology |
| :--- | :--- |
| Host OS | CachyOS |
| Language | Python |
| HTTP Client | Requests (`requests.Session`) |
| Data Format | JSON |
| Test APIs | JSONPlaceholder, DummyJSON |

#### Practical Exercises
* Used `requests.Session()` to reuse connections and share default headers across requests.
* Executed `GET` requests, parsed JSON responses into Python dictionaries, safely extracted fields with `.get()`, and exported clean data to `post_1.json` using `json.dump()`.
* Executed `POST` requests with `json=` payloads to create new resources (`201 Created`).
* Compared `PUT` (full resource replacement) vs. `PATCH` (partial field update) and verified preserved fields in the JSON response.
* Executed `DELETE` requests to remove resources and verified deletion status (`isDeleted: true`).
* Observed and handled real-world `5xx` server errors (`502 Bad Gateway`).

#### Python CRUD Scripts
Scripts located in `day23/scripts/`:
* `01_get_json.py` – Fetches a post, formats JSON, and saves filtered output to `post_1.json`.
* `02_post.py` – Creates a new post using `POST` and inspects the `201 Created` response.
* `03_update.py` – Demonstrates `PUT` (full update) vs. `PATCH` (partial update).
* `04_delete.py` – Deletes a resource using `DELETE` and prints the response.

Run:
```bash
python scripts/01_get_json.py
python scripts/02_post.py
python scripts/03_update.py
python scripts/04_delete.py
```

## Screenshots

### GET Request & JSON Export 
![Day 23 GET REQUEST](screenshots/get_json.png)

### POST Request – Resource Creation
![Day 23 GET REQUEST](screenshots/post.png)

### PUT vs. PATCH – Full & Partial Updates
![Day 23 GET REQUEST](screenshots/update.png)

### DELETE Request – Resource Removal
![Day 23 GET REQUEST](screenshots/delete.png)