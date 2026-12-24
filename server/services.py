from contextlib import closing, contextmanager
from hashlib import pbkdf2_hmac, sha256
import hmac
from pathlib import Path
import secrets
import sqlite3
import time

DATABASE = Path(__file__).resolve().parent / ".data" / "repopilot.sqlite3"
SESSION_TTL = 8 * 60 * 60
PASSWORD_ITERATIONS = 310_000

DEMO_REPOSITORIES = (
    {"owner": "demo", "name": "repopilot-sample", "description": "Sample repository for frontend integration."},
)


@contextmanager
def connect():
    DATABASE.parent.mkdir(exist_ok=True)
    with closing(sqlite3.connect(DATABASE)) as db, db:
        yield db


def init_db():
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL COLLATE NOCASE UNIQUE,
                email TEXT NOT NULL COLLATE NOCASE UNIQUE,
                password_hash TEXT NOT NULL,
                created_at INTEGER NOT NULL
            )
        """)
        db.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                token_hash TEXT PRIMARY KEY,
                username TEXT NOT NULL,
                expires_at INTEGER NOT NULL
            )
        """)


def _password_hash(password: str, salt: bytes | None = None) -> str:
    salt = salt or secrets.token_bytes(16)
    # Store algorithm parameters with the salt so they can be upgraded later.
    derived = pbkdf2_hmac("sha256", password.encode("utf-8"), salt, PASSWORD_ITERATIONS)
    return f"pbkdf2_sha256${PASSWORD_ITERATIONS}${salt.hex()}${derived.hex()}"


def _verify_password(password: str, encoded: str) -> bool:
    try:
        algorithm, iterations, salt_hex, expected_hex = encoded.split("$", 3)
        if algorithm != "pbkdf2_sha256":
            return False
        actual = pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt_hex), int(iterations))
        return hmac.compare_digest(actual.hex(), expected_hex)
    except (ValueError, TypeError):
        return False


def create_user(username: str, email: str, password: str) -> bool:
    """Create an account. Returns False when the username or email is taken."""
    init_db()
    try:
        with connect() as db:
            db.execute(
                "INSERT INTO users (username, email, password_hash, created_at) VALUES (?, ?, ?, ?)",
                (username.strip(), email.strip().lower(), _password_hash(password), int(time.time())),
            )
        return True
    except sqlite3.IntegrityError:
        return False


def authenticate_user(identifier: str, password: str):
    """Return the public user fields for valid credentials, otherwise None."""
    with connect() as db:
        row = db.execute(
            "SELECT id, username, email, password_hash FROM users WHERE username = ? OR email = ?",
            (identifier.strip(), identifier.strip().lower()),
        ).fetchone()
    if row is None or not _verify_password(password, row[3]):
        return None
    return {"id": row[0], "username": row[1], "email": row[2]}


def public_user(identifier: str):
    with connect() as db:
        row = db.execute(
            "SELECT id, username, email FROM users WHERE username = ? OR email = ?",
            (identifier.strip(), identifier.strip().lower()),
        ).fetchone()
    return {"id": row[0], "username": row[1], "email": row[2]} if row else None


def token_hash(token: str) -> str:
    return sha256(token.encode("utf-8")).hexdigest()


def create_session(username: str) -> str:
    init_db()
    token = secrets.token_urlsafe(32)
    now = int(time.time())
    with connect() as db:
        db.execute("DELETE FROM sessions WHERE expires_at <= ?", (now,))
        db.execute(
            "INSERT INTO sessions VALUES (?, ?, ?)",
            (token_hash(token), username, now + SESSION_TTL),
        )
    return token


def find_session(token: str):
    digest = token_hash(token)
    with connect() as db:
        row = db.execute(
            "SELECT username, expires_at FROM sessions WHERE token_hash = ? AND expires_at > ?",
            (digest, int(time.time())),
        ).fetchone()
    return (digest, {"username": row[0], "expires_at": row[1]}) if row else None


def revoke(token_digest: str):
    with connect() as db:
        db.execute("DELETE FROM sessions WHERE token_hash = ?", (token_digest,))


def check_db():
    with connect() as db:
        db.execute("SELECT 1 FROM sessions LIMIT 1").fetchone()
    return {"status": "ok"}


def repositories():
    return {"source": "demo", "repositories": DEMO_REPOSITORIES}


def repository_details(owner: str, name: str):
    for repository in DEMO_REPOSITORIES:
        if (repository["owner"].casefold(), repository["name"].casefold()) == (owner.casefold(), name.casefold()):
            return {"source": "demo", "repository": repository}
    return None
