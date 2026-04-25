# Caching Strategy Skill

Designs and implements a caching layer for a FastAPI application using Redis.

## Inputs
- Endpoints or data patterns to cache
- Cache invalidation requirements
- Consistency requirements (strong / eventual)
- Expected TTLs per resource type

## Outputs
- `app/cache/` — Redis cache client and decorators
- `app/cache/keys.py` — centralized cache key definitions
- Updated service layer with cache read-through / write-through logic
- `tests/test_cache.py`

## Workflow
1. Identify cacheable resources (read-heavy, low mutation rate)
2. Define cache key namespacing: `<app>:<resource>:<id>`
3. Implement async Redis client with connection pooling
4. Implement `@cache_response(ttl=...)` decorator for route handlers
5. Implement cache invalidation hooks on write operations
6. Add cache miss metrics via the observability layer
7. Write tests with a fake/mock Redis backend

## Rules
- Never cache sensitive PII without encryption
- Always set a TTL — no indefinite cache entries
- Use cache-aside for complex aggregations; write-through for user-facing entities
- Document cache TTL decisions in code comments
