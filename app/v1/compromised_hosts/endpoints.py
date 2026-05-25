from datetime import datetime, UTC
from fastapi import Depends, Path
from sqlalchemy import insert, update, and_
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated

from app.dependencies.authorize_request import AuthContext
from app.dependencies.get_db import get_db
from app.dependencies.user_permission_handler import UserPermissionHandler
from app.models.base import MessageResponse
from app.v1.compromised_hosts.manager import get_host_by_id
from app.v1.compromised_hosts.hosts_filters_manager import apply_host_filters
from app.v1.compromised_hosts.models import (
    CreateHostPayload, UpdateHostPayload, HostResponse, HostListResponse, HostFilterParams,
)
from app.entities.host import CompromisedHost
from enums.user.permissions.user_permissions import UserPermission


async def list_hosts(
    org_id: Annotated[int, Path()],
    filters: HostFilterParams = Depends(),
    db: AsyncSession = Depends(get_db),
) -> HostListResponse:
    hosts, total = await apply_host_filters(org_id=org_id, filters=filters, db=db)
    return HostListResponse(
        items=[HostResponse.model_validate(h, from_attributes=True) for h in hosts],
        total=total,
    )


async def get_host(
    org_id: Annotated[int, Path()],
    host_id: Annotated[int, Path()],
    db: AsyncSession = Depends(get_db),
) -> HostResponse:
    host = await get_host_by_id(org_id=org_id, host_id=host_id, db=db)
    return HostResponse.model_validate(host, from_attributes=True)


async def create_host(
    org_id: Annotated[int, Path()],
    payload: CreateHostPayload,
    ctx: AuthContext = Depends(UserPermissionHandler(permissions=[UserPermission.HOSTS_EDIT])),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    await db.execute(
        insert(CompromisedHost).values(
            org_id=org_id,
            hostname=payload.hostname,
            ip_address=payload.ip_address,
            cred_type=payload.cred_type,
            metadata_=payload.metadata_,
        )
    )
    return MessageResponse(success=True, message="Host created")


async def update_host(
    org_id: Annotated[int, Path()],
    host_id: Annotated[int, Path()],
    payload: UpdateHostPayload,
    ctx: AuthContext = Depends(UserPermissionHandler(permissions=[UserPermission.HOSTS_EDIT])),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    await get_host_by_id(org_id=org_id, host_id=host_id, db=db)
    update_data = payload.model_dump(exclude_none=True)
    await db.execute(
        update(CompromisedHost)
        .where(and_(CompromisedHost.org_id == org_id, CompromisedHost.id == host_id))
        .values(**update_data)
    )
    return MessageResponse(success=True, message="Host updated")


async def resolve_host(
    org_id: Annotated[int, Path()],
    host_id: Annotated[int, Path()],
    ctx: AuthContext = Depends(UserPermissionHandler(permissions=[UserPermission.HOSTS_EDIT])),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    host = await get_host_by_id(org_id=org_id, host_id=host_id, db=db)
    host.status = "resolved"
    host.resolved_on = datetime.now(UTC)
    return MessageResponse(success=True, message="Host resolved")
