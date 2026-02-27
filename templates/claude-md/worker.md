# {{PROJECT_NAME}}

{{DESCRIPTION}}

## Architecture

Cloudflare Worker using Hono framework with TypeScript.

- `src/index.ts` — Hono app with route definitions
- `wrangler.toml` — Cloudflare Workers configuration
- `package.json` — Dependencies and scripts

## Local development

```bash
npm install
npm run dev
```

Worker runs at http://localhost:8787.

## Environment variables

Copy `.env.example` to `.dev.vars` and fill in values. Production secrets are set via `wrangler secret put`.

## Key conventions

- Use Hono's routing and middleware — no raw Worker APIs
- TypeScript strict mode
- Keep handlers small; extract logic into separate modules
- Use Workers KV or D1 for persistence (configure in wrangler.toml)

## Commits

- Write concise commit messages that explain the "why"
- One logical change per commit
