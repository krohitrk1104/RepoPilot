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
