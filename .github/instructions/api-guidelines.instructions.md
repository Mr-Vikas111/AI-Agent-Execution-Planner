---
applyTo: "**/routers/**/*.py,**/api/**/*.py"
---

# API Design Guidelines

## Versioning
- All endpoints prefixed with `/api/v1/`
- Introduce `/api/v2/` for breaking changes; deprecate old version with a sunset header

## URL Design
- Use nouns for resources, not verbs: `/users`, not `/getUsers`
- Nested resources for relationships: `/users/{id}/orders`
- Keep paths lowercase and hyphen-separated: `/payment-methods`

## HTTP Methods
| Action | Method | Success Code |
|---|---|---|
| List resources | GET | 200 |
| Get single resource | GET | 200 |
| Create resource | POST | 201 |
| Full update | PUT | 200 |
| Partial update | PATCH | 200 |
| Delete resource | DELETE | 204 |

## Request / Response
- Always return JSON
- Envelope list responses: `{ "data": [...], "total": N, "page": N, "page_size": N }`
- Use ISO 8601 for all timestamps: `2026-04-25T12:00:00Z`
- Enum fields as uppercase strings

## Error Format
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Human-readable message",
    "details": [{ "field": "email", "issue": "Invalid format" }]
  }
}
```

## Authentication
- Use Bearer tokens (JWT) in the `Authorization` header
- Never accept auth credentials in query parameters

## Pagination
- Offset-based default: `?page=1&page_size=20`
- Maximum page size: 100
- Include `X-Total-Count` response header

## Rate Limiting
- Return `429 Too Many Requests` with `Retry-After` header
- Document rate limits in API responses via `X-RateLimit-*` headers
