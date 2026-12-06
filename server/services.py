from contextlib import closing, contextmanager
from hashlib import sha256
from pathlib import Path
import secrets
import sqlite3
import time

DATABASE = Path(__file__).resolve().parent / ".data" / "repopilot.sqlite3"
SESSION_TTL = 8 * 60 * 60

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
            CREATE TABLE IF NOT EXISTS sessions (
                token_hash TEXT PRIMARY KEY,
                username TEXT NOT NULL,
                expires_at INTEGER NOT NULL
            )
        """)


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
