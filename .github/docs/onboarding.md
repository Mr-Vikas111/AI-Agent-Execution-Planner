# Onboarding Guide

## Prerequisites
- Python 3.12+
- Node.js 20+
- Docker & Docker Compose
- GitHub CLI (`gh`)

## Quick Start

### 1. Clone and bootstrap
```bash
git clone <repo-url>
cd <repo>
bash .github/scripts/bootstrap.sh
```

### 2. Set environment variables
Copy `.env.example` to `.env` and fill in:
```
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/dev
REDIS_URL=redis://localhost:6379/0
OPENAI_API_KEY=sk-...
GITHUB_TOKEN=ghp_...
```

### 3. Start local services
```bash
docker compose up -d postgres redis
```

### 4. Run migrations
```bash
alembic upgrade head
```

### 5. Run the backend
```bash
uvicorn app.main:app --reload
```

### 6. Run the frontend
```bash
cd frontend && npm run dev
```

## Running the AI Orchestrator Locally
```bash
python .github/scripts/run_local.py --goal "Add a product listing endpoint"
```

## Running Tests
```bash
# Backend
pytest tests/ --cov=app

# Frontend
npm run test
```

## Key Files to Know
| File | Purpose |
|---|---|
| `.github/copilot-instructions.md` | Global AI behavior |
| `.github/AGENTS.md` | Agent overview |
| `.github/docs/architecture.md` | System architecture |
| `.github/configs/agents.yaml` | Agent registry |
| `.github/configs/models.yaml` | LLM model assignments |
| `orchestration/engine/orchestrator.py` | Execution entry point |

## Contributing
See [CONTRIBUTING.md](../CONTRIBUTING.md).
