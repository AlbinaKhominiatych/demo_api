import httpx
import json
from dataclasses import asdict
from datetime import datetime, UTC
from fastapi import Depends, Path
from sqlalchemy import insert, update, and_, delete, func
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from sqlalchemy.future import select
from typing import Annotated

from app.dependencies.authorize_request import AuthContext
from app.dependencies.get_db import get_db
from app.dependencies.get_http_client import get_http_client
from app.dependencies.get_session_factory import get_session_factory
from app.dependencies.user_permission_handler import UserPermissionHandler
from app.entities.integration import Integration
from app.entities.integration_log import IntegrationLog
from app.entities.user import User
from app.models.base import MessageResponse
from app.utils.database import execute_concurrent_selects
from app.v1.integrations.manager import get_integration_by_id, validate_integration_connectivity
from app.v1.integrations.models import (
    GetIntegrationsResponse, IntegrationPayload, ConnectedIntegration, IntegrationOption,
)
from enums.integrations.integration_status import IntegrationStatus
from enums.integrations.integration_type import IntegrationType
from enums.user.permissions.user_permissions import UserPermission


def _format_error(err: str) -> str:
    """Pretty-print JSON error payloads; pass plain strings through unchanged."""
    try:
        return json.dumps(json.loads(err), indent=3)
    except (ValueError, TypeError):
        return err


async def get_integrations(
    org_id: Annotated[int, Path()],
    session_factory: async_sessionmaker[AsyncSession] = Depends(get_session_factory),
) -> GetIntegrationsResponse:
    """
    Returns all connected integrations for an org together with the full list of
    available integration options. Uses a window function to attach the 10 most
    recent error logs per failing integration, fetched concurrently with the main
    integrations query.
    """
    row_num = func.row_number().over(
        partition_by=IntegrationLog.integration_id,
        order_by=IntegrationLog.timestamp.desc(),
    ).label("rn")

    logs_subquery = (
        select(
            IntegrationLog.id,
            IntegrationLog.integration_id,
            IntegrationLog.timestamp,
            IntegrationLog.message,
            row_num,
        )
        .join(Integration, and_(
            Integration.org_id == org_id,
            Integration.id == IntegrationLog.integration_id,
            Integration.status.in_([
                IntegrationStatus.FAILED.value,
                IntegrationStatus.PARTIALLY_FAILED.value,
            ]),
        ))
        .where(and_(
            IntegrationLog.org_id == org_id,
            IntegrationLog.success.is_(False),
        ))
    ).subquery()

    latest_logs_stmt = (
        select(
            logs_subquery.c.id,
            logs_subquery.c.integration_id,
            logs_subquery.c.timestamp,
            logs_subquery.c.message,
        )
        .where(logs_subquery.c.rn <= 10)
    )

    integrations_stmt = (
        select(
            Integration.id,
            Integration.name,
            Integration.type_id,
            Integration.org_id,
            Integration.details,
            Integration.status,
            Integration.created_on,
            Integration.updated_on,
            Integration.paused,
            User.first_name,
            User.last_name,
        )
        .join(User, User.id == Integration.created_by)
        .where(Integration.org_id == org_id)
    )

    latest_logs, integrations = await execute_concurrent_selects(
        session_factory, latest_logs_stmt, integrations_stmt
    )

    latest_logs  = latest_logs.mappings().all()
    integrations = integrations.mappings().all()

    logs_map: dict[int, list] = {}
    for log in latest_logs:
        logs_map.setdefault(log.integration_id, []).append(log)

    connected = []
    for integration in integrations:
        enum_data = IntegrationType.get_by_id(integration.type_id).value
        logs = logs_map.get(integration.id, [])
        formatted_logs = [
            {**dict(log), "error": _format_error(log.message)}
            for log in logs
        ]
        data = {
            **dict(integration),
            "created_by": f"{integration.first_name} {integration.last_name}",
            "error_logs": formatted_logs,
        }
        connected.append(
            ConnectedIntegration(
                **data,
                description=enum_data.description,
                icon=enum_data.icon,
                category=enum_data.category,
                docs_url=enum_data.docs_url,
            )
        )

    return GetIntegrationsResponse(
        connected=connected,
        options=[IntegrationOption(**asdict(t.value)) for t in IntegrationType],
    )


async def add_integration(
    org_id: Annotated[int, Path()],
    payload: IntegrationPayload,
    ctx: AuthContext = Depends(UserPermissionHandler(permissions=[UserPermission.INTEGRATIONS_CREATE])),
    http_client: httpx.AsyncClient = Depends(get_http_client),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    await validate_integration_connectivity(payload=payload, org_id=org_id, http_client=http_client)
    await db.execute(
        insert(Integration).values(
            org_id=org_id,
            name=payload.name,
            type_id=payload.type_id,
            details=payload.details,
            created_by=ctx.user.id,
        ).returning(Integration)
    )
    return MessageResponse(success=True, message="Integration added successfully")


async def update_integration(
    org_id: Annotated[int, Path()],
    integration_id: Annotated[int, Path()],
    payload: IntegrationPayload,
    ctx: AuthContext = Depends(UserPermissionHandler(permissions=[UserPermission.INTEGRATIONS_EDIT])),
    http_client: httpx.AsyncClient = Depends(get_http_client),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    await get_integration_by_id(org_id=org_id, integration_id=integration_id, db=db)
    await validate_integration_connectivity(payload=payload, org_id=org_id, http_client=http_client)
    await db.execute(
        update(Integration)
        .where(and_(Integration.org_id == org_id, Integration.id == integration_id))
        .values(
            name=payload.name,
            updated_on=datetime.now(UTC),
            updated_by=ctx.user.id,
            status=IntegrationStatus.CONNECTED.value,
            details=payload.details,
        )
    )
    await db.execute(
        delete(IntegrationLog).where(and_(
            IntegrationLog.org_id == org_id,
            IntegrationLog.integration_id == integration_id,
        ))
    )
    return MessageResponse(success=True, message="Integration updated successfully")


async def delete_integration(
    org_id: Annotated[int, Path()],
    integration_id: Annotated[int, Path()],
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    integration = await get_integration_by_id(org_id=org_id, integration_id=integration_id, db=db)
    await db.delete(integration)
    return MessageResponse(success=True, message="Integration deleted")


async def toggle_paused_integration(
    org_id: Annotated[int, Path()],
    integration_id: Annotated[int, Path()],
    ctx: AuthContext = Depends(UserPermissionHandler(permissions=[UserPermission.INTEGRATIONS_EDIT])),
    db: AsyncSession = Depends(get_db),
) -> MessageResponse:
    integration = await get_integration_by_id(org_id=org_id, integration_id=integration_id, db=db)
    integration.paused = not integration.paused
    integration.updated_on = datetime.now(UTC)
    integration.updated_by = ctx.user.id
    return MessageResponse(success=True, message="Integration paused state toggled")
