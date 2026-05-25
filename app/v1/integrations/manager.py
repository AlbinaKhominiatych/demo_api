import httpx
import os
from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.entities.integration import Integration
from app.utils.general import generate_ui_err
from app.utils.logger import app_logger
from app.v1.integrations.models import IntegrationPayload, CustomIntegrationException

skip_validation = os.environ.get("SKIP_INTEGRATION_VALIDATION", False)


async def get_integration_by_id(org_id: int, integration_id: int, db: AsyncSession) -> Integration:
    integration = (
        await db.execute(select(Integration).filter_by(id=integration_id, org_id=org_id))
    ).scalars().first()

    if not integration:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Integration with id {integration_id} not found",
        )
    return integration


async def validate_integration_connectivity(
    payload: IntegrationPayload, org_id: int, http_client: httpx.AsyncClient
):
    """
    Delegates connectivity validation to the integration-specific module.
    Set SKIP_INTEGRATION_VALIDATION=true to bypass in local dev.
    """
    if skip_validation:
        return

    # Each integration type ships its own validator; resolved via INTEGRATION_ID_TO_CLASS.
    # Stub: replace with real integration module lookup.
    raise NotImplementedError("Wire up your integration validators here.")
