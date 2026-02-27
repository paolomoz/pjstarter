# {{PROJECT_NAME}}

{{DESCRIPTION}}

## Architecture

Python FastAPI application with pydantic-settings for configuration.

- `src/main.py` — FastAPI app entrypoint and route definitions
- `src/config.py` — Settings via pydantic-settings (reads from env)
- `tests/` — Test suite

## Local development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn src.main:app --reload
```

API runs at http://localhost:8000. Docs at http://localhost:8000/docs.

## Environment variables

Copy `.env.example` to `.env` and fill in values.

## Key conventions

- Use type hints everywhere
- Pydantic models for request/response schemas
- Settings via `src/config.py` — never hardcode config values
- Use `ruff` for linting and formatting
- Tests with `pytest`

## Commits

- Write concise commit messages that explain the "why"
- One logical change per commit
