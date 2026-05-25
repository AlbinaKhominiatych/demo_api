from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
import asyncio

async def execute_concurrent_selects(session_factory: async_sessionmaker[AsyncSession], *stmts):
    """Run multiple SELECT statements concurrently using separate sessions."""
    async def run(stmt):
        async with session_factory() as session:
            return await session.execute(stmt)
    return await asyncio.gather(*[run(s) for s in stmts])
