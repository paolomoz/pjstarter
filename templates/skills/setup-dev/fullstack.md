# Setup Dev Environment

Set up {{PROJECT_NAME}} for local development.

## Prerequisites

- Python 3.11+
- Node.js 18+
- npm

## Backend

1. Create and activate a virtual environment:
   ```bash
   cd backend
   python -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -e ".[dev]"
   ```

3. Copy environment variables:
   ```bash
   cp ../.env.example .env
   ```

4. Start the backend:
   ```bash
   uvicorn src.main:app --reload
   ```

Backend runs at http://localhost:8000.

## Frontend

1. Install dependencies:
   ```bash
   cd frontend
   npm install
   ```

2. Copy environment variables:
   ```bash
   cp ../.env.example .env.local
   ```

3. Set `NEXT_PUBLIC_API_URL=http://localhost:8000` in `.env.local`

4. Start the frontend:
   ```bash
   npm run dev
   ```

Frontend runs at http://localhost:3000.
