# FastAPI Service Generator Skill

Scaffolds a complete FastAPI service module: router, service, repository, schemas, and tests.

## Inputs
- Resource name (singular, e.g., `product`)
- Field definitions (name, type, constraints)
- Authentication requirement (yes/no)
- Relationships to existing models

## Outputs
- `app/routers/<resource>.py` — FastAPI APIRouter with CRUD endpoints
- `app/services/<resource>_service.py` — business logic layer
- `app/repositories/<resource>_repository.py` — DB access layer
- `app/schemas/<resource>.py` — Pydantic request/response schemas
- `app/models/<resource>.py` — SQLAlchemy model
- `migrations/<timestamp>_add_<resource>.py` — Alembic migration
- `tests/test_<resource>_router.py` — integration tests

## Workflow
1. Generate Pydantic schemas (Create, Update, Response)
2. Generate SQLAlchemy model with proper column types and constraints
3. Generate Alembic migration (upgrade + downgrade)
4. Generate repository with async CRUD methods
5. Generate service layer calling the repository
6. Generate router with Depends() for auth and DB session
7. Register router in `app/main.py`
8. Generate tests covering all endpoints

## Rules
- Follow `instructions/backend.instructions.md`
- Follow `instructions/api-guidelines.instructions.md`
- All endpoints must require authentication unless explicitly opted out
