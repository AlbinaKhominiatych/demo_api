from sqlalchemy import select, and_, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.entities.host import CompromisedHost
from app.v1.compromised_hosts.models import HostFilterParams


async def apply_host_filters(org_id: int, filters: HostFilterParams, db: AsyncSession):
    """
    Builds a filtered + paginated query for compromised hosts.
    All filter params are optional — missing ones are simply skipped.
    """
    stmt = select(CompromisedHost).where(CompromisedHost.org_id == org_id)

    if filters.status:
        stmt = stmt.where(CompromisedHost.status == filters.status)
    if filters.cred_type:
        stmt = stmt.where(CompromisedHost.cred_type == filters.cred_type)
    if filters.hostname_contains:
        stmt = stmt.where(CompromisedHost.hostname.ilike(f"%{filters.hostname_contains}%"))

    total_stmt = select(func.count()).select_from(stmt.subquery())
    total = (await db.execute(total_stmt)).scalar_one()

    offset = (filters.page - 1) * filters.page_size
    stmt = stmt.offset(offset).limit(filters.page_size)

    result = (await db.execute(stmt)).scalars().all()
    return result, total
