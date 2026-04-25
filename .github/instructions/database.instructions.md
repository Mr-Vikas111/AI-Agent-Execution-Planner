---
applyTo: "**/models/**/*.py,**/migrations/**/*.py,**/repositories/**/*.py"
---

# Database Instructions

## ORM
- Use **SQLAlchemy 2.x** with the declarative base and `Mapped` type hints
- All models in `app/models/`; one model per file
- Every model must define `__tablename__` explicitly

## Naming Conventions
- Tables: `snake_case` plural (e.g., `user_accounts`)
- Columns: `snake_case`
- Foreign keys: `<table>_id` (e.g., `user_id`)
- Indexes: `ix_<table>_<column>`
- Constraints: `uq_<table>_<column>`, `ck_<table>_<column>`

## Migrations
- All schema changes via **Alembic** — never via raw DDL in app code
- Each migration must have both `upgrade()` and `downgrade()`
- Migration files named: `<timestamp>_<short_description>.py`
- Test migrations on a clean database before merging

## Query Patterns
- Use the **repository pattern** — no raw queries in route handlers
- Always use parameterized queries; never format SQL strings with user input
- Limit result sets; always paginate large queries

## Transactions
- Use explicit transactions for multi-step writes
- Roll back on any exception within a transaction block

## Connection Management
- Use a single async engine per application instance
- Use `AsyncSession` with `expire_on_commit=False` for async contexts
- Never hold a session open across HTTP request boundaries
