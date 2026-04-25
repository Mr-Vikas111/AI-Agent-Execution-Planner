# Auth System Generator Skill

Generates a complete authentication and authorization system for a FastAPI application.

## Inputs
- Auth strategy: JWT / OAuth2 / API Key (or combination)
- User model fields (beyond defaults)
- Role definitions and permission matrix
- Token expiry requirements

## Outputs
- `app/auth/` — auth module with token creation, validation, hashing
- `app/models/user.py` — User and Role SQLAlchemy models
- `app/routers/auth.py` — login, logout, refresh, register endpoints
- `app/dependencies/auth.py` — `get_current_user` FastAPI dependency
- `migrations/<timestamp>_add_auth_tables.py`
- `tests/test_auth.py`

## Workflow
1. Generate User and Role models with bcrypt password hashing
2. Generate JWT utilities (create, decode, refresh)
3. Generate auth router (POST /auth/login, /auth/logout, /auth/refresh)
4. Generate `get_current_user` and `require_role` dependencies
5. Generate Alembic migration
6. Generate tests covering auth flows and edge cases

## Security Requirements
- Passwords must be hashed with bcrypt (cost factor ≥ 12)
- JWTs must use HS256 or RS256; never HS512 without explicit request
- Refresh tokens stored server-side (Redis or DB); short-lived access tokens
- Implement rate limiting on login endpoint
- Invalidate all tokens on password change or account lock
