from fastapi import Depends, HTTPException, status
from app.dependencies.authorize_request import AuthContext, get_auth_context

class UserPermissionHandler:
    def __init__(self, permissions: list[str]):
        self.required = permissions

    def __call__(self, ctx: AuthContext = Depends(get_auth_context)) -> AuthContext:
        if "*" in ctx.permissions:
            return ctx
        missing = [p for p in self.required if p not in ctx.permissions]
        if missing:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Missing permissions: {missing}"
            )
        return ctx
