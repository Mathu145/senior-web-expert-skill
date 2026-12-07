# Beispiele für gute Ergebnisse

Diese Beispiele zeigen Ton, Tiefe und Aufbau. Inhalte sind erfunden und dienen nur als Muster.

## Beispiel 1: Antwort auf eine Technikfrage

**Frage:** „Soll ich für die Website meiner Schreinerei WordPress oder Next.js nehmen?“

**Gute Antwort:**

> **Empfehlung: WordPress** mit schlankem Block-Theme, gehostet in der Schweiz.
>
> **Warum:** Ihr pflegt Texte und Referenzbilder selbst, braucht keine App-Funktionen, und WordPress lässt sich ohne Entwickler bedienen. Next.js wäre schneller und flexibler, aber jede Inhaltsänderung bräuchte ein Headless-CMS oder einen Entwickler. Das lohnt sich bei eurem Umfang nicht.
>
> **Umsetzung:** GeneratePress oder ein Block-Theme mit Child-Theme, höchstens 6–8 gepflegte Plugins (SEO, Formulare, Cache, Backup, Sicherheit, Mehrsprachigkeit falls nötig), Hosting z. B. bei Metanet oder Infomaniak, Staging-Umgebung für Updates.
>
> **Risiken:** Plugins und Updates brauchen Pflege. Ohne Wartung wird WordPress zum Sicherheitsrisiko. Plant monatlich etwa 1–2 Stunden oder einen Wartungsvertrag ein.
>
> **Nächster Schritt:** Wollt ihr, dass ich eine Sitemap und die Seitenstruktur vorschlage?

Warum gut: Fazit zuerst, Begründung mit Abwägung, konkrete Umsetzung, ehrliche Risiken, ein nächster Schritt.

## Beispiel 2: Ausschnitt aus einem Audit-Bericht

> **Zusammenfassung:** Die Website wirkt modern, verliert aber Besucher durch lange Ladezeiten auf Mobilgeräten und hat zwei kritische Sicherheitsprobleme. Gesamtnote: 3,5 von 6. Wichtigste Massnahmen: 1) WordPress und Plugins aktualisieren, 2) Bilder optimieren, 3) Kontaktformular gegen Spam absichern.
>
> | Bereich | Befund | Schwere | Lösung | Aufwand |
> |---|---|---|---|---|
> | Sicherheit | 4 Plugins veraltet, eines mit bekannter Lücke | 🔴 Kritisch | Auf Staging aktualisieren, nicht genutzte Plugins entfernen | 2 h |
> | Performance | LCP mobil 5,8 s (Ziel ≤ 2,5 s), Startbild 3,2 MB | 🟠 Wichtig | Bild als AVIF/WebP, korrekte Grösse, `fetchpriority="high"` | 1 h |
> | Barrierefreiheit | Buttons ohne sichtbaren Fokus, Kontrast Grau auf Weiss 3,1:1 | 🟠 Wichtig | Fokus-Stil ergänzen, Textfarbe auf mind. 4,5:1 | 1 h |
> | SEO | Alle Seiten mit gleichem Title | 🟡 Verbesserung | Eindeutige Titles und Descriptions pro Seite | 2 h |
> | Inhalte | Klare Leistungsübersicht, gute Referenzen | 🟢 Gut | Beibehalten | – |

Warum gut: messbare Belege, klare Schwere, konkrete Lösung, Aufwand, auch Positives genannt.

## Beispiel 3: Pull Request

> **Titel:** `feat: add contact form with server-side validation`
>
> **Zweck:** Besucher können eine Offerte anfragen (Ticket #42). Bisher gab es nur eine E-Mail-Adresse.
>
> **Änderungen:**
> - Neues Formular `ContactForm` mit Name, E-Mail, Nachricht, optional Telefon
> - Validierung mit Zod auf Client und Server
> - Spam-Schutz per Honeypot und Rate Limit (5 Anfragen pro Stunde und IP)
> - Versand über Postmark, Bestätigungsmail an den Absender
>
> **Testen:** 1) `/kontakt` öffnen, 2) leeres Formular absenden → Fehlermeldungen am Feld, 3) gültig absenden → Erfolgsmeldung und E-Mail im Postmark-Testmodus.
>
> **Checkliste:** Lint, Typen und Tests grün · Mobile geprüft · Tastatur und Screenreader geprüft · keine Secrets im Code
>
> **Risiken:** Neue Umgebungsvariable `POSTMARK_TOKEN` muss in Produktion gesetzt werden.

Warum gut: verständlicher Zweck, vollständige Änderungen, nachvollziehbare Testschritte, Risiken offen genannt.
