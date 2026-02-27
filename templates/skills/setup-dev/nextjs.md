# Setup Dev Environment

Set up {{PROJECT_NAME}} for local development.

## Prerequisites

- Node.js 18+
- npm

## Steps

1. Install dependencies:
   ```bash
   npm install
   ```

2. Copy environment variables:
   ```bash
   cp .env.example .env.local
   ```

3. Fill in values in `.env.local`

4. Start the dev server:
   ```bash
   npm run dev
   ```

5. Open http://localhost:3000

## Useful commands

- `npm run build` — Production build
- `npm run lint` — Run ESLint
- `npm run start` — Start production server
