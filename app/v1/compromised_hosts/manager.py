from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.entities.host import CompromisedHost


async def get_host_by_id(org_id: int, host_id: int, db: AsyncSession) -> CompromisedHost:
    host = (
        await db.execute(select(CompromisedHost).filter_by(id=host_id, org_id=org_id))
    ).scalars().first()

    if not host:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Compromised host with id {host_id} not found",
        )
    return host
