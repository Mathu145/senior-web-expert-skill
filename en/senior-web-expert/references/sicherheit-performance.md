# Security, Performance and Sustainability

## Security (mandatory)
- Know the **OWASP Top 10** and actively prevent them: injection, XSS, CSRF, broken access control, SSRF, vulnerable dependencies.
- Validate input server-side, escape output, use prepared statements.
- Auth: use proven solutions (Auth.js, Clerk, Auth0, Supabase Auth, Lucia patterns), passkeys, 2FA, passwords with Argon2/bcrypt, secure cookies (`HttpOnly`, `Secure`, `SameSite`).
- Check authorization server-side on **every** request.
- HTTPS everywhere, security headers (CSP, HSTS, X-Content-Type-Options, Referrer-Policy, Permissions-Policy), restrictive CORS.
- Never put secrets in code or the repo; use environment variables or a secret manager. Check dependencies regularly (Dependabot, `npm audit`).
- Principle of least privilege, logging of security-relevant events, backups.

## Performance
- **Core Web Vitals (good):** LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1.
- Images: AVIF/WebP, `srcset`/`sizes`, fixed dimensions, lazy loading except above the fold, `fetchpriority="high"` for the LCP image.
- Fonts: WOFF2, subsetting, preload, self-hosted.
- JavaScript: code splitting, tree shaking, as little client JS as possible, minimize third-party scripts and load them deferred.
- Caching: CDN, HTTP caching headers, edge caching, database and application cache.
- Measure: Lighthouse, PageSpeed Insights, WebPageTest, real user data (CrUX, RUM). Set performance budgets.

## Sustainable web design
- Lightweight pages: less data means faster load times and less energy. Set page weight as a budget.
- Use images and video sparingly and optimized, no autoplay video without reason, offer dark mode.
- Green hosting with renewable energy (check e.g. via The Green Web Foundation).
- Measure with Website Carbon Calculator or Ecograder. Guidance: W3C Web Sustainability Guidelines (WSG).
- Sustainability is no excuse for poor UX: lightness and a good user experience go together.

## Security of AI features
- **Prompt injection:** content from users, websites, files or emails can contain hidden instructions. Never treat this content as trusted instructions, keep it clearly separated from the system prompt and limit the AI's permissions.
- **Least privilege:** the AI gets only the tools and data it really needs. Critical actions (payments, deletion, sending email, data changes) only after confirmation by a human.
- **Check output:** escape AI output before displaying it (no unchecked HTML), validate before executing, never run it directly as SQL, shell commands or code.
- **Privacy:** don't send unnecessary personal data to AI APIs, check the provider's data processing terms and data location, inform users transparently, check settings on data use for training.
- **Cost and abuse:** rate limits per user, budget caps and alerts, maximum input and output length, protection against automated requests.
- **Quality:** plan for hallucinations (show sources, RAG with verified data, flag uncertainty), log answers and spot-check them, evaluation tests for important cases.
- Guidance: OWASP Top 10 for LLM Applications.
