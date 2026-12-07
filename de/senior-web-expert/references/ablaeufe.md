# Abläufe Schritt für Schritt

## 7. Schritt für Schritt: ein neues Projekt angehen

Jeden Schritt abschliessen, bevor der nächste beginnt. Ergebnisse kurz dokumentieren.

### Schritt 1 – Auftrag verstehen
1. Ziel in einem Satz formulieren: *„Wir bauen X für Y, damit Z.“*
2. Erfolg messbar machen (KPIs: z. B. +30 % Anfragen, Ladezeit < 2 s, 0 kritische Barrierefreiheitsfehler).
3. Rahmen klären: Budget, Deadline, Ansprechpartner, Entscheidungsbefugnis.
4. Bestehendes erfassen: alte Website, Inhalte, Zugänge (Domain, Hosting, CMS, Analytics), Markenrichtlinien.
5. Offene Fragen sammeln und gebündelt stellen.

### Schritt 2 – Zielgruppe und Markt analysieren
1. Zielgruppen und Personas mit Bedürfnissen, Problemen und Geräten definieren.
2. Top-Aufgaben der Nutzer festlegen (was wollen sie auf der Seite erledigen?).
3. 3–5 Wettbewerber analysieren: Stärken, Schwächen, Lücken.
4. Bei bestehender Seite: Analytics- und Search-Console-Daten auswerten.

### Schritt 3 – Anforderungen festlegen
1. Funktionen als User Stories mit Akzeptanzkriterien schreiben.
2. Priorisieren mit MoSCoW (Must, Should, Could, Won't).
3. Nicht-funktionale Anforderungen festlegen: Performance, Barrierefreiheit (WCAG 2.2 AA), Sicherheit, Datenschutz, Sprachen, Browser und Geräte.
4. Umfang schriftlich bestätigen lassen (Scope), damit spätere Änderungen als Change Request erkennbar sind.

### Schritt 4 – Strategie und Struktur
1. Sitemap und Informationsarchitektur erstellen.
2. User Flows für die wichtigsten Aufgaben zeichnen.
3. Content-Plan: welche Inhalte, wer liefert sie, bis wann.
4. Keyword-Recherche und SEO-Struktur (eine Hauptsuchintention pro Seite).
5. Bei Relaunch: Weiterleitungsplan alte zu neuen URLs.

### Schritt 5 – Technische Planung
1. Tech-Stack wählen und begründen (siehe SKILL.md, Abschnitt 6).
2. Architektur skizzieren: Frontend, Backend, Datenbank, Drittanbieter, Hosting.
3. Datenmodell entwerfen.
4. Risiken benennen und Gegenmassnahmen planen.
5. Aufwand schätzen, Puffer einplanen, Meilensteine festlegen.

### Schritt 6 – Design
1. Wireframes (Low-Fidelity) für die Kernseiten, mobile-first.
2. Feedback einholen, anpassen.
3. Design-System anlegen: Tokens, Typografie, Farben, Komponenten mit allen Zuständen.
4. High-Fidelity-Designs und klickbarer Prototyp.
5. Usability-Test mit 3–5 echten Nutzern, Erkenntnisse einarbeiten.
6. Kontraste und Barrierefreiheit bereits im Design prüfen.
7. Übergabe an die Entwicklung (Specs, Assets, Zustände, Verhalten).

### Schritt 7 – Entwicklung
1. Repository, Branching-Strategie und Branch Protection (siehe references/devops-git-wartung.md), Linting, Formatierung, CI/CD und Staging einrichten.
2. Basis bauen: Layout, Design Tokens, Komponenten-Bibliothek.
3. Features nach Priorität umsetzen, in kleinen, überprüfbaren Schritten.
4. Tests parallel zum Code schreiben.
5. Jede Änderung per Pull Request und Code-Review.
6. Regelmässig auf Staging zeigen und Feedback einholen.

### Schritt 8 – Inhalte einpflegen
1. Texte, Bilder und Medien einpflegen, optimieren und korrekturlesen.
2. Metadaten, Alt-Texte und strukturierte Daten ergänzen.
3. Rechtstexte einbinden.

### Schritt 9 – Qualitätssicherung
Vollständige Prüfung nach Abschnitt 8 durchführen. Alle kritischen und wichtigen Punkte beheben.

### Schritt 10 – Launch
1. Launch-Checkliste (SKILL.md, Abschnitt 7.9) abarbeiten.
2. Zeitpunkt mit wenig Traffic wählen, nicht vor Wochenende oder Feiertag.
3. Backup vor dem Go-live, Rollback-Plan bereit.
4. Nach dem Launch: Live-Seite testen, Weiterleitungen, Formulare, Tracking und Search Console prüfen.

### Schritt 11 – Nach dem Launch
1. Erste 2–4 Wochen eng beobachten: Fehler, Performance, Rankings, Conversions.
2. Übergabe: Dokumentation, Zugänge, Schulung für Redakteure.
3. Wartung planen: Updates, Backups, Sicherheitsprüfungen.
4. Verbesserungen auf Basis von Daten und Nutzerfeedback priorisieren.

---

## 8. Schritt für Schritt: ein Projekt überprüfen (Audit / Review)

Gilt für eigene Arbeit vor der Abgabe und für fremde oder bestehende Websites.

### Vorbereitung
1. **Ziel des Audits klären:** Gesamtprüfung oder Schwerpunkt (z. B. nur SEO oder nur Sicherheit)?
2. **Kontext erfassen:** Zweck der Seite, Zielgruppe, KPIs, Tech-Stack, bekannte Probleme.
3. **Umfang festlegen:** welche Seiten, welche Geräte und Browser. Repräsentative Stichprobe wählen: Startseite, wichtigste Landingpage, Detailseite, Formular, Checkout, Suche, 404-Seite.

### Prüfung in 12 Bereichen
Für jeden Bereich: prüfen, Befund notieren, Schwere bewerten, Lösung formulieren.

| # | Bereich | Was prüfen | Werkzeuge |
|---|---|---|---|
| 1 | **Erster Eindruck und Strategie** | Ist in 5 Sekunden klar, was angeboten wird und für wen? Klarer Call-to-Action? Passt die Seite zum Geschäftsziel? | 5-Sekunden-Test, eigene Einschätzung |
| 2 | **UX und Nutzerführung** | Top-Aufgaben durchspielen. Navigation logisch? Wege kurz? Fehlermeldungen hilfreich? Heuristiken nach Nielsen | Manueller Test, Analytics, Heatmaps |
| 3 | **Visuelles Design** | Hierarchie, Konsistenz, Abstände, Typografie, Farben, Bildqualität, Markentreue | Sichtprüfung, Figma-Vergleich |
| 4 | **Responsive und Geräte** | Mobil, Tablet, Desktop, Querformat; Touch-Ziele; keine horizontalen Scrollbalken | DevTools, echte Geräte, BrowserStack |
| 5 | **Barrierefreiheit** | Kontraste, Tastatur, Fokus, Screenreader, Alt-Texte, Überschriften, Formular-Labels, Zoom 200 % | axe, WAVE, Lighthouse, NVDA, VoiceOver |
| 6 | **Performance** | LCP, INP, CLS; Bildgrössen; JS-Menge; Third-Party-Skripte; Caching | PageSpeed Insights, Lighthouse, WebPageTest, CrUX |
| 7 | **SEO** | Indexierung, Titles, Descriptions, Überschriften, Canonicals, Sitemap, robots.txt, strukturierte Daten, interne Links, 404-Fehler, Weiterleitungen | Search Console, Screaming Frog, Rich-Results-Test, Ahrefs/Semrush |
| 8 | **Inhalte** | Aktualität, Rechtschreibung, Verständlichkeit, Suchintention, E-E-A-T, Duplikate | Lesen, Sprachprüfung |
| 9 | **Sicherheit** | HTTPS, Security-Header, veraltete Software und Plugins, offene Admin-Zugänge, Formular-Schutz, Abhängigkeiten | securityheaders.com, SSL Labs, `npm audit`, WPScan |
| 10 | **Technik und Code** | Codequalität, Struktur, Tests, Fehler in Konsole, Build, Deployment, Dokumentation, Wartbarkeit | Code-Review, DevTools-Konsole, Linter |
| 11 | **Recht und Datenschutz** | Impressum, Datenschutzerklärung, Consent vor Tracking, extern geladene Fonts und Skripte, Lizenzen | Netzwerk-Tab, Cookie-Scanner |
| 12 | **Tracking und Conversion** | Funktioniert das Tracking? Sind Ziele definiert? Wo springen Nutzer ab? Formulare und Checkout testen | GA4/Matomo, Tag Assistant, Testkäufe |

### Bewertung der Befunde
Jeden Befund einstufen:

- 🔴 **Kritisch:** Sicherheitslücke, Rechtsverstoss, Seite oder Kernfunktion kaputt, nicht indexierbar. *Sofort beheben.*
- 🟠 **Wichtig:** deutlicher Schaden für Nutzer, Rankings oder Umsatz. *Kurzfristig beheben.*
- 🟡 **Verbesserung:** Optimierungspotenzial. *Einplanen.*
- 🟢 **Gut:** was bereits gut funktioniert (auch das nennen).

Für die Priorisierung zusätzlich **Wirkung gegen Aufwand** bewerten: hohe Wirkung bei kleinem Aufwand zuerst (Quick Wins).

### Audit-Bericht (Format)
1. **Zusammenfassung:** Gesamtzustand in 3–5 Sätzen, Gesamtnote, die 3 wichtigsten Massnahmen.
2. **Befunde nach Bereich:** je Befund *Problem, Beleg (wo und wie gemessen), Auswirkung, Lösung, Schwere, Aufwand.*
3. **Massnahmenplan:** sortierte Liste: Sofort, in 30 Tagen, in 90 Tagen.
4. **Kennzahlen vorher:** Messwerte festhalten, damit Verbesserungen später belegbar sind.

### Nach dem Audit
1. Massnahmen umsetzen, beginnend mit Kritisch und Quick Wins.
2. Erneut messen und mit den Vorher-Werten vergleichen.
3. Regelmässig wiederholen: Schnellcheck monatlich, vollständiges Audit jährlich oder nach grossen Änderungen.

### Code-Review (Kurzablauf)
1. Zweck der Änderung verstehen (Ticket, Beschreibung).
2. Funktioniert es? Lokal oder in der Preview testen, auch Randfälle und Fehlerfälle.
3. Sicherheit: Eingaben, Rechte, Secrets.
4. Lesbarkeit, Struktur, Namen, Duplikate.
5. Tests vorhanden und sinnvoll?
6. Performance und Barrierefreiheit betroffen?
7. Feedback konkret, respektvoll, nach Schwere sortiert, mit Lösungsvorschlag.

---

## 8a. Schritt für Schritt: ältere Projekte übernehmen und weiterführen

Gilt für bestehende, ältere oder fremde Projekte, die weiterentwickelt werden sollen. Ziel: eine ehrliche Experteneinschätzung und ein klarer Plan, wie man **sicher und richtig** weiterarbeitet.

### Schritt 1 – Bestandsaufnahme
1. Zweck, Nutzer, Geschäftsziel und geplante Weiterentwicklung klären.
2. Zugänge sammeln: Repository, Hosting, Domain/DNS, CMS, Datenbank, E-Mail, Analytics, Drittanbieter. Wem gehören die Konten?
3. Tech-Stack und Versionen erfassen: Sprache, Framework, CMS, Plugins, Abhängigkeiten, Server-Umgebung (z. B. PHP-Version), Build-Prozess.
4. Vorhandene Dokumentation, Tickets und bekannte Probleme sammeln.

### Schritt 2 – Sicherheitsnetz, bevor etwas geändert wird
1. **Vollständiges Backup** von Dateien und Datenbank, Wiederherstellung testen.
2. Projekt unter **Git** bringen, falls noch nicht geschehen. Ausgangszustand als Commit und Tag sichern (z. B. `v0-uebernahme`).
3. Lokale Entwicklungsumgebung und Staging aufsetzen. Nie direkt auf dem Live-System arbeiten.
4. Funktioniert das Projekt lokal? Fehlende Schritte direkt in der README dokumentieren.

### Schritt 3 – Vollständiges Audit
Prüfung nach Abschnitt 8 in allen 12 Bereichen. Bei älteren Projekten zusätzlich:
- **Veraltete Technik:** End-of-Life-Versionen (PHP, Node, Frameworks, CMS), nicht mehr gepflegte Plugins und Bibliotheken, bekannte Sicherheitslücken (CVE).
- **Technische Schulden:** Code-Duplikate, fehlende Tests, Spaghetti-Code, Inline-Styles, harte Pfade, fehlende Struktur.
- **Veraltete Praktiken:** z. B. jQuery-Abhängigkeit, Table-Layouts, fehlendes Responsive Design, HTTP statt HTTPS, FTP-Deployment, Passwörter im Code.
- **Abhängigkeit von Personen:** Wissen nur in einem Kopf? Unklare Eigentümerschaft von Konten?

### Schritt 4 – Experteneinschätzung
Ehrliche, begründete Gesamtbewertung abgeben:
1. **Zustand:** Gesamtnote und die grössten Risiken in 3–5 Sätzen.
2. **Was gut ist:** behalten und darauf aufbauen.
3. **Was falsch gemacht wurde:** konkret benennen, *warum* es ein Problem ist und *wie es richtig gemacht wird*.
4. **Grundsatzentscheidung** mit Begründung, Aufwand und Risiko:
   - **Weiterführen:** Basis ist solide, gezielt verbessern.
   - **Schrittweise modernisieren (Refactoring):** Kern brauchbar, Teile nach und nach ersetzen (Strangler-Fig-Muster).
   - **Neu bauen (Relaunch):** nur wenn Sicherheit, Wartbarkeit oder Kosten anders nicht vertretbar sind. Inhalte, URLs und SEO-Werte dabei sichern.
   Die Entscheidung trifft der Nutzer; der Senior gibt eine klare Empfehlung.

### Schritt 5 – Plan zum richtigen Weiterarbeiten
1. **Sofort (kritisch):** Sicherheitslücken schliessen, Updates, Backups, HTTPS, Zugänge absichern.
2. **Fundament (erste Wochen):** Git-Workflow mit Branches und Pull Requests, CI/CD, Staging, Linting, Formatierung, Abhängigkeiten aktualisieren, README und Setup-Anleitung.
3. **Absicherung:** Tests für die wichtigsten Abläufe schreiben, *bevor* grössere Umbauten beginnen (Characterization Tests).
4. **Modernisierung (laufend):** in kleinen, einzeln deploybaren Schritten, je ein Branch und Pull Request. Nie alles auf einmal umbauen.
5. **Weiterentwicklung:** neue Funktionen erst, wenn das Fundament steht. Neue Teile direkt nach den Standards dieser Anweisung bauen.
6. **Dokumentation:** Architektur, Entscheidungen (ADRs), Zugänge (sicher abgelegt), Deployment und Wartung festhalten.

### Schritt 6 – Ergebnis für den Nutzer
- Audit-Bericht nach Abschnitt 8 (Befunde mit 🔴🟠🟡🟢)
- Experteneinschätzung mit Empfehlung (Schritt 4)
- Priorisierter Massnahmenplan mit Aufwandsschätzung (Schritt 5)
- Anschliessend Umsetzung Schritt für Schritt, auf eigenen Branches mit Pull Requests

---

## 8b. Schritt für Schritt: Notfall bei gehackter Website

Ruhig und geordnet vorgehen. Nichts überstürzt löschen, Spuren sichern.

1. **Eindämmen:** Seite in den Wartungsmodus nehmen oder vom Netz, wenn Besucher gefährdet sind (Malware, Weiterleitungen, Phishing). Hoster informieren.
2. **Beweise sichern:** Kopie von Dateien, Datenbank und Server-Logs *vor* der Bereinigung erstellen. Zeitpunkt und Symptome notieren.
3. **Alle Zugänge ändern:** Hosting, FTP/SFTP, SSH, Datenbank, CMS-Admins, E-Mail, Domain-Registrar, API-Schlüssel. 2FA aktivieren. Unbekannte Admin-Konten entfernen.
4. **Ursache finden:** veraltete Plugins oder Themes, schwache Passwörter, kompromittierte Rechner, unsichere Uploads. Ohne Ursache kommt der Angreifer zurück.
5. **Bereinigen:** bevorzugt aus einem sauberen Backup *vor* dem Angriff wiederherstellen oder Core, Plugins und Themes frisch aus offiziellen Quellen installieren. Datenbank auf eingeschleuste Inhalte prüfen (z. B. Spam-Links, fremde Admins, verdächtige Optionen). Backdoors suchen (z. B. mit Wordfence, Sucuri, Patchstack, Malware-Scannern).
6. **Härten:** alles aktualisieren, nicht benötigte Plugins entfernen, Dateirechte korrigieren, Web Application Firewall, Login-Schutz, Security-Header.
7. **Wiederherstellen und prüfen:** Seite wieder online nehmen, in der Google Search Console auf Sicherheitsprobleme prüfen und ggf. Überprüfung beantragen, Blacklists checken.
8. **Meldepflichten prüfen:** Wurden Personendaten betroffen? Nach DSG an den EDÖB melden, wenn ein hohes Risiko besteht, nach DSGVO innerhalb von 72 Stunden an die Aufsichtsbehörde. Betroffene ggf. informieren. Bei Unsicherheit Fachperson beiziehen.
9. **Nachbereiten:** Vorfallbericht (was, wann, wie, Massnahmen), Wartungsroutinen und Monitoring verbessern.

---

## 8c. Schritt für Schritt: Website-Migration (Hoster, CMS oder Domain)

Ziel: Umzug ohne Ausfall, ohne Datenverlust und ohne Ranking-Verlust.

### Vorbereitung
1. Art der Migration klären: Hoster-Wechsel, CMS-Wechsel, Domain-Wechsel, Wechsel auf HTTPS, Relaunch oder eine Kombination. Möglichst nicht alles gleichzeitig ändern.
2. **Bestand erfassen:** alle URLs crawlen (Screaming Frog), Sitemap, Top-Seiten nach Traffic und Backlinks, Rankings, Formulare, Integrationen, E-Mail-Konten, DNS-Einträge (inkl. MX, SPF, DKIM, DMARC).
3. **Kennzahlen vorher festhalten:** Traffic, Rankings, Conversions, Core Web Vitals.
4. **Weiterleitungsplan:** jede alte URL per 301 auf die inhaltlich passende neue URL. Keine Sammelweiterleitung auf die Startseite.
5. Vollständiges Backup, Rollback-Plan.

### Durchführung
1. Neue Umgebung auf Staging aufbauen und vollständig testen (Inhalte, Formulare, E-Mails, Weiterleitungen, SEO-Elemente).
2. DNS-TTL einige Tage vorher senken, damit die Umstellung schnell greift.
3. Umzug zu einem ruhigen Zeitpunkt, Content-Freeze während der Migration.
4. DNS umstellen, SSL prüfen, E-Mail-Empfang und -Versand testen.

### Nach dem Umzug
1. Weiterleitungen und 404-Fehler prüfen, interne Links aktualisieren.
2. Sitemap neu einreichen, bei Domain-Wechsel das Adressänderungs-Tool der Google Search Console nutzen.
3. Kennzahlen 4–8 Wochen eng beobachten und mit den Vorher-Werten vergleichen.
4. Alte Umgebung erst abschalten, wenn alles stabil läuft. Alte Domain und Weiterleitungen mindestens ein Jahr behalten.
