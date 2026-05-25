from dataclasses import dataclass
from fastapi import Request, HTTPException, status

@dataclass
class AuthContext:
    user_id: int
    org_id: int
    permissions: list[str]

    class _User:
        def __init__(self, user_id): self.id = user_id
    @property
    def user(self): return self._User(self.user_id)

async def get_auth_context(request: Request) -> AuthContext:
    """Stub: replace with real JWT/session extraction."""
    user_id = request.headers.get("X-User-Id")
    org_id  = request.headers.get("X-Org-Id")
    if not user_id or not org_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing auth headers")
    return AuthContext(user_id=int(user_id), org_id=int(org_id), permissions=["*"])
