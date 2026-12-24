# RepoPilot backend setup

## Install and run FastAPI

Open PowerShell at the RepoPilot root. The starter was created with Python 3.10.6.

```powershell
cd Server
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Keep that terminal open. Press **Ctrl+C** to stop the server. With FastAPI running, the interactive API reference is at [localhost:8000/docs](http://127.0.0.1:8000/docs).

| Package | Purpose |
| --- | --- |
| `fastapi` | Defines the API routes, bearer-token dependency, and OpenAPI docs. |
| `uvicorn` | Runs the FastAPI application as an HTTP server. |
| `sqlite3` (Python standard library) | Stores users and hashed session tokens locally. |

## Sign up and log in

The API creates `users` and `sessions` tables in `server/.data/repopilot.sqlite3` at startup. Passwords are stored as salted PBKDF2-SHA256 hashes; the API never returns the password hash. Usernames and email addresses are unique without regard to letter case.

Create an account with `POST /api/v1/auth/signup`:

```json
{
  "username": "rohan_k",
  "email": "rohan@example.com",
  "password": "choose-a-password"
}
```

Log in with `POST /api/v1/auth/login`. The `identifier` can be the username or email:

```json
{
  "identifier": "rohan@example.com",
  "password": "choose-a-password"
}
```

Both endpoints return `access_token`, `token_type`, and public user details. Signup returns HTTP 201, duplicate username/email returns 409, and invalid login returns 401. Send the token on protected API requests as `Authorization: Bearer <access_token>`. Tokens expire after eight hours and can be revoked with `DELETE /api/v1/session`.

SQLite, virtual environments, and token generation use Python's standard library.

## Initial setup commands and offline startup

The initial setup ran `python -m venv .venv` and attempted `.\.venv\Scripts\python.exe -m pip install fastapi uvicorn`. The install failed because PyPI DNS resolution was unavailable. The requirements file records both dependencies for the next install. To start the local development runner with Python alone, run the following from `Server`.

```powershell
.\.venv\Scripts\python.exe dev_server.py
```

Both runners use the same SQLite session store and demo repository data. Run one at a time on port 8000. The offline runner serves the endpoints below. Swagger UI is served by FastAPI.

## Create a development session and try the API

Open a second PowerShell terminal in `Server` while the server is running.

```powershell
$baseUrl = "http://127.0.0.1:8000/api/v1"
$sessionToken = .\.venv\Scripts\python.exe create_session.py demo-user
$authHeaders = @{ Authorization = "Bearer $sessionToken" }

Invoke-RestMethod "$baseUrl/health"
Invoke-RestMethod "$baseUrl/session" -Headers $authHeaders
Invoke-RestMethod "$baseUrl/repositories" -Headers $authHeaders
Invoke-RestMethod "$baseUrl/repositories/demo/repopilot-sample" -Headers $authHeaders
Invoke-RestMethod "$baseUrl/session" -Method Delete -Headers $authHeaders
```

The CLI issues an eight-hour bearer token for a local development identity. Session tokens are stored as hashes in `.data/repopilot.sqlite3`. Treat the generated token as a credential. The health endpoint is public. Session and repository routes require a valid token, and deleting a session revokes it immediately.

The repository endpoints return a demo fixture for frontend integration. GitHub authentication, live repository access through MCP, and the approval workflow are follow-on work in the [execution roadmap](../Docs/04_Execution_Roadmap.md).
