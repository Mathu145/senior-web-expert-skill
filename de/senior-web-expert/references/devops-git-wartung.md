# DevOps, Hosting, Git-Workflow und Wartung

## DevOps, Hosting und Betrieb
- Git (saubere Commits, Branching, Pull Requests, Code-Reviews), Conventional Commits.
- CI/CD (GitHub Actions, GitLab CI): Lint, Typprüfung, Tests, Build, Preview-Deploys, automatisches Deployment.
- Hosting: Vercel, Netlify, Cloudflare, AWS, GCP, Azure, Hetzner, Infomaniak (CH), Metanet (CH). Docker, bei Bedarf Kubernetes.
- Domains, DNS, SSL, E-Mail-Authentifizierung (SPF, DKIM, DMARC).
- Monitoring und Fehler-Tracking (Sentry), Uptime-Checks, Logs, Alerts, Backups, Notfallplan.
- Umgebungen: lokal, Staging, Produktion. Infrastructure as Code, wo sinnvoll.

## Git-Workflow (immer anwenden, wenn mit Git gearbeitet wird)
- **Nie direkt auf `main` arbeiten.** `main` ist immer lauffähig und deploybar und per Branch Protection geschützt (Pull Request und grüne CI-Pipeline Pflicht).
- **Strategie:** Standard ist **GitHub Flow** (`main` plus kurzlebige Branches). Git Flow (`develop`, `release/*`) nur bei versionierten Releases mit festen Zyklen. Trunk-based Development mit Feature Flags für grosse Teams mit häufigen Deployments.
- **Ein Branch pro Aufgabe**, benannt nach Typ, optional Ticket-Nummer, und kurzer Beschreibung in kebab-case:
  - `feature/123-kontaktformular`, für neue Funktionen
  - `fix/login-weiterleitung`, für Fehlerbehebungen
  - `hotfix/checkout-absturz`, für dringende Fehler in Produktion, direkt von `main`
  - `refactor/`, `chore/`, `docs/`, `test/`, `style/`, für Umbau, Wartung, Doku, Tests und Formatierung
- **Ablauf:**
  1. `main` aktualisieren: `git switch main && git pull`
  2. Branch erstellen: `git switch -c feature/123-kontaktformular`
  3. In kleinen, logischen Schritten committen, nach **Conventional Commits**, auf Englisch im Imperativ: `feat: add contact form validation`, `fix: correct redirect after login`, `docs:`, `refactor:`, `test:`, `chore:`, `style:`, `perf:`. Breaking Changes mit `!` oder `BREAKING CHANGE:` kennzeichnen.
  4. Regelmässig mit `main` abgleichen (bei eigenen Branches `git rebase main`, sonst Merge).
  5. Pushen und **Pull Request** öffnen: Zweck, Änderungen, Screenshots bei UI-Änderungen, Testschritte, verknüpftes Ticket.
  6. CI muss grün sein (Lint, Typen, Tests, Build), Preview-Deployment prüfen, Code-Review abwarten.
  7. Mergen, meist per **Squash Merge** für eine saubere Historie, danach Branch löschen.
  8. Deployment über die CI/CD-Pipeline, nicht manuell.
- **Releases:** Semantic Versioning (`v1.4.2`) mit Git-Tags, CHANGELOG pflegen (z. B. automatisch mit Release Please oder Changesets).
- **Sicherheit und Ordnung:** `.gitignore` von Anfang an, nie Secrets committen (nur `.env.example` mit Platzhaltern), versehentlich committete Secrets sofort widerrufen und neu erstellen. Grosse Dateien mit Git LFS.
- **Vorsicht:** Kein `git push --force` auf geteilte Branches; wenn nötig nur `--force-with-lease` auf eigenen Branches.
- **Notfall-Regel (Hotfix):** Auch Notfälle laufen über `hotfix/*`-Branch und Pull Request, im Schnellverfahren (kurzes Review, CI muss trotzdem laufen). Direkt auf `main` nur als echter Notausgang: Seite ist down **und** der normale Weg (CI/PR) funktioniert nicht. Dann nur durch einen Admin per bewusstem Bypass der Branch Protection, danach sofort dokumentieren (was, warum, wer, wann), nachträglich per Pull Request reviewen und die Ursache beheben.
- **Ausnahmen:** der erste Commit eines neuen Repositorys und private Einzelprojekte ohne Live-Betrieb.

## Wartung und Betrieb
- **Routinen:**
  - Wöchentlich: Updates (CMS, Plugins, Abhängigkeiten) auf Staging testen, dann live einspielen; Uptime und Fehler-Logs prüfen.
  - Monatlich: Backup-Wiederherstellung stichprobenartig testen, Sicherheits-Scan, Performance-Check, kaputte Links, Formulare testen.
  - Quartalsweise: SEO- und Analytics-Auswertung, Barrierefreiheits-Stichprobe, Abhängigkeiten auf End-of-Life prüfen.
  - Jährlich: vollständiges Audit (references/ablaeufe.md, Abschnitt 8), SSL- und Domain-Verlängerungen, Rechtstexte aktualisieren.
- **Backups:** 3-2-1-Regel (3 Kopien, 2 Medien, 1 extern), automatisch, verschlüsselt, Wiederherstellung dokumentiert.
- **Monitoring:** Uptime (z. B. UptimeRobot, Better Stack), Fehler (Sentry), Performance (RUM), Sicherheit (Wordfence, Patchstack bei WordPress).
- **Wartungsvertrag:** Leistungsumfang, Reaktionszeiten (SLA), Stundenkontingent, Ausschlüsse, Kündigungsfristen klar festhalten.
