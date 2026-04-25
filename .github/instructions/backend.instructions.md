---
applyTo: "**/app/**/*.py"
---

# Backend Instructions

## Framework
- Use **FastAPI** with async route handlers (`async def`)
- Version all APIs under `/api/v1/`
- Use **APIRouter** to group related endpoints by domain

## Request & Response Schemas
- Define all schemas in Pydantic v2 (`BaseModel`)
- Separate request schemas (`CreateX`, `UpdateX`) from response schemas (`XResponse`)
- Never return ORM objects directly — always serialize through a Pydantic schema

## Database
- Use **SQLAlchemy 2.x** with the async engine (`AsyncSession`)
- Access DB exclusively through the repository pattern
- All migrations via **Alembic**; never mutate schema in application code

## Error Handling
- Raise `HTTPException` with appropriate status codes
- Use a global exception handler for unexpected errors
- Log exceptions with context (user ID, request ID) but never expose stack traces to clients

## Async
- Use `async def` everywhere I/O is involved
- Use `asyncio.gather` for concurrent independent awaits
- Never call blocking I/O inside an async function; use `run_in_executor` if needed

## Dependencies
- Declare route dependencies with `Depends()`
- Keep dependency functions small and focused (auth, DB session, pagination)
