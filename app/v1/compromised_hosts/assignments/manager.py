from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


async def get_assignment(org_id: int, host_id: int, assignment_id: int, db: AsyncSession):
    """Fetch a single assignment, scoped to org + host."""
    # Stub: replace with real SQLAlchemy entity
    raise NotImplementedError
