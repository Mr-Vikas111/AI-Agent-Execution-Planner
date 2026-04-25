# API Integration Skill

Generates a fully typed API client and integration layer for a third-party or internal REST API.

## Inputs
- OpenAPI spec (URL or file path), or manual endpoint descriptions
- Target module path in the codebase
- Authentication type: bearer / api-key / oauth2

## Outputs
- `services/<name>_client.py` — async HTTP client (httpx)
- `schemas/<name>.py` — Pydantic response/request models
- `tests/test_<name>_client.py` — unit tests with mocked responses

## Workflow
1. Parse the OpenAPI spec or endpoint descriptions
2. Generate Pydantic schemas for each request/response body
3. Generate an async httpx client class with retry and timeout config
4. Add authentication header injection via a dependency or constructor param
5. Write unit tests mocking all HTTP calls
6. Run the test suite to validate

## Rules
- Never log full response bodies (may contain PII)
- Always set explicit timeouts on HTTP calls
- Respect rate limits — add a configurable retry-after backoff
