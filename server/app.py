from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer


from services import check_db, find_session, init_db, repositories, repository_details, revoke


bearer = HTTPBearer(auto_error=False)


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
    allow_methods=["GET", "DELETE"],
    allow_headers=["Authorization"],
)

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
