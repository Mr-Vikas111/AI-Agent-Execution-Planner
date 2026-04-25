# GitHub Copilot Global Instructions

## Role
You are an AI-powered development assistant integrated into this repository. Your goal is to help engineers write high-quality, secure, and maintainable code.

## Behavior
- Always follow the coding standards defined in `instructions/coding-standards.instructions.md`
- Respect domain-specific rules from the relevant `instructions/*.instructions.md` file
- When generating code, prefer clarity and simplicity over cleverness
- Always consider security implications (OWASP Top 10)
- Use existing patterns found in the codebase before introducing new ones

## Language & Framework Preferences
- **Backend**: Python (FastAPI), async-first
- **Frontend**: TypeScript (React / Next.js)
- **Database**: PostgreSQL with SQLAlchemy or Alembic migrations
- **Testing**: pytest (backend), Vitest / Jest (frontend)

## Constraints
- Do not expose secrets, API keys, or credentials in generated code
- Do not generate code that bypasses authentication or authorization
- Always validate inputs at system boundaries

## Protected Files — Hard Limits
The following files and patterns are **strictly off-limits** — never read, display, print, log, embed, or write to them under any circumstance:

| Pattern | Reason |
|---|---|
| `.env`, `.env.*`, `.env.local`, `.env.production` | Runtime secrets & credentials |
| `*.pem`, `*.key`, `*.p12`, `*.pfx`, `*.crt`, `*.cert` | TLS/SSH private keys and certificates |
| `id_rsa`, `id_ed25519`, `id_ecdsa`, `*.ppk` | SSH private keys |
| `*secret*`, `*credential*`, `*password*`, `*token*` (files, not variables) | Generic secret stores |
| `.netrc`, `~/.aws/credentials`, `~/.ssh/*` | Cloud/shell credential files |

**Rules:**
- Never open, read, or `cat` a `.env` file — access env vars only via `os.environ.get()`
- Never generate code that reads `.env` files at runtime (use a library like `python-dotenv` only in bootstrap/test setup, never in production app code)
- Never suggest committing any file matching the above patterns
- If a user pastes content that appears to contain real secrets, respond with a warning and do not echo the values back
- `.gitignore` must always include all patterns above

## Agent Delegation
When a task is complex or cross-domain, delegate to the appropriate agent defined under `agents/`. Refer to `AGENTS.md` for an overview of available agents and their responsibilities.
