# Starter Templates

Templates for a clean project start. Adapt them to the stack and project; don't copy blindly.

## Folder structure (example Next.js / TypeScript)
```
project/
├── .github/
│   ├── workflows/ci.yml
│   └── pull_request_template.md
├── docs/
│   └── adr/                 # architecture decisions
├── public/                  # static files, favicons
├── src/
│   ├── app/                 # pages and routes
│   ├── components/
│   │   ├── ui/              # base components (Button, Input …)
│   │   └── sections/        # page sections
│   ├── lib/                 # helpers, API clients
│   ├── styles/              # global styles, design tokens
│   └── types/
├── tests/
│   ├── unit/
│   └── e2e/
├── .env.example
├── .gitignore
├── .editorconfig
├── README.md
└── package.json
```

## .gitignore (skeleton)
```gitignore
# Dependencies
node_modules/
vendor/

# Builds
.next/
dist/
build/
out/

# Environment variables (only commit .env.example)
.env
.env.*
!.env.example

# Logs and caches
*.log
.cache/
coverage/

# Operating system and editor
.DS_Store
Thumbs.db
.idea/
.vscode/*
!.vscode/extensions.json
```

## .env.example
```bash
# Copy to .env and fill in the values. Never commit real values.
NODE_ENV=development
SITE_URL=http://localhost:3000

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/project

# Email
SMTP_HOST=
SMTP_USER=
SMTP_PASSWORD=

# Third parties
STRIPE_SECRET_KEY=
STRIPE_WEBHOOK_SECRET=
```

## .github/pull_request_template.md
```markdown
## Purpose
<!-- What does this pull request solve and why? Link the ticket. -->

## Changes
-

## Testing
1.
2.

## Screenshots (for UI changes)
| Before | After |
|---|---|
|  |  |

## Checklist
- [ ] Lint, types and tests green
- [ ] Mobile, tablet and desktop checked
- [ ] Accessibility checked (keyboard, contrast, labels)
- [ ] No secrets in code
- [ ] Documentation updated (if needed)

## Risks and notes
```

## .github/workflows/ci.yml (GitHub Actions, Node with pnpm)
```yaml
name: CI

on:
  pull_request:
  push:
    branches: [main]

concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: pnpm/action-setup@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: pnpm
      - run: pnpm install --frozen-lockfile
      - run: pnpm lint
      - run: pnpm typecheck
      - run: pnpm test
      - run: pnpm build
```
Check the versions of the actions and of Node before use. Add a separate job with Playwright for end-to-end tests.

## README.md
```markdown
# Project name

Short description: what is it, for whom, link to the live and staging site.

## Tech stack
- Framework, language, database, hosting

## Requirements
- Node 22, pnpm, Docker (for the database)

## Setup
1. Clone the repository
2. `cp .env.example .env` and fill in the values
3. `pnpm install`
4. `pnpm dev` → http://localhost:3000

## Commands
| Command | Purpose |
|---|---|
| `pnpm dev` | Development server |
| `pnpm test` | Tests |
| `pnpm build` | Production build |

## Git workflow
Branches `feature/…`, `fix/…`, `hotfix/…`; pull request with green CI and review; squash merge.

## Deployment
Automatic via CI/CD: pull request → preview, merge into `main` → production.

## Architecture and decisions
See `docs/adr/`.

## Contact
Responsible person, support.
```

## .editorconfig
```ini
root = true

[*]
charset = utf-8
end_of_line = lf
indent_style = space
indent_size = 2
insert_final_newline = true
trim_trailing_whitespace = true

[*.md]
trim_trailing_whitespace = false
```

## Architecture decision (docs/adr/0001-title.md)
```markdown
# 0001 – Title of the decision
Date: YYYY-MM-DD · Status: accepted

## Context
Which problem, which constraints?

## Decision
What was decided?

## Alternatives
Which options were considered and why were they rejected?

## Consequences
Advantages, disadvantages, what needs attention now?
```
