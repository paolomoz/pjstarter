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
   cp .env.example .dev.vars
   ```

3. Fill in values in `.dev.vars`

4. Start the dev server:
   ```bash
   npm run dev
   ```

5. Open http://localhost:8787

## Useful commands

- `npm run deploy` — Deploy to Cloudflare
- `npx wrangler tail` — Stream production logs
- `npx tsc --noEmit` — Type-check without building
