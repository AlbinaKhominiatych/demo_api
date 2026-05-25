from fastapi import Depends, Path
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated

from app.dependencies.authorize_request import AuthContext
from app.dependencies.get_db import get_db
from app.dependencies.user_permission_handler import UserPermissionHandler
from app.models.base import MessageResponse
from app.v1.compromised_hosts.comments.models import CommentPayload, CommentResponse
from enums.user.permissions.user_permissions import UserPermission


async def list_comments(
    org_id: Annotated[int, Path()],
    host_id: Annotated[int, Path()],
    db: AsyncSession = Depends(get_db),
) -> list[CommentResponse]:
    return []  # Stub


async def add_comment(
    org_id: Annotated[int, Path()],
    host_id: Annotated[int, Path()],
    payload: CommentPayload,
    ctx: AuthContext = Depends(UserPermissionHandler(permissions=[UserPermission.HOSTS_COMMENT])),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    return MessageResponse(success=True, message="Comment added")


async def delete_comment(
    org_id: Annotated[int, Path()],
    host_id: Annotated[int, Path()],
    comment_id: Annotated[int, Path()],
    ctx: AuthContext = Depends(UserPermissionHandler(permissions=[UserPermission.HOSTS_COMMENT])),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    return MessageResponse(success=True, message="Comment deleted")
