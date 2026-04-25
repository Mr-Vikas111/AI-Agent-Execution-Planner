#!/usr/bin/env bash
# .github/scripts/bootstrap.sh
# Sets up the local development environment from scratch.
set -euo pipefail

echo "==> Bootstrapping AI Execution environment"

# ---- Python ----
echo "--> Installing Python dependencies"
python -m pip install --upgrade pip
pip install -r requirements.txt

if [[ -f requirements-dev.txt ]]; then
  pip install -r requirements-dev.txt
fi

# ---- Node.js (frontend) ----
if [[ -f package.json ]]; then
  echo "--> Installing Node.js dependencies"
  npm ci
fi

if [[ -d frontend && -f frontend/package.json ]]; then
  echo "--> Installing frontend dependencies"
  (cd frontend && npm ci)
fi

# ---- Environment file ----
if [[ ! -f .env ]]; then
  if [[ -f .env.example ]]; then
    echo "--> Copying .env.example to .env"
    cp .env.example .env
    echo "    !! Edit .env and fill in your secrets before running the app."
  else
    echo "--> No .env.example found; skipping .env setup"
  fi
fi

# ---- Pre-commit hooks ----
if command -v pre-commit &> /dev/null; then
  echo "--> Installing pre-commit hooks"
  pre-commit install
fi

echo "==> Bootstrap complete."
