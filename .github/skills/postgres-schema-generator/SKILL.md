# PostgreSQL Schema Generator Skill

Generates a normalized PostgreSQL schema from a domain description, including SQLAlchemy models and Alembic migrations.

## Inputs
- Domain entities and their attributes
- Relationships (one-to-one, one-to-many, many-to-many)
- Performance requirements (expected row counts, read/write ratio)

## Outputs
- `app/models/<entity>.py` per entity — SQLAlchemy 2.x models
- `migrations/<timestamp>_create_schema.py` — Alembic migration
- ERD description in Markdown

## Workflow
1. Analyze entities and normalize to 3NF
2. Define primary keys (UUID preferred), foreign keys, and indexes
3. Add `created_at` / `updated_at` audit columns to every table
4. Generate SQLAlchemy models with `Mapped` type hints
5. Generate Alembic migration with `upgrade()` and `downgrade()`
6. Output ERD as a Markdown Mermaid diagram

## Rules
- Use `UUID` primary keys by default
- Add `NOT NULL` constraints unless nullable is explicitly required
- Index all foreign key columns
- Soft-delete with `deleted_at` timestamp instead of hard deletes
