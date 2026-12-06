"""Run the starter API locally when third-party packages are unavailable."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from urllib.parse import unquote, urlsplit

from services import check_db, find_session, init_db, repositories, repository_details, revoke


class Handler(BaseHTTPRequestHandler):
    origins = {"http://localhost:5173", "http://127.0.0.1:5173"}

    def reply(self, status, data=None, headers=()):
        body = json.dumps(data).encode() if data is not None else b""
        self.send_response(status)
        self.send_header("Content-Length", str(len(body)))
        if body:
            self.send_header("Content-Type", "application/json")
        origin = self.headers.get("Origin")
        if origin in self.origins:
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Vary", "Origin")
        for name, value in headers:
            self.send_header(name, value)
        self.end_headers()
        if body:
            self.wfile.write(body)

    def do_OPTIONS(self):
        self.reply(204, headers=(
            ("Access-Control-Allow-Methods", "GET, DELETE"),
            ("Access-Control-Allow-Headers", "Authorization"),
        ))

    def dispatch(self):
        path = unquote(urlsplit(self.path).path)
        if self.command == "GET" and path == "/api/v1/health":
            return self.reply(200, check_db())
        if path != "/api/v1/session" and self.command == "DELETE":
            return self.reply(404, {"detail": "Not Found"})

        parts = path.split("/")
        is_detail = len(parts) == 6 and parts[:4] == ["", "api", "v1", "repositories"] and all(parts[4:])
        if path not in {"/api/v1/session", "/api/v1/repositories"} and not is_detail:
            return self.reply(404, {"detail": "Not Found"})

        scheme, _, token = self.headers.get("Authorization", "").partition(" ")
        session = find_session(token) if scheme.lower() == "bearer" and token else None
        if session is None:
            return self.reply(401, {"detail": "A valid session token is required"}, (("WWW-Authenticate", "Bearer"),))
        if self.command == "DELETE":
            revoke(session[0])
            return self.reply(204)
        if path == "/api/v1/session":
            return self.reply(200, session[1])
        if path == "/api/v1/repositories":
            return self.reply(200, repositories())
        result = repository_details(parts[4], parts[5])
        if result is None:
            return self.reply(404, {"detail": "Repository not found"})
        return self.reply(200, result)

    do_GET = dispatch
    do_DELETE = dispatch


if __name__ == "__main__":
    init_db()
    with ThreadingHTTPServer(("127.0.0.1", 8000), Handler) as server:
        print("RepoPilot development API listening on http://127.0.0.1:8000", flush=True)
        server.serve_forever()
