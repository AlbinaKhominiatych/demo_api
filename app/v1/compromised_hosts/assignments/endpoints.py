from fastapi import Depends, Path
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated

from app.dependencies.authorize_request import AuthContext
from app.dependencies.get_db import get_db
from app.dependencies.user_permission_handler import UserPermissionHandler
from app.models.base import MessageResponse
from app.v1.compromised_hosts.assignments.models import AssignmentPayload, AssignmentResponse
from enums.user.permissions.user_permissions import UserPermission


async def list_assignments(
    org_id: Annotated[int, Path()],
    host_id: Annotated[int, Path()],
    db: AsyncSession = Depends(get_db),
) -> list[AssignmentResponse]:
    """Return all assignments for a given compromised host."""
    return []  # Stub


async def assign_host(
    org_id: Annotated[int, Path()],
    host_id: Annotated[int, Path()],
    payload: AssignmentPayload,
    ctx: AuthContext = Depends(UserPermissionHandler(permissions=[UserPermission.HOSTS_ASSIGN])),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    """Assign a host to a user, optionally with a note."""
    return MessageResponse(success=True, message="Host assigned")


async def remove_assignment(
    org_id: Annotated[int, Path()],
    host_id: Annotated[int, Path()],
    assignment_id: Annotated[int, Path()],
    ctx: AuthContext = Depends(UserPermissionHandler(permissions=[UserPermission.HOSTS_ASSIGN])),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    return MessageResponse(success=True, message="Assignment removed")
