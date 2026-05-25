# Demo API — FastAPI Portfolio Project

A production-style FastAPI application showcasing two feature modules with clean layered architecture.

## Architecture

```
HTTP Request
    │
    ▼
router.py          ← route registration, permission guards
    │
    ▼
endpoints.py       ← async request handlers (CRUD)
    │
    ├──► models.py / details_models.py   ← Pydantic v2 validation
    │
    └──► manager.py                      ← business logic, DB queries
              │
              ├──► PostgreSQL  (SQLAlchemy async)
              └──► Third-party APIs  (httpx)
```

## Modules

### `integrations/`
Full CRUD for third-party integration management (Slack, Jira, Webhook, AWS, GCP, Azure, etc.).

Key patterns:
- **Polymorphic validation** — `INTEGRATION_MODEL_MAPPING` dispatches to the correct Pydantic model per `type_id`; each model carries its own `@field_validator` rules
- **Generic types** — `NegatableField[T]` wraps filter lists with optional negation (NOT IN semantics)
- **`model_serializer`** — `SerializedBaseModel` strips `None` fields on serialization
- **Concurrent DB reads** — `execute_concurrent_selects` runs independent queries in parallel via `asyncio.gather`
- **Window functions** — latest 10 error logs per failing integration via `ROW_NUMBER() OVER (PARTITION BY ...)`
- **Connectivity validation** — before any write, the integration-specific validator is called via httpx

### `compromised_hosts/`
Hosts module with nested sub-resources.

```
compromised_hosts/
├── endpoints.py            ← list, get, create, update, resolve
├── manager.py              ← get_host_by_id (raises 404 cleanly)
├── hosts_filters_manager.py← composable filter + pagination
├── router.py               ← includes sub-resource routers
├── assignments/            ← assign hosts to users
├── comments/               ← threaded comments per host
└── tags/                   ← label hosts with colour tags
```

Each sub-module owns its `router → endpoints → models` stack and is mounted via `include_router`.

## Project structure

```
demo_api/
├── app/
│   ├── dependencies/       # get_db, get_http_client, auth, permission handler
│   ├── entities/           # SQLAlchemy ORM models
│   ├── models/base.py      # CustomBaseModel, MessageResponse
│   ├── utils/              # async DB helpers, logger
│   └── v1/
│       ├── integrations/
│       └── compromised_hosts/
├── enums/                  # IntegrationType, IntegrationStatus, UserPermission …
├── main.py
└── requirements.txt
```

## Running locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export DATABASE_URL="postgresql+asyncpg://user:pass@localhost/demo"
export SKIP_INTEGRATION_VALIDATION=true   # skip external API calls in dev
uvicorn main:app --reload
```

Interactive docs: http://localhost:8000/docs
