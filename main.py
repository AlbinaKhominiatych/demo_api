from fastapi import FastAPI
from app.v1.integrations.router import integrations_router
from app.v1.compromised_hosts.router import hosts_router

app = FastAPI(
    title="Demo API",
    description="FastAPI demo: integrations + compromised hosts",
    version="1.0.0",
)

app.include_router(integrations_router, prefix="/api/v1")
app.include_router(hosts_router,        prefix="/api/v1")


@app.get("/health")
async def health():
    return {"status": "ok"}
