# Setup Dev Environment

Set up {{PROJECT_NAME}} for local development.

## Prerequisites

- Python 3.11+

## Steps

1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -e ".[dev]"
   ```

3. Copy environment variables:
   ```bash
   cp .env.example .env
   ```

4. Fill in values in `.env`

5. Start the dev server:
   ```bash
   uvicorn src.main:app --reload
   ```

6. Open http://localhost:8000/docs

## Useful commands

- `pytest` — Run tests
- `ruff check .` — Lint
- `ruff format .` — Format code
