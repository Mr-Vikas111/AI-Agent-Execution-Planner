# AI Execution Platform

An AI-native development platform where specialized agents collaborate to automate software engineering tasks — from code generation and testing to security review and deployment.

## Features
- **Multi-agent orchestration** — specialist agents for backend, frontend, security, and testing
- **Task graph execution** — dependency-aware, concurrent task dispatch
- **Real tool execution** — agents write files, run tests, open PRs, and run migrations
- **Event-driven** — async event bus for observability and extensibility
- **Memory layers** — short-term (run-scoped), long-term (persistent), vector store (semantic search)
- **Full observability** — structured logging, OpenTelemetry tracing, Prometheus metrics

## Quick Start
```bash
git clone <repo-url> && cd <repo>
bash .github/scripts/bootstrap.sh
cp .env.example .env   # fill in your secrets
docker compose up -d postgres redis
alembic upgrade head
python .github/scripts/run_local.py --goal "Add a user registration endpoint"
```

## Documentation
- [Architecture](docs/architecture.md)
- [Agent Design](docs/agent-design.md)
- [Onboarding](docs/onboarding.md)
- [Contributing](CONTRIBUTING.md)
- [Security](SECURITY.md)

## Stack
| Layer | Technology |
|---|---|
| Backend | Python 3.12, FastAPI, SQLAlchemy 2, Alembic |
| Frontend | TypeScript, React 18, Next.js 14, Tailwind |
| Database | PostgreSQL 15 |
| Queue | Celery + Redis |
| AI | OpenAI GPT-4o / o3 |
| Observability | OpenTelemetry, Prometheus |
| CI/CD | GitHub Actions |

## License
MIT
