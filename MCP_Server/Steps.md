# RepoPilot MCP server setup

Run these commands in PowerShell from the RepoPilot root with Python 3.10 or newer.

```powershell
cd MCP_Server
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe smoke_check.py
```

`requirements.txt` pins `mcp==1.28.1`, the official Python MCP SDK. It supplies the FastMCP server, the stdio transport, and the MCP client used in the smoke check.

The smoke check starts `server.py` in a child process, initializes an MCP session, discovers the `health` tool, and checks that it returns `{"status": "ok"}`. The check closes the process when it finishes.

To configure a local MCP client, use the absolute path to `.venv\Scripts\python.exe` as the command and the absolute path to `server.py` as its sole argument. The client launches the server over standard input and output. Keep stdout reserved for MCP messages and send any application logs to stderr. There is no HTTP port to configure.

The `health` tool checks MCP connectivity and requires no authentication or GitHub credentials. The planned FastAPI connection and GitHub tool contracts are covered in the [module specification](../Docs/03_MCP_Server_Module_Specification.md).
