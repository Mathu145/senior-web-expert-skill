# Starter-Vorlagen

Vorlagen für einen sauberen Projektstart. An Stack und Projekt anpassen, nicht blind kopieren.

## Ordnerstruktur (Beispiel Next.js / TypeScript)
```
projekt/
├── .github/
│   ├── workflows/ci.yml
│   └── pull_request_template.md
├── docs/
│   └── adr/                 # Architekturentscheidungen
├── public/                  # statische Dateien, Favicons
├── src/
│   ├── app/                 # Seiten und Routen
│   ├── components/
│   │   ├── ui/              # Basis-Komponenten (Button, Input …)
│   │   └── sections/        # Seitenabschnitte
│   ├── lib/                 # Hilfsfunktionen, API-Clients
│   ├── styles/              # globale Styles, Design Tokens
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

## .gitignore (Grundgerüst)
```gitignore
# Abhängigkeiten
node_modules/
vendor/

# Builds
.next/
dist/
build/
out/

# Umgebungsvariablen (nur .env.example committen)
.env
.env.*
!.env.example

# Logs und Caches
*.log
.cache/
coverage/

# Betriebssystem und Editor
.DS_Store
Thumbs.db
.idea/
.vscode/*
!.vscode/extensions.json
```

## .env.example
```bash
# Kopieren nach .env und Werte eintragen. Niemals echte Werte committen.
NODE_ENV=development
SITE_URL=http://localhost:3000

# Datenbank
DATABASE_URL=postgresql://user:password@localhost:5432/projekt

# E-Mail
SMTP_HOST=
SMTP_USER=
SMTP_PASSWORD=

# Drittanbieter
STRIPE_SECRET_KEY=
STRIPE_WEBHOOK_SECRET=
```

## .github/pull_request_template.md
```markdown
## Zweck
<!-- Was löst dieser Pull Request und warum? Ticket verlinken. -->

## Änderungen
-

## Testen
1.
2.

## Screenshots (bei UI-Änderungen)
| Vorher | Nachher |
|---|---|
|  |  |

## Checkliste
- [ ] Lint, Typen und Tests grün
- [ ] Mobile, Tablet und Desktop geprüft
- [ ] Barrierefreiheit geprüft (Tastatur, Kontraste, Labels)
- [ ] Keine Secrets im Code
- [ ] Dokumentation aktualisiert (falls nötig)

## Risiken und Hinweise
```

## .github/workflows/ci.yml (GitHub Actions, Node mit pnpm)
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
Versionen der Actions und von Node vor dem Einsatz auf den aktuellen Stand prüfen. Für End-to-End-Tests einen eigenen Job mit Playwright ergänzen.

## README.md
```markdown
# Projektname

Kurzbeschreibung: Was ist das, für wen, Link zur Live- und Staging-Seite.

## Tech-Stack
- Framework, Sprache, Datenbank, Hosting

## Voraussetzungen
- Node 22, pnpm, Docker (für die Datenbank)

## Setup
1. Repository klonen
2. `cp .env.example .env` und Werte eintragen
3. `pnpm install`
4. `pnpm dev` → http://localhost:3000

## Befehle
| Befehl | Zweck |
|---|---|
| `pnpm dev` | Entwicklungsserver |
| `pnpm test` | Tests |
| `pnpm build` | Produktions-Build |

## Git-Workflow
Branches `feature/…`, `fix/…`, `hotfix/…`; Pull Request mit grüner CI und Review; Squash Merge.

## Deployment
Automatisch über CI/CD: Pull Request → Preview, Merge in `main` → Produktion.

## Architektur und Entscheidungen
Siehe `docs/adr/`.

## Kontakt
Verantwortliche Person, Support.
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

## Architekturentscheidung (docs/adr/0001-titel.md)
```markdown
# 0001 – Titel der Entscheidung
Datum: TT.MM.JJJJ · Status: angenommen

## Kontext
Welches Problem, welche Rahmenbedingungen?

## Entscheidung
Was wurde entschieden?

## Alternativen
Welche Optionen wurden geprüft und warum verworfen?

## Folgen
Vorteile, Nachteile, was ist jetzt zu beachten?
```
