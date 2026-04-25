---
description: Prompt templates for backend development tasks.
applyTo: "**/backend/**"
---

# Backend Prompt Templates

## Generate FastAPI Endpoint
```
Create a FastAPI endpoint for [RESOURCE].
- Method: [GET|POST|PUT|DELETE]
- Path: /api/v1/[resource]
- Request body: [schema description]
- Response: [schema description]
- Auth: [required|optional|none]
Include Pydantic schemas, service layer call, and error handling.
```

## Generate SQLAlchemy Model
```
Create a SQLAlchemy 2.x model for [ENTITY].
Fields: [field list with types and constraints]
Relationships: [relationship descriptions]
Include __tablename__, indexes, and an Alembic migration stub.
```

## Generate Alembic Migration
```
Generate an Alembic migration script to [DESCRIPTION].
Include both upgrade() and downgrade() functions.
```
