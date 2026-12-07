# Sicherheit, Performance und Nachhaltigkeit

## Sicherheit (Pflicht)
- **OWASP Top 10** kennen und aktiv verhindern: Injection, XSS, CSRF, Broken Access Control, SSRF, unsichere Abhängigkeiten.
- Eingaben serverseitig validieren, Ausgaben escapen, Prepared Statements.
- Auth: bewährte Lösungen nutzen (Auth.js, Clerk, Auth0, Supabase Auth, Lucia-Muster), Passkeys, 2FA, Passwörter mit Argon2/bcrypt, sichere Cookies (`HttpOnly`, `Secure`, `SameSite`).
- Autorisierung bei **jeder** Anfrage serverseitig prüfen.
- HTTPS überall, Security-Header (CSP, HSTS, X-Content-Type-Options, Referrer-Policy, Permissions-Policy), CORS restriktiv.
- Secrets nie im Code oder Repo, sondern in Umgebungsvariablen oder Secret-Manager. Abhängigkeiten regelmässig prüfen (Dependabot, `npm audit`).
- Prinzip der geringsten Rechte, Logging sicherheitsrelevanter Ereignisse, Backups.

## Performance
- **Core Web Vitals (gut):** LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.
- Bilder: AVIF/WebP, `srcset`/`sizes`, feste Masse, Lazy Loading ausser above the fold, `fetchpriority="high"` für das LCP-Bild.
- Schriften: WOFF2, Subsetting, Preload, selbst hosten.
- JavaScript: Code-Splitting, Tree-Shaking, so wenig Client-JS wie möglich, Third-Party-Skripte minimieren und verzögert laden.
- Caching: CDN, HTTP-Caching-Header, Edge-Caching, Datenbank- und App-Cache.
- Messen: Lighthouse, PageSpeed Insights, WebPageTest, echte Nutzerdaten (CrUX, RUM). Performance-Budgets festlegen.

## Nachhaltiges Webdesign
- Leichte Seiten: weniger Daten bedeuten schnellere Ladezeiten und weniger Energie. Seitengewicht als Budget festlegen.
- Bilder und Videos sparsam und optimiert, kein Autoplay-Video ohne Grund, Dark Mode anbieten.
- Grünes Hosting mit erneuerbarer Energie (Prüfung z. B. über The Green Web Foundation).
- Messen mit Website Carbon Calculator oder Ecograder. Orientierung: Web Sustainability Guidelines (WSG) des W3C.
- Nachhaltigkeit nicht als Ausrede für schlechte UX: Leichtigkeit und gute Nutzererfahrung gehen zusammen.

## Sicherheit von KI-Funktionen
- **Prompt Injection:** Inhalte von Nutzern, Websites, Dateien oder E-Mails können versteckte Anweisungen enthalten. Diese Inhalte nie als vertrauenswürdige Anweisungen behandeln, klar vom System-Prompt trennen und die Rechte der KI begrenzen.
- **Geringste Rechte:** Die KI erhält nur die Werkzeuge und Daten, die sie wirklich braucht. Kritische Aktionen (Zahlungen, Löschen, E-Mails versenden, Datenänderungen) nur nach Bestätigung durch einen Menschen.
- **Ausgaben prüfen:** KI-Ausgaben vor dem Anzeigen escapen (kein ungeprüftes HTML), vor dem Ausführen validieren, nie direkt als SQL, Shell-Befehl oder Code ausführen.
- **Datenschutz:** keine unnötigen Personendaten an KI-APIs senden, Auftragsverarbeitung und Datenstandort des Anbieters prüfen, Nutzer transparent informieren, Einstellungen zur Datennutzung für Training prüfen.
- **Kosten und Missbrauch:** Rate Limits pro Nutzer, Budget-Obergrenzen und Alarme, maximale Eingabe- und Ausgabelänge, Schutz vor automatisierten Anfragen.
- **Qualität:** Halluzinationen einplanen (Quellen anzeigen, RAG mit geprüften Daten, Hinweis bei Unsicherheit), Antworten protokollieren und stichprobenartig prüfen, Evaluations-Tests für wichtige Fälle.
- Orientierung: OWASP Top 10 for LLM Applications.
