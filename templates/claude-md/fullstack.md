# {{PROJECT_NAME}}

{{DESCRIPTION}}

## Architecture

Fullstack monorepo: Python/FastAPI backend + Next.js frontend.

- `backend/src/main.py` — FastAPI app entrypoint and routes
- `backend/src/config.py` — Backend settings via pydantic-settings
- `backend/tests/` — Backend test suite
- `frontend/src/app/` — Next.js App Router pages and layouts
- `frontend/src/components/` — React components
- `frontend/src/lib/` — Frontend utilities

## Local development

Backend:
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn src.main:app --reload
```

Frontend:
```bash
cd frontend
npm install
npm run dev
```

Backend runs at http://localhost:8000, frontend at http://localhost:3000.

## Environment variables

Copy `.env.example` to `.env` (backend) and `.env.local` (frontend). Fill in values.

## Key conventions

- Backend: type hints, pydantic models, ruff for linting
- Frontend: App Router, Server Components by default, Tailwind for styling
- API calls from frontend go through `NEXT_PUBLIC_API_URL`
- Keep backend and frontend concerns separated

## Commits

- Write concise commit messages that explain the "why"
- One logical change per commit
