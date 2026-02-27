# pjstarter

CLI tool that bootstraps new projects with Paolo's preferred setup: GitHub repo, CLAUDE.md, skills, and project scaffolding.

## Architecture

Single bash script (`pjstarter`) with external template files. No build step.

- `pjstarter` — Main bash script (~300 lines). Handles arg parsing, interactive prompts, scaffolding, template rendering, git init, and GitHub repo creation.
- `templates/claude-md/` — CLAUDE.md templates per project type
- `templates/gitignore/` — .gitignore templates per project type
- `templates/skills/deploy/` — Deploy skill templates per project type
- `templates/skills/setup-dev/` — Dev setup skill templates per project type
- `templates/env-example/` — .env.example templates per project type
- `templates/scaffolding/python/` — Python project template files (main.py, config.py, pyproject.toml)
- `templates/scaffolding/worker/` — Cloudflare Worker template files (index.ts, package.json, wrangler.toml)

## Supported project types

- `nextjs` — Next.js + TypeScript + Tailwind (uses create-next-app)
- `python` — Python + FastAPI + pydantic-settings
- `fullstack` — Python backend + Next.js frontend monorepo
- `worker` — Cloudflare Workers + Hono + TypeScript

## Template placeholders

Templates use `{{PROJECT_NAME}}` and `{{DESCRIPTION}}` — replaced via `sed` at generation time.

## How to test

```bash
./pjstarter --name testproj --type python --desc "Test project"
```

Verify the created directory has correct structure, CLAUDE.md, skills, git history, and GitHub remote.

## Key conventions

- Keep the script POSIX-friendly but bash is fine (uses `#!/usr/bin/env bash`)
- `set -euo pipefail` for safety
- Templates are plain text files with sed-friendly placeholders
- Next.js scaffolding delegates to `create-next-app`; Python and Worker use template files
- Fullstack combines Python templates (backend) + create-next-app (frontend)

## Commits

- Write concise commit messages that explain the "why"
- One logical change per commit
