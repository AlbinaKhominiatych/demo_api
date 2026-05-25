from fastapi import Depends, Path
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated

from app.dependencies.authorize_request import AuthContext
from app.dependencies.get_db import get_db
from app.dependencies.user_permission_handler import UserPermissionHandler
from app.models.base import MessageResponse
from app.v1.compromised_hosts.tags.models import TagPayload, TagResponse
from enums.user.permissions.user_permissions import UserPermission


async def list_tags(
    org_id: Annotated[int, Path()],
    host_id: Annotated[int, Path()],
    db: AsyncSession = Depends(get_db),
) -> list[TagResponse]:
    return []  # Stub


async def add_tag(
    org_id: Annotated[int, Path()],
    host_id: Annotated[int, Path()],
    payload: TagPayload,
    ctx: AuthContext = Depends(UserPermissionHandler(permissions=[UserPermission.HOSTS_TAG])),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    return MessageResponse(success=True, message="Tag added")


async def remove_tag(
    org_id: Annotated[int, Path()],
    host_id: Annotated[int, Path()],
    tag_id: Annotated[int, Path()],
    ctx: AuthContext = Depends(UserPermissionHandler(permissions=[UserPermission.HOSTS_TAG])),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    return MessageResponse(success=True, message="Tag removed")
