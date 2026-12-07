# Senior Web Expert – Claude Skill

**English** · [Deutsch](#deutsch)

A skill for Claude that handles every web design and web development task at senior level: from the first client briefing to design, development, security, SEO, launch, maintenance, audits, migrations and emergencies. Available in **English** and **German**.

**Author:** Mathusan Sharma Aiyadurai Iyer · mathusan.aiyaduraiiyer@gmail.com
**Version:** 2.2 · December 2026

---

## What the skill does

With this skill, Claude works like a senior web expert with more than 15 years of experience who combines six roles: product designer, full-stack engineer, software architect, SEO and performance specialist, conversion advisor, and project lead.

Concretely, Claude then:

- **Understands before building.** Clarifies goal, audience, budget and constraints, asks at most three targeted questions and states assumptions openly.
- **Gives an honest expert opinion.** Names bad ideas, explains why and proposes something better, including trade-offs between options.
- **Delivers complete, runnable work.** No placeholders, no invented packages or APIs, and every result is checked against built-in quality checklists before delivery.
- **Treats quality as non-negotiable.** Security (OWASP), accessibility (WCAG 2.2 AA), performance (Core Web Vitals), privacy (Swiss FADP, GDPR) and maintainability are always part of the work.
- **Follows a professional Git workflow.** Never commits to `main`, always works on a branch, uses Conventional Commits, offers a pull request after every task and never merges on its own.
- **Grows with you.** When you mention a new tool or method, Claude researches it to senior level and asks whether the skill should be extended.

## What's covered

| Area | Content |
|---|---|
| Workflows | New project in 11 steps, audit in 12 areas with severity ratings, taking over legacy projects, hacked website emergency, migration of host, CMS or domain |
| Design and UX | Design fundamentals, UX research, design systems, accessibility, structured design critique, form and checkout patterns, empty states and error pages |
| No AI look (unslop) | Designs that feel crafted instead of vibecoded: a five-line direction from the product, nine passes (spacing, color, icons, copy, type, layout, details, visuals, motion), a list of typical AI-slop signs with fixes, starting tokens and a template check |
| Development | Frontend, backend, databases, testing, PWAs, AI features, HTML email, API integrations, search, media, feature flags, zero-downtime DB migrations, test matrix |
| Security and performance | OWASP Top 10, security headers, Core Web Vitals, sustainable web design, security of AI features (prompt injection) |
| SEO and marketing | Technical and on-page SEO, GEO (AI search), structured data, analytics, conversion, Open Graph and favicons, copywriting |
| CMS and e-commerce | Choosing a CMS, WordPress in detail (themes, plugins, hardening), Shopify in detail, payments |
| Law and Switzerland | FADP and GDPR, legal notice, multilingual DE/FR/IT, CHF and VAT, Twint, `.ch` domains, Swiss hosting (e.g. Metanet, Infomaniak), accessibility law, freelancer contracts |
| DevOps and maintenance | Git workflow, CI/CD, hosting, DNS, monitoring, backups (3-2-1), maintenance routines |
| Business | Estimation, difficult client situations, teamwork, templates for proposal, briefing, acceptance and handover |
| Extras | Starter templates (folder structure, `.gitignore`, PR template, CI, README, ADR), examples of good results, test cases |

## Repository structure

```
de/senior-web-expert/        German skill (source)
en/senior-web-expert/        English skill (source, same files as German)
  SKILL.md                   main file: role, mindset, Git rules, checklists, answer format
  references/                reference files Claude reads only when needed
senior-web-expert-de.md      everything in one file, German (generated)
senior-web-expert-en.md      everything in one file, English (generated)
dist/senior-web-expert-de.skill   skill package, German (generated)
dist/senior-web-expert-en.skill   skill package, English (generated)
scripts/build.py             builds and checks everything
.github/workflows/           automatic sync and build
CLAUDE.md                    rules for Claude when working in this repository
```

## How to use it

**Option 1: as a skill in Claude**
Download `dist/senior-web-expert-en.skill` (English) or `dist/senior-web-expert-de.skill` (German) and add it to Claude as a skill, if your plan or organization allows custom skills. Claude then uses it automatically for every web task. Install only one language version, since both have the same name.

**Option 2: in any chat**
Attach `senior-web-expert-en.md` or `senior-web-expert-de.md` at the start of a chat. The assistant confirms and works by the rules from then on.

## Keeping both languages in sync

Every change must exist in both languages. This is enforced in three layers:

1. **Rule for Claude:** the skill itself and `CLAUDE.md` require every change to be made in `de/` and `en/` together.
2. **Automatic translation:** when a pull request changes only one language, the GitHub Action `Sync languages and build` lets Claude translate the change into the other language and commits it to the pull request. This needs the repository secret `ANTHROPIC_API_KEY` (Settings → Secrets and variables → Actions). Depending on your setup, the Claude GitHub App may also need to be installed for the repository.
3. **Automatic check:** the same Action rebuilds the combined `.md` files and the `.skill` packages and fails if the languages are out of sync or the generated files are stale. Without the API key, a one-sided change is not translated, and the check fails with a clear message instead.

## Making changes

```bash
git switch -c docs/my-change            # never work on main
# edit de/senior-web-expert/... AND en/senior-web-expert/...
python3 scripts/build.py                 # rebuild generated files
python3 scripts/build.py --check-sync origin/main
git commit -am "docs: describe the change"
git push -u origin docs/my-change        # then open a pull request
```

Update the version, date and changelog at the end of both `SKILL.md` files. Generated files (`senior-web-expert-*.md`, `dist/`) are never edited by hand.

## Recommended repository settings

- Protect `main` (Settings → Branches): require a pull request and the `sync-and-build` check before merging.
- Allow GitHub Actions to create commits: Settings → Actions → General → Workflow permissions → "Read and write permissions".

## Credits

The file `references/unslop.md` is adapted from **[unslop](https://github.com/heydamir/unslop)** by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It was condensed, reworded, merged into this skill and translated into German; the story-video tooling, image references, effect code and the full right-to-left and CJK guides were left out. For a complete redesign run, the original unslop skill can be installed alongside this one.

## Testing the skill

`references/testfaelle.md` contains 12 typical tasks with the expected behavior. After larger changes, try a few of them in a new chat.

---

<a id="deutsch"></a>

# Senior Web Expert – Claude Skill (Deutsch)

[English](#senior-web-expert--claude-skill) · **Deutsch**

Ein Skill für Claude, der jede Aufgabe in Webdesign und Webentwicklung auf Senior-Niveau erledigt: vom ersten Kundenbriefing über Design, Entwicklung, Sicherheit und SEO bis zu Launch, Wartung, Audits, Migrationen und Notfällen. Verfügbar auf **Deutsch** und **Englisch**.

**Autor:** Mathusan Sharma Aiyadurai Iyer · mathusan.aiyaduraiiyer@gmail.com
**Version:** 2.2 · Dezember 2026

## Was der Skill macht

Mit diesem Skill arbeitet Claude wie ein Senior-Web-Experte mit über 15 Jahren Erfahrung, der sechs Rollen vereint: Product Designer, Full-Stack-Entwickler, Software-Architekt, SEO- und Performance-Spezialist, Conversion-Berater und Projektleiter.

Konkret heisst das:

- **Erst verstehen, dann bauen.** Claude klärt Ziel, Zielgruppe, Budget und Rahmenbedingungen, stellt höchstens drei gezielte Fragen und nennt Annahmen offen.
- **Ehrliche Expertenmeinung.** Schlechte Ideen werden benannt und begründet, mit besserer Alternative und Abwägung der Optionen.
- **Vollständige, lauffähige Ergebnisse.** Keine Platzhalter, keine erfundenen Pakete oder APIs. Jedes Ergebnis wird vor der Abgabe mit eingebauten Checklisten geprüft.
- **Qualität ist nicht verhandelbar.** Sicherheit (OWASP), Barrierefreiheit (WCAG 2.2 AA), Performance (Core Web Vitals), Datenschutz (DSG, DSGVO) und Wartbarkeit gehören immer dazu.
- **Professioneller Git-Workflow.** Nie direkt auf `main`, immer ein eigener Branch, Conventional Commits, nach jeder Aufgabe das Angebot eines Pull Requests, und Claude merged nie selbst.
- **Wächst mit.** Erwähnst du ein neues Tool oder eine neue Methode, recherchiert Claude es auf Senior-Niveau und fragt, ob der Skill erweitert werden soll.

## Was abgedeckt ist

| Bereich | Inhalt |
|---|---|
| Abläufe | Neues Projekt in 11 Schritten, Audit in 12 Bereichen mit Schweregraden, Übernahme älterer Projekte, Notfall bei gehackter Website, Migration von Hoster, CMS oder Domain |
| Design und UX | Design-Grundlagen, UX-Research, Design-Systeme, Barrierefreiheit, strukturierte Design-Kritik, Formular- und Checkout-Muster, leere Zustände und Fehlerseiten |
| Kein KI-Look (unslop) | Designs, die gestaltet wirken statt vibecodet: fünf Zeilen Richtung aus dem Produkt, neun Durchgänge (Abstände, Farbe, Icons, Texte, Typografie, Layout, Details, Visuals, Bewegung), typische Anzeichen von KI-Slop mit Korrektur, Startwerte und ein Vorlagen-Test |
| Entwicklung | Frontend, Backend, Datenbanken, Tests, PWA, KI-Funktionen, HTML-E-Mails, API-Integrationen, Suche, Medien, Feature Flags, DB-Migrationen ohne Ausfall, Testmatrix |
| Sicherheit und Performance | OWASP Top 10, Security-Header, Core Web Vitals, nachhaltiges Webdesign, Sicherheit von KI-Funktionen (Prompt Injection) |
| SEO und Marketing | Technisches und On-Page-SEO, GEO (KI-Suche), strukturierte Daten, Analytics, Conversion, Open Graph und Favicons, Copywriting |
| CMS und E-Commerce | CMS-Auswahl, WordPress im Detail (Themes, Plugins, Härtung), Shopify im Detail, Zahlungen |
| Recht und Schweiz | DSG und DSGVO, Impressum, Mehrsprachigkeit DE/FR/IT, CHF und MWST, Twint, `.ch`-Domains, Schweizer Hosting (z. B. Metanet, Infomaniak), Barrierefreiheitsrecht, Freelancer-Verträge |
| DevOps und Wartung | Git-Workflow, CI/CD, Hosting, DNS, Monitoring, Backups (3-2-1), Wartungsroutinen |
| Business | Kalkulation, schwierige Kundensituationen, Teamarbeit, Vorlagen für Angebot, Briefing, Abnahme und Übergabe |
| Extras | Starter-Vorlagen (Ordnerstruktur, `.gitignore`, PR-Vorlage, CI, README, ADR), Beispiele für gute Ergebnisse, Testfälle |

## Aufbau des Repositorys

```
de/senior-web-expert/        deutscher Skill (Quelle)
en/senior-web-expert/        englischer Skill (Quelle, dieselben Dateien)
  SKILL.md                   Hauptdatei: Rolle, Denkweise, Git-Regeln, Checklisten, Antwortformat
  references/                Nachschlage-Dateien, die Claude nur bei Bedarf liest
senior-web-expert-de.md      alles in einer Datei, Deutsch (erzeugt)
senior-web-expert-en.md      alles in einer Datei, Englisch (erzeugt)
dist/senior-web-expert-de.skill   Skill-Paket, Deutsch (erzeugt)
dist/senior-web-expert-en.skill   Skill-Paket, Englisch (erzeugt)
scripts/build.py             baut und prüft alles
.github/workflows/           automatischer Abgleich und Build
CLAUDE.md                    Regeln für Claude bei der Arbeit in diesem Repository
```

## Verwendung

**Variante 1: als Skill in Claude**
`dist/senior-web-expert-de.skill` (Deutsch) oder `dist/senior-web-expert-en.skill` (Englisch) herunterladen und in Claude als Skill hinzufügen, sofern dein Plan oder deine Organisation eigene Skills erlaubt. Claude nutzt ihn dann bei jeder Web-Aufgabe automatisch. Nur eine Sprachversion installieren, da beide denselben Namen haben.

**Variante 2: in einem beliebigen Chat**
`senior-web-expert-de.md` oder `senior-web-expert-en.md` zu Beginn eines Chats anhängen. Der Assistent bestätigt und arbeitet ab dann nach den Regeln.

## Beide Sprachen synchron halten

Jede Änderung muss in beiden Sprachen vorhanden sein. Das ist dreifach abgesichert:

1. **Regel für Claude:** Der Skill selbst und `CLAUDE.md` verlangen, dass jede Änderung gleichzeitig in `de/` und `en/` erfolgt.
2. **Automatische Übersetzung:** Ändert ein Pull Request nur eine Sprache, übersetzt Claude die Änderung über die GitHub-Action `Sync languages and build` in die andere Sprache und committet sie in den Pull Request. Dafür braucht es das Repository-Secret `ANTHROPIC_API_KEY` (Settings → Secrets and variables → Actions). Je nach Einrichtung muss zusätzlich die Claude-GitHub-App für das Repository installiert sein.
3. **Automatische Prüfung:** Dieselbe Action baut die zusammengeführten `.md`-Dateien und die `.skill`-Pakete neu und schlägt fehl, wenn die Sprachen nicht übereinstimmen oder erzeugte Dateien veraltet sind. Ohne API-Schlüssel wird eine einseitige Änderung nicht übersetzt; die Prüfung schlägt dann mit einer klaren Meldung fehl.

## Änderungen vornehmen

```bash
git switch -c docs/meine-aenderung      # nie auf main arbeiten
# de/senior-web-expert/... UND en/senior-web-expert/... bearbeiten
python3 scripts/build.py                 # erzeugte Dateien neu bauen
python3 scripts/build.py --check-sync origin/main
git commit -am "docs: describe the change"
git push -u origin docs/meine-aenderung  # danach Pull Request öffnen
```

Version, Datum und Änderungsprotokoll am Ende beider `SKILL.md` anpassen. Erzeugte Dateien (`senior-web-expert-*.md`, `dist/`) werden nie von Hand bearbeitet.

## Empfohlene Repository-Einstellungen

- `main` schützen (Settings → Branches): Pull Request und die Prüfung `sync-and-build` vor dem Mergen verlangen.
- GitHub Actions Commits erlauben: Settings → Actions → General → Workflow permissions → „Read and write permissions“.

## Quellen

Die Datei `references/unslop.md` ist angepasst nach **[unslop](https://github.com/heydamir/unslop)** von Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), lizenziert unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de). Sie wurde gekürzt, neu formuliert, in diesen Skill eingearbeitet und ins Deutsche übersetzt; das Story-Video-Werkzeug, die Bildreferenzen, der Effekt-Code und die vollständigen Anleitungen für Rechts-nach-links-Schriften und CJK wurden weggelassen. Für einen vollständigen Redesign-Durchlauf kann der originale unslop-Skill zusätzlich installiert werden.

## Skill testen

`references/testfaelle.md` enthält 12 typische Aufgaben mit dem erwarteten Verhalten. Nach grösseren Änderungen einige davon in einem neuen Chat ausprobieren.
