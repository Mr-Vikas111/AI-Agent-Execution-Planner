---
applyTo: "**"
---

# Coding Standards

## General
- Prioritize readability — code is read far more than it is written
- One concern per function/method; keep functions under 40 lines
- Avoid magic numbers and strings — use named constants or enums
- Delete dead code; do not comment it out

## Python
- Python 3.12+; use built-in generics (`list[str]` not `List[str]`)
- Type-annotate all function signatures
- Use `dataclasses` or Pydantic for data containers
- Follow **PEP 8**; enforced via `ruff`
- Maximum line length: 100 characters

## TypeScript
- `strict: true` in `tsconfig.json`
- Prefer `interface` for object shapes, `type` for unions/aliases
- No `any` — use `unknown` and narrow types explicitly
- Use `const` by default; `let` only when reassignment is needed

## Naming
- Variables & functions: `camelCase` (TS), `snake_case` (Python)
- Classes & types: `PascalCase`
- Constants: `UPPER_SNAKE_CASE`
- Files: `kebab-case` (TS/JS), `snake_case` (Python)

## Comments & Docs
- Write self-documenting code; add comments only for non-obvious logic
- Public APIs must have docstrings (Python) or JSDoc (TypeScript)
- TODO comments must include an issue reference: `# TODO(#123): ...`

## Git
- Commit messages: `<type>(<scope>): <short description>` (Conventional Commits)
- One logical change per commit
- Feature branches off `main`; name: `<type>/<ticket>-<description>`

## Secrets & Sensitive Files
- **Never** hardcode secrets, passwords, tokens, or API keys — use `os.environ.get()` (Python) or `process.env.KEY` (TS)
- **Never** read, open, print, or log `.env` files or any file matching: `*.pem`, `*.key`, `*.p12`, `*.crt`, `id_rsa`, `id_ed25519`, `*.secret`, `*credentials*`
- Always provide a `.env.example` with placeholder values; never commit the real `.env`
- `.gitignore` must include `.env`, `.env.*`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `*.crt`, `*.cert`, `.netrc`, `.aws/credentials`
- Use a secrets manager (e.g., AWS Secrets Manager, Vault) for production credentials — never flat files
- Log entries must never contain secret values; mask them as `***` if they must be referenced
- Rotate any secret that was accidentally exposed immediately
