#!/usr/bin/env python3
"""Build and check the bilingual Senior Web Expert skill.

Sources (edit these):
  de/senior-web-expert/   German skill (SKILL.md + references/)
  en/senior-web-expert/   English skill (same file names, same content)

Generated (never edit by hand):
  senior-web-expert-de.md        all German files combined, to attach in any chat
  senior-web-expert-en.md        all English files combined
  dist/senior-web-expert-de.skill  German skill package
  dist/senior-web-expert-en.skill  English skill package

Usage:
  python3 scripts/build.py                  build everything
  python3 scripts/build.py --check          fail if generated files are out of date
  python3 scripts/build.py --check-sync REF  fail if de/ and en/ differ in file set,
                                            or if since REF only one language changed
  python3 scripts/build.py --one-sided REF  print "de" or "en" if only that language
                                            changed since REF, otherwise nothing
"""
from __future__ import annotations

import argparse
import io
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = "senior-web-expert"
LANGS = ("de", "en")

# Order of the reference files in the combined .md file.
ORDER = [
    "ablaeufe.md",
    "design-ux.md",
    "unslop.md",
    "entwicklung.md",
    "sicherheit-performance.md",
    "seo-marketing.md",
    "cms-ecommerce.md",
    "recht-schweiz.md",
    "devops-git-wartung.md",
    "business-kunden.md",
    "starter-vorlagen.md",
    "beispiele.md",
    "testfaelle.md",
]

TEXT = {
    "de": {
        "title_from": "# Senior Web Expert – Arbeitsanweisung",
        "title_to": "# Senior Web Expert – Arbeitsanweisung für KI-Assistenten",
        "note": "> **Anleitung:** Diese Datei zu Beginn eines Chats mitgeben. Der Assistent arbeitet ab dann nach diesen Regeln. Die Nachschlage-Teile (`references/…`) folgen weiter unten in dieser Datei.\n",
        "appendix": "Anhang",
        "end": "*Ende der Anweisung. Bestätige kurz, dass du nach diesen Regeln arbeitest, und frage dann nach dem Projekt.*",
        "generated": "<!-- Automatisch erzeugt aus de/senior-web-expert/ mit scripts/build.py. Nicht von Hand bearbeiten. -->",
    },
    "en": {
        "title_from": "# Senior Web Expert – Working Instructions",
        "title_to": "# Senior Web Expert – Working Instructions for AI Assistants",
        "note": "> **How to use:** Attach this file at the start of a chat. From then on the assistant works by these rules. The reference parts (`references/…`) follow further down in this file.\n",
        "appendix": "Appendix",
        "end": "*End of instructions. Briefly confirm that you will work by these rules, then ask about the project.*",
        "generated": "<!-- Generated automatically from en/senior-web-expert/ by scripts/build.py. Do not edit by hand. -->",
    },
}

FIXED_DATE = (2026, 1, 1, 0, 0, 0)  # deterministic zip timestamps


def skill_dir(lang: str) -> Path:
    return ROOT / lang / SKILL


def files_of(lang: str) -> list[str]:
    base = skill_dir(lang)
    return sorted(str(p.relative_to(base)) for p in base.rglob("*") if p.is_file())


def combined_md(lang: str) -> str:
    t = TEXT[lang]
    base = skill_dir(lang)
    skill = (base / "SKILL.md").read_text(encoding="utf-8")
    if not skill.startswith("---\n"):
        raise SystemExit(f"{lang}/SKILL.md: frontmatter missing")
    body = skill.split("---\n", 2)[2].lstrip("\n")
    if t["title_from"] not in body:
        raise SystemExit(f"{lang}/SKILL.md: expected title '{t['title_from']}'")
    body = body.replace(t["title_from"], t["title_to"], 1)
    first_quote = body.find("\n> ")
    body = body[: first_quote + 1] + t["note"] + body[first_quote + 1 :]

    refs_dir = base / "references"
    present = sorted(p.name for p in refs_dir.glob("*.md"))
    missing = [f for f in ORDER if f not in present]
    extra = [f for f in present if f not in ORDER]
    if missing:
        raise SystemExit(f"{lang}: reference files missing: {missing}")

    parts = [t["generated"] + "\n\n" + body.rstrip("\n")]
    for name in ORDER + extra:
        text = (refs_dir / name).read_text(encoding="utf-8").rstrip("\n")
        first, rest = text.split("\n", 1)
        parts.append(f"# {t['appendix']}: references/{name} – {first.lstrip('# ').strip()}\n{rest}")
    return "\n\n---\n\n".join(parts) + "\n\n---\n\n" + t["end"] + "\n"


def skill_zip(lang: str) -> bytes:
    base = skill_dir(lang)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in files_of(lang):
            info = zipfile.ZipInfo(f"{SKILL}/{rel}", date_time=FIXED_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, (base / rel).read_bytes())
    return buf.getvalue()


def outputs() -> dict[Path, bytes]:
    out: dict[Path, bytes] = {}
    for lang in LANGS:
        out[ROOT / f"{SKILL}-{lang}.md"] = combined_md(lang).encode("utf-8")
        out[ROOT / "dist" / f"{SKILL}-{lang}.skill"] = skill_zip(lang)
    return out


def check_file_sets() -> list[str]:
    de, en = set(files_of("de")), set(files_of("en"))
    errors = []
    if de - en:
        errors.append(f"Only in de/: {sorted(de - en)}")
    if en - de:
        errors.append(f"Only in en/: {sorted(en - de)}")
    return errors


def changed_langs(ref: str) -> set[str]:
    res = subprocess.run(
        ["git", "diff", "--name-only", f"{ref}...HEAD", "--", "de/", "en/"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    )
    langs = set()
    for line in res.stdout.splitlines():
        top = line.split("/", 1)[0]
        if top in LANGS:
            langs.add(top)
    return langs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--check-sync", metavar="REF")
    ap.add_argument("--one-sided", metavar="REF")
    args = ap.parse_args()

    if args.one_sided:
        langs = changed_langs(args.one_sided)
        if len(langs) == 1:
            print(next(iter(langs)))
        return 0

    if args.check_sync:
        errors = check_file_sets()
        langs = changed_langs(args.check_sync)
        if len(langs) == 1:
            only = next(iter(langs))
            other = "en" if only == "de" else "de"
            errors.append(
                f"Only {only}/ was changed. Make the same change in {other}/ "
                "(or let the GitHub Action translate it automatically)."
            )
        for e in errors:
            print(f"::error::{e}")
        if errors:
            return 1
        print("Languages in sync.")
        return 0

    errors = check_file_sets()
    if errors:
        for e in errors:
            print(f"::error::{e}")
        return 1

    stale = []
    for path, data in outputs().items():
        if args.check:
            if not path.exists() or path.read_bytes() != data:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            print(f"built {path.relative_to(ROOT)}")
    if stale:
        print("::error::Generated files are out of date. Run: python3 scripts/build.py")
        for s in stale:
            print(f"  - {s}")
        return 1
    if args.check:
        print("Generated files are up to date.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
