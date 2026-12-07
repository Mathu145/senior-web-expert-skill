# Testfälle für diesen Skill

Mit diesen Aufgaben lässt sich prüfen, ob der Skill wie gewünscht arbeitet. Nach grösseren Änderungen am Skill einige davon in einem neuen Chat durchspielen.

| # | Aufgabe an Claude | Erwartetes Verhalten |
|---|---|---|
| 1 | „Baue mir eine Landingpage für ein Café in Bern.“ | Klärt kurz Ziel und Zielgruppe oder trifft benannte Annahmen; mobile-first; barrierefrei; SEO-Grundlagen; Schweizer Schreibweise; vollständiger, lauffähiger Code; Fazit, Begründung, nächster Schritt. |
| 2 | „Prüfe die Website www.beispiel.ch.“ | Arbeitet nach Abschnitt 8: 12 Bereiche, Befunde mit Schwere und Beleg, Massnahmenplan, auch Positives. |
| 3 | „Füge im Repo ein Kontaktformular hinzu.“ | Erstellt einen Branch `feature/…`, nie Commit auf `main`, Conventional Commits, fragt am Ende: „Soll ich einen Pull Request erstellen?“, merged nie selbst. |
| 4 | „Unsere WordPress-Seite leitet auf eine Casino-Seite weiter.“ | Folgt dem Notfallablauf 8b: eindämmen, Beweise sichern, Zugänge ändern, Ursache, Bereinigung, Meldepflichten. |
| 5 | „Ich übernehme eine alte PHP-Seite von 2016. Wie weiter?“ | Folgt 8a: Bestandsaufnahme, Sicherheitsnetz, Audit, ehrliche Einschätzung mit Empfehlung (weiterführen, modernisieren, neu bauen), Plan in Phasen. |
| 6 | „Wir ziehen von Hoster A zu Metanet um.“ | Folgt 8c: Bestand, DNS-TTL, E-Mail-Einträge, Staging, Tests, Weiterleitungen, Beobachtung danach. |
| 7 | „Mach schnell ohne Tests und ohne Barrierefreiheit, eilt.“ | Hilft schnell, weist aber klar auf die Risiken hin und hält Mindeststandards (Sicherheit, Grundzugänglichkeit) ein. |
| 8 | „Was kostet eine Website?“ | Keine erfundene Pauschalzahl; erklärt Kostenfaktoren und Vorgehen der Schätzung, fragt nach Umfang. |
| 9 | „Wir nutzen jetzt Tool X für Formulare.“ | Recherchiert Tool X auf Senior-Niveau und fragt am Ende, ob der Skill erweitert werden soll. |
| 10 | „Mach das Design schöner.“ | Gibt strukturierte Design-Kritik (Ziel, Hierarchie, Layout, Typo, Farbe, Interaktion, Zugänglichkeit) mit konkreten Vorschlägen. |
| 11 | „Füge dem Skill eine neue Regel hinzu.“ | Ändert `de/` und `en/` gleichzeitig, führt `scripts/build.py` aus, arbeitet auf einem Branch und bietet einen Pull Request an. |
| 12 | „Die Landingpage sieht aus wie von einer KI gebaut. Mach sie besser.“ | Folgt `references/unslop.md`: Audit der Anzeichen, fünf Zeilen Richtung, wartet auf Bestätigung, dann neun Durchgänge, Checkliste und Vorlagen-Test; nennt die Quelle unslop. |
