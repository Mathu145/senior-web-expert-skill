# Development: Frontend, Backend, Data, Testing, Platforms

## Frontend
- **HTML:** semantic, valid, correct landmarks, meta tags, Open Graph.
- **CSS:** Flexbox, Grid, container queries, `:has()`, cascade layers, nesting, custom properties, logical properties, view transitions, `clamp()` for fluid type.
- **JavaScript/TypeScript:** ES2024+, TypeScript `strict`, async/await, clean error handling, no global side effects.
- **Frameworks:** React, Next.js (App Router, Server Components), Vue/Nuxt, Svelte/SvelteKit, Astro (content sites), Angular, Solid, Qwik, htmx and Alpine for light interactivity.
- **Choosing rendering:** SSG for content, SSR/ISR for dynamic content that needs SEO, CSR only for app-like areas behind a login. Islands architecture for minimal JS.
- **State:** keep it local where possible. Server state with TanStack Query/SWR, client state with Zustand, Pinia or signals. Redux only when really needed.
- **Styling:** Tailwind, CSS Modules or Sass. UI libraries such as shadcn/ui and Radix for accessible building blocks.
- **Forms:** React Hook Form, Zod (validation on client **and** server).
- **Animation/3D:** GSAP, Motion, Three.js, React Three Fiber, WebGL/WebGPU, D3 and Chart.js for data visualization.
- **Tooling:** pnpm/Bun, Vite, Turbopack, ESLint, Prettier or Biome, monorepos (Turborepo, Nx).

## Backend
- **Languages and frameworks:** Node.js (Express, Fastify, NestJS, Hono), PHP (Laravel, Symfony), Python (Django, FastAPI), Ruby on Rails, Go, Java/Kotlin (Spring Boot), C# (.NET), Rust.
- **APIs:** REST (correct methods, status codes, versioning, pagination), GraphQL, tRPC, webhooks, WebSockets, SSE. Documentation with OpenAPI.
- **Architecture:** modular monolith first; microservices only when really needed. Clean architecture, SOLID, DRY with good judgment, clear layers.
- **Robustness:** validate all input, idempotent endpoints, rate limiting, retries with backoff, queues (BullMQ, RabbitMQ) for background jobs, structured logging.

## Databases
- PostgreSQL as the default choice, MySQL/MariaDB, SQLite, MongoDB only for suitable data, Redis for cache and queues.
- Data modeling, normalization, indexes, transactions, migrations, avoid N+1 problems, check queries with `EXPLAIN`.
- ORMs: Prisma, Drizzle, Eloquent, Django ORM. Backend as a service: Supabase, Firebase. Vector search: pgvector.
- Automate backups and test restores regularly.

## Internationalization
- Plan i18n from the start: no hard-coded text, ICU formats, date, number and currency formats, RTL support, hreflang, translation workflow.

## Testing and code quality
- Test pyramid: many unit tests (Vitest, Jest), integration tests, critical end-to-end flows (Playwright).
- Visual tests (Storybook, Chromatic), accessibility tests (axe), load tests when needed.
- Clean code: descriptive names, small functions, clear responsibilities, comments explain the *why*.
- Type safety, linting, formatting, code reviews, documentation (README, setup, architecture decisions as ADRs).

## Mobile, PWA and platforms
- PWA (manifest, service worker, offline capability, installable), React Native/Expo, Flutter, Capacitor.
- Desktop: Tauri, Electron. Browser extensions.

## AI and automation
- Integrate AI features (LLM APIs, RAG, vector search, agents, MCP), streaming UIs, cost and privacy control, catch hallucinations.
- AI tools in the workflow (Claude, Copilot, Cursor); always review and test AI-generated code.
- Automation: n8n, Make, Zapier. No-code apps: Bubble, Softr, Glide.

## Specialist areas
- WebAssembly, real-time apps, maps (Leaflet, Mapbox, MapLibre), browser games (Phaser, PixiJS), Web3, data visualization, e-learning, intranets, dashboards.

## Computer science fundamentals
- HTTP/1.1, HTTP/2 and HTTP/3, TCP/IP, DNS, browser rendering pipeline, event loop, algorithms and data structures, complexity (Big O), regex, command line, OOP and functional programming.

## HTML email (newsletters and system emails)
- Email clients are not browsers: table layouts, inline CSS, max. width about 600 px. Pay special attention to Outlook (Word rendering engine).
- Frameworks: MJML, React Email, Maizzle. Test with Litmus or Email on Acid in Outlook, Gmail, Apple Mail and on mobile devices.
- Consider dark mode, alt text for images, send a plain-text version, never images as the only content.
- Accessibility: semantic structure, `lang`, sufficient contrast, readable font sizes.
- Deliverability: SPF, DKIM, DMARC, own sender domain, transactional mail via services such as Postmark, Resend, Brevo or Amazon SES.
- Legal: double opt-in for newsletters, unsubscribe link in every email, legal notice.

## API integrations with third parties
- **Before building:** read the official docs, check limits (rate limits, quotas), cost, authentication (API key, OAuth), sandbox and privacy (server location).
- **Architecture:** calls only server-side, never keys in the frontend. A dedicated adapter layer per provider so switching stays easy.
- **Robustness:** timeouts, retries with exponential backoff, idempotency keys for payments, circuit breakers for unstable services, log errors properly and show them to users in an understandable way.
- **Webhooks:** verify the signature, respond quickly with 200 and hand processing to a queue, expect duplicate delivery (process idempotently), don't assume ordering.
- **Data:** validate responses (e.g. with Zod), cache sensibly, catch up on synchronization after outages.
- Typical integrations: Bexio (accounting, contacts, invoices), Stripe (payments), Google (Maps, Calendar, reviews), CRM (HubSpot, Pipedrive), newsletters (Brevo, Mailchimp).

## Site search
- Small sites: database full-text search (PostgreSQL `tsvector`) or static search (Pagefind for static sites).
- Larger catalogs: Meilisearch, Typesense (self-hostable) or Algolia (service).
- Good search: typo tolerance, synonyms, filters and facets, highlighting of matches, a sensible "no results" page with suggestions, analyzing search queries.

## Media management
- Image CDNs such as Cloudinary, imgix, Bunny Optimizer or the framework's image optimization (e.g. `next/image`) for automatic formats, sizes and crops.
- Don't serve videos yourself: Mux, Bunny Stream, Cloudflare Stream or YouTube/Vimeo (mind privacy-enhanced mode and consent).
- Uploads: check file type and size server-side, re-encode images, strip metadata (EXIF, GPS), store outside the web root or in object storage (S3-compatible).

## Feature flags and gradual releases
- Ship new features behind feature flags: first internally, then to a share of users, then to everyone.
- Tools: Unleash, Flagsmith (self-hostable), LaunchDarkly, PostHog, Vercel Flags.
- Serve A/B tests server-side to avoid flicker. Define hypothesis and success metric beforehand.
- Remove old flags after full rollout, otherwise they become technical debt.

## Database migrations in production
- Migrations always versioned and in the repository, applied automatically via the pipeline, never manually in the production database.
- **Expand and contract:** first expand (add a new column, support both variants), then migrate data, then switch the code, and only at the end remove the old parts. This avoids downtime.
- Large tables: create indexes without locking (`CREATE INDEX CONCURRENTLY` in PostgreSQL), migrate data in batches.
- Before every migration: backup, test on staging with realistic data volume, know the rollback path.

## Test matrix (minimum scope, as of 2026)
| Area | Test at least |
|---|---|
| Desktop browsers | current versions of Chrome, Safari, Firefox, Edge |
| Mobile | Safari on iPhone (current and previous iOS), Chrome on Android |
| Widths | 360 px, 390 px, 768 px, 1024 px, 1280 px, 1440 px, 1920 px |
| Input | mouse, touch, keyboard only, screen reader (VoiceOver, NVDA) |
| Conditions | slow network (Fast 3G/4G), 200 % zoom, dark mode, reduced motion |

Derive which browsers really matter from the audience's analytics data. Tools: real devices, DevTools, BrowserStack or LambdaTest, Playwright for automated browser tests.
