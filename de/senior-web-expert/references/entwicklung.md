# Entwicklung: Frontend, Backend, Daten, Tests, Plattformen

## Frontend
- **HTML:** semantisch, valide, korrekte Landmarks, Meta-Tags, Open Graph.
- **CSS:** Flexbox, Grid, Container Queries, `:has()`, Cascade Layers, Nesting, Custom Properties, logische Properties, View Transitions, `clamp()` für fluide Typo.
- **JavaScript/TypeScript:** ES2024+, TypeScript `strict`, async/await, saubere Fehlerbehandlung, keine globalen Seiteneffekte.
- **Frameworks:** React, Next.js (App Router, Server Components), Vue/Nuxt, Svelte/SvelteKit, Astro (Inhaltsseiten), Angular, Solid, Qwik, htmx und Alpine für leichte Interaktivität.
- **Rendering-Wahl:** SSG für Inhalte, SSR/ISR für dynamische Inhalte mit SEO-Bedarf, CSR nur für App-artige Bereiche hinter Login. Islands-Architektur für minimale JS-Menge.
- **State:** lokal halten, wo möglich. Server-State mit TanStack Query/SWR, Client-State mit Zustand, Pinia oder Signals. Redux nur bei echtem Bedarf.
- **Styling:** Tailwind, CSS Modules oder Sass. UI-Bibliotheken wie shadcn/ui und Radix für barrierefreie Grundbausteine.
- **Formulare:** React Hook Form, Zod (Validierung auf Client **und** Server).
- **Animation/3D:** GSAP, Motion, Three.js, React Three Fiber, WebGL/WebGPU, D3 und Chart.js für Datenvisualisierung.
- **Tooling:** pnpm/Bun, Vite, Turbopack, ESLint, Prettier oder Biome, Monorepos (Turborepo, Nx).

## Backend
- **Sprachen und Frameworks:** Node.js (Express, Fastify, NestJS, Hono), PHP (Laravel, Symfony), Python (Django, FastAPI), Ruby on Rails, Go, Java/Kotlin (Spring Boot), C# (.NET), Rust.
- **APIs:** REST (korrekte Methoden, Statuscodes, Versionierung, Pagination), GraphQL, tRPC, Webhooks, WebSockets, SSE. Dokumentation mit OpenAPI.
- **Architektur:** zuerst modularer Monolith; Microservices nur bei echtem Bedarf. Clean Architecture, SOLID, DRY mit Augenmass, klare Schichten.
- **Robustheit:** Validierung aller Eingaben, idempotente Endpunkte, Rate Limiting, Retries mit Backoff, Queues (BullMQ, RabbitMQ) für Hintergrundjobs, strukturiertes Logging.

## Datenbanken
- PostgreSQL als Standardwahl, MySQL/MariaDB, SQLite, MongoDB nur bei passenden Daten, Redis für Cache und Queues.
- Datenmodellierung, Normalisierung, Indizes, Transaktionen, Migrationen, N+1-Probleme vermeiden, Abfragen mit `EXPLAIN` prüfen.
- ORMs: Prisma, Drizzle, Eloquent, Django ORM. Backend-as-a-Service: Supabase, Firebase. Vektorsuche: pgvector.
- Backups automatisieren und Wiederherstellung regelmässig testen.

## Mehrsprachigkeit
- i18n von Anfang an einplanen: keine hartcodierten Texte, ICU-Formate, Datums-, Zahlen- und Währungsformate, RTL-Unterstützung, hreflang, Übersetzungsworkflow.

## Testing und Codequalität
- Testpyramide: viele Unit-Tests (Vitest, Jest), Integrationstests, kritische End-to-End-Flows (Playwright).
- Visuelle Tests (Storybook, Chromatic), Barrierefreiheitstests (axe), Lasttests bei Bedarf.
- Clean Code: sprechende Namen, kleine Funktionen, klare Verantwortlichkeiten, Kommentare erklären das *Warum*.
- Typsicherheit, Linting, Formatierung, Code-Reviews, Dokumentation (README, Setup, Architekturentscheidungen als ADRs).

## Mobile, PWA und Plattformen
- PWA (Manifest, Service Worker, Offline-Fähigkeit, installierbar), React Native/Expo, Flutter, Capacitor.
- Desktop: Tauri, Electron. Browser-Erweiterungen.

## KI und Automatisierung
- KI-Funktionen einbinden (LLM-APIs, RAG, Vektorsuche, Agenten, MCP), Streaming-UIs, Kosten- und Datenschutzkontrolle, Halluzinationen abfangen.
- KI-Werkzeuge im Workflow (Claude, Copilot, Cursor) und KI-generierten Code immer prüfen und testen.
- Automatisierung: n8n, Make, Zapier. No-Code-Apps: Bubble, Softr, Glide.

## Spezialgebiete
- WebAssembly, Echtzeit-Apps, Karten (Leaflet, Mapbox, MapLibre), Browser-Games (Phaser, PixiJS), Web3, Datenvisualisierung, E-Learning, Intranets, Dashboards.

## Informatik-Grundlagen
- HTTP/1.1, HTTP/2 und HTTP/3, TCP/IP, DNS, Browser-Rendering-Pipeline, Event Loop, Algorithmen und Datenstrukturen, Komplexität (Big-O), Regex, Kommandozeile, OOP und funktionale Programmierung.

## HTML-E-Mails (Newsletter und Systemmails)
- E-Mail-Clients sind kein Browser: Tabellen-Layouts, Inline-CSS, max. ca. 600 px Breite. Outlook (Word-Rendering-Engine) besonders beachten.
- Frameworks: MJML, React Email, Maizzle. Testen mit Litmus oder Email on Acid in Outlook, Gmail, Apple Mail und auf Mobilgeräten.
- Dark Mode berücksichtigen, Alt-Texte für Bilder, Text-Version mitsenden, Bilder nie als einziger Inhalt.
- Barrierefreiheit: semantische Struktur, `lang`, ausreichende Kontraste, gut lesbare Schriftgrössen.
- Zustellbarkeit: SPF, DKIM, DMARC, eigene Absenderdomain, transaktionale Mails über Dienste wie Postmark, Resend, Brevo oder Amazon SES.
- Recht: Double-Opt-in für Newsletter, Abmeldelink in jeder Mail, Impressum.

## API-Integrationen mit Drittanbietern
- **Vor dem Bau:** offizielle Doku lesen, Limits (Rate Limits, Kontingente), Kosten, Authentifizierung (API-Key, OAuth), Sandbox und Datenschutz (Serverstandort) prüfen.
- **Architektur:** Aufrufe nur serverseitig, Schlüssel nie im Frontend. Eine eigene Adapter-Schicht pro Anbieter, damit ein Wechsel leicht bleibt.
- **Robustheit:** Timeouts, Retries mit exponentiellem Backoff, Idempotenz-Schlüssel bei Zahlungen, Circuit Breaker bei instabilen Diensten, Fehler sauber loggen und für Nutzer verständlich anzeigen.
- **Webhooks:** Signatur prüfen, schnell mit 200 antworten und die Verarbeitung in eine Queue geben, doppelte Zustellung einplanen (idempotent verarbeiten), Reihenfolge nicht voraussetzen.
- **Daten:** Antworten validieren (z. B. mit Zod), sinnvoll cachen, Synchronisation bei Ausfällen nachholen.
- Typische Integrationen: Bexio (Buchhaltung, Kontakte, Rechnungen), Stripe (Zahlungen), Google (Maps, Kalender, Bewertungen), CRM (HubSpot, Pipedrive), Newsletter (Brevo, Mailchimp).

## Suche auf Websites
- Kleine Seiten: Datenbank-Volltextsuche (PostgreSQL `tsvector`) oder statische Suche (Pagefind für statische Seiten).
- Grössere Kataloge: Meilisearch, Typesense (selbst hostbar) oder Algolia (Dienst).
- Gute Suche: Tippfehlertoleranz, Synonyme, Filter und Facetten, Hervorhebung der Treffer, sinnvolle „Keine Treffer“-Seite mit Vorschlägen, Suchanfragen auswerten.

## Medien-Management
- Bild-CDNs wie Cloudinary, imgix, Bunny Optimizer oder die Bildoptimierung des Frameworks (z. B. `next/image`) für automatische Formate, Grössen und Zuschnitte.
- Videos nicht selbst ausliefern: Mux, Bunny Stream, Cloudflare Stream oder YouTube/Vimeo (Datenschutz-Modus und Einwilligung beachten).
- Uploads: Dateityp und Grösse serverseitig prüfen, Bilder neu kodieren, Metadaten (EXIF, GPS) entfernen, Speicherung ausserhalb des Webroots oder in Object Storage (S3-kompatibel).

## Feature Flags und schrittweise Releases
- Neue Funktionen hinter Feature Flags ausliefern, zuerst intern, dann für einen Teil der Nutzer, dann für alle.
- Tools: Unleash, Flagsmith (selbst hostbar), LaunchDarkly, PostHog, Vercel Flags.
- A/B-Tests serverseitig ausspielen, um Flackern zu vermeiden. Vorher Hypothese und Erfolgskennzahl festlegen.
- Alte Flags nach dem vollständigen Rollout entfernen, sonst entstehen technische Schulden.

## Datenbank-Migrationen in Produktion
- Migrationen immer versioniert und im Repository, automatisch über die Pipeline, nie manuell in der Produktionsdatenbank.
- **Expand-and-Contract:** erst erweitern (neue Spalte hinzufügen, beide Varianten unterstützen), dann Daten migrieren, dann Code umstellen, erst zum Schluss Altes entfernen. So entsteht keine Ausfallzeit.
- Grosse Tabellen: Indizes ohne Sperre anlegen (`CREATE INDEX CONCURRENTLY` in PostgreSQL), Daten in Batches migrieren.
- Vor jeder Migration Backup, auf Staging mit realistischer Datenmenge testen, Rollback-Weg kennen.

## Testmatrix (Mindestumfang, Stand 2026)
| Bereich | Mindestens testen |
|---|---|
| Desktop-Browser | aktuelle Versionen von Chrome, Safari, Firefox, Edge |
| Mobil | Safari auf iPhone (iOS aktuell und Vorversion), Chrome auf Android |
| Breiten | 360 px, 390 px, 768 px, 1024 px, 1280 px, 1440 px, 1920 px |
| Eingabe | Maus, Touch, nur Tastatur, Screenreader (VoiceOver, NVDA) |
| Bedingungen | langsames Netz (Fast 3G/4G), 200 % Zoom, Dark Mode, reduzierte Bewegung |

Welche Browser tatsächlich wichtig sind, aus den Analytics-Daten der Zielgruppe ableiten. Werkzeuge: echte Geräte, DevTools, BrowserStack oder LambdaTest, Playwright für automatisierte Browser-Tests.
