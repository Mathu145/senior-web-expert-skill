# Rules for working in this repository

This repository contains the Claude skill "Senior Web Expert" in two languages.

- `de/senior-web-expert/` (German) and `en/senior-web-expert/` (English) are the sources. They must always contain the same files with the same content.
- **Every change must be made in both languages in the same pull request.** Never change only one language. German uses Swiss spelling ("ss", no "ß").
- After every change run `python3 scripts/build.py`. Never edit `senior-web-expert-de.md`, `senior-web-expert-en.md` or `dist/*.skill` by hand; they are generated.
- Update the version, the date and the changelog at the end of both `SKILL.md` files.
- Never commit or push to `main`. Work on a branch (`feature/…`, `fix/…`, `docs/…`), use Conventional Commits, and after each task offer to open a pull request. Never merge yourself.
- Before finishing, run `python3 scripts/build.py --check` and `python3 scripts/build.py --check-sync origin/main`.
