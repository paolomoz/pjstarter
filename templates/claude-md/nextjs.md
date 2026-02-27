# {{PROJECT_NAME}}

{{DESCRIPTION}}

## Architecture

Next.js 15 app with App Router, TypeScript, and Tailwind CSS.

- `src/app/` — App Router pages and layouts
- `src/components/` — React components
- `src/lib/` — Shared utilities and helpers
- `public/` — Static assets

## Local development

```bash
npm install
npm run dev
```

App runs at http://localhost:3000.

## Environment variables

Copy `.env.example` to `.env.local` and fill in values.

## Key conventions

- Use App Router (`src/app/`) for all routing — no pages directory
- Server Components by default; add `"use client"` only when needed
- Tailwind for styling — no CSS modules or styled-components
- Use `@/` path alias for imports from `src/`
- Collocate components with their routes when page-specific

## Commits

- Write concise commit messages that explain the "why"
- One logical change per commit
