from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, Field

from services import (
    authenticate_user,
    check_db,
    create_session,
    create_user,
    find_session,
    init_db,
    public_user,
    repositories,
    repository_details,
    revoke,
)


bearer = HTTPBearer(auto_error=False)


class SignupRequest(BaseModel):
    username: str = Field(min_length=3, max_length=40, pattern=r"^[A-Za-z0-9_.-]+$")
    email: str = Field(min_length=5, max_length=254)
    password: str = Field(min_length=8, max_length=128)


class LoginRequest(BaseModel):
    identifier: str = Field(min_length=1, max_length=254)
    password: str = Field(min_length=1, max_length=128)


def auth_response(user, token):
    return {"access_token": token, "token_type": "bearer", "user": user}


def require_session(credentials: HTTPAuthorizationCredentials | None = Depends(bearer)):
    if credentials is not None:
        session = find_session(credentials.credentials)
        if session is not None:
            return session
    raise HTTPException(401, "A valid session token is required", headers={"WWW-Authenticate": "Bearer"})


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="RepoPilot API", version="0.1.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)


@app.post("/api/v1/auth/signup", status_code=201)
def signup(payload: SignupRequest):
    email = payload.email.strip().lower()
    if "@" not in email or "." not in email.rsplit("@", 1)[-1]:
        raise HTTPException(422, "Enter a valid email address")
    username = payload.username.strip()
    if not create_user(username, email, payload.password):
        raise HTTPException(409, "Username or email is already registered")
    user = public_user(username)
    token = create_session(username)
    return auth_response(user, token)


@app.post("/api/v1/auth/login")
def login(payload: LoginRequest):
    user = authenticate_user(payload.identifier, payload.password)
    if user is None:
        raise HTTPException(401, "Invalid username/email or password")
    return auth_response(user, create_session(user["username"]))


@app.get("/api/v1/health")
def health():
    return check_db()


@app.get("/api/v1/session")
def get_session(session=Depends(require_session)):
    return session[1]


@app.delete("/api/v1/session", status_code=204)
def revoke_session(session=Depends(require_session)):
    revoke(session[0])
    return Response(status_code=204)


@app.get("/api/v1/repositories")
def list_repositories(session=Depends(require_session)):
    return repositories()


@app.get("/api/v1/repositories/{owner}/{repo}")
def get_repository(owner: str, repo: str, session=Depends(require_session)):
    result = repository_details(owner, repo)
    if result is None:
        raise HTTPException(404, "Repository not found")
    return result
