"""Run the starter API locally when third-party packages are unavailable."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from urllib.parse import unquote, urlsplit

from services import authenticate_user, check_db, create_session, create_user, find_session, init_db, public_user, repositories, repository_details, revoke


class Handler(BaseHTTPRequestHandler):
    origins = {"http://localhost:5173", "http://127.0.0.1:5173"}

    def reply(self, status, data=None, headers=()):
        body = json.dumps(data).encode() if data is not None else b""
        self.send_response(status)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Authorization, Content-Type")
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
        self.reply(204)

    def read_json(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length < 1 or length > 16_384:
                return None
            value = json.loads(self.rfile.read(length))
            return value if isinstance(value, dict) else None
        except (ValueError, json.JSONDecodeError):
            return None

    def do_POST(self):
        path = urlsplit(self.path).path
        payload = self.read_json()
        if payload is None:
            return self.reply(400, {"detail": "Request body must be a JSON object under 16 KB"})

        if path == "/api/v1/auth/signup":
            username = payload.get("username", "")
            email = payload.get("email", "")
            password = payload.get("password", "")
            if (not isinstance(username, str) or not 3 <= len(username.strip()) <= 40
                    or any(not (char.isalnum() or char in "_.-") for char in username)):
                return self.reply(422, {"detail": "Username must be 3–40 letters, numbers, dots, underscores, or hyphens"})
            if (not isinstance(email, str) or len(email.strip()) > 254 or "@" not in email
                    or "." not in email.rsplit("@", 1)[-1]):
                return self.reply(422, {"detail": "Enter a valid email address"})
            if not isinstance(password, str) or not 8 <= len(password) <= 128:
                return self.reply(422, {"detail": "Password must contain 8–128 characters"})
            username = username.strip()
            email = email.strip().lower()
            if not create_user(username, email, password):
                return self.reply(409, {"detail": "Username or email is already registered"})
            return self.reply(201, {
                "access_token": create_session(username), "token_type": "bearer", "user": public_user(username)
            })

        if path == "/api/v1/auth/login":
            identifier = payload.get("identifier", "")
            password = payload.get("password", "")
            if not isinstance(identifier, str) or not identifier.strip() or not isinstance(password, str):
                return self.reply(422, {"detail": "Identifier and password are required"})
            user = authenticate_user(identifier, password)
            if user is None:
                return self.reply(401, {"detail": "Invalid username/email or password"})
            return self.reply(200, {
                "access_token": create_session(user["username"]), "token_type": "bearer", "user": user
            })

        return self.reply(404, {"detail": "Not Found"})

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
