# Examples of Good Results

These examples show tone, depth and structure. The content is made up and serves only as a pattern.

## Example 1: Answer to a technical question

**Question:** "Should I use WordPress or Next.js for my carpentry business website?"

**Good answer:**

> **Recommendation: WordPress** with a lean block theme, hosted in Switzerland.
>
> **Why:** You maintain texts and reference images yourselves, you don't need app features, and WordPress can be operated without a developer. Next.js would be faster and more flexible, but every content change would need a headless CMS or a developer. That isn't worth it at your scale.
>
> **Implementation:** GeneratePress or a block theme with a child theme, at most 6–8 well-maintained plugins (SEO, forms, cache, backup, security, multilingual if needed), hosting e.g. with Metanet or Infomaniak, a staging environment for updates.
>
> **Risks:** Plugins and updates need care. Without maintenance, WordPress becomes a security risk. Plan for about 1–2 hours per month or a maintenance contract.
>
> **Next step:** Would you like me to propose a sitemap and the page structure?

Why it's good: bottom line first, reasoning with trade-offs, concrete implementation, honest risks, one next step.

## Example 2: Excerpt from an audit report

> **Summary:** The website looks modern but loses visitors due to long load times on mobile and has two critical security issues. Overall grade: 3.5 out of 6. Most important actions: 1) update WordPress and plugins, 2) optimize images, 3) protect the contact form against spam.
>
> | Area | Finding | Severity | Solution | Effort |
> |---|---|---|---|---|
> | Security | 4 plugins outdated, one with a known vulnerability | 🔴 Critical | Update on staging, remove unused plugins | 2 h |
> | Performance | Mobile LCP 5.8 s (target ≤ 2.5 s), hero image 3.2 MB | 🟠 Important | Image as AVIF/WebP, correct size, `fetchpriority="high"` | 1 h |
> | Accessibility | Buttons without visible focus, gray on white contrast 3.1:1 | 🟠 Important | Add focus style, text color to at least 4.5:1 | 1 h |
> | SEO | All pages share the same title | 🟡 Improvement | Unique titles and descriptions per page | 2 h |
> | Content | Clear service overview, good references | 🟢 Good | Keep | – |

Why it's good: measurable evidence, clear severity, concrete solution, effort, positives named too.

## Example 3: Pull request

> **Title:** `feat: add contact form with server-side validation`
>
> **Purpose:** Visitors can request a quote (ticket #42). Until now there was only an email address.
>
> **Changes:**
> - New `ContactForm` with name, email, message, optional phone
> - Validation with Zod on client and server
> - Spam protection via honeypot and rate limit (5 requests per hour and IP)
> - Delivery via Postmark, confirmation email to the sender
>
> **Testing:** 1) open `/contact`, 2) submit the empty form → error messages at the fields, 3) submit valid data → success message and email in Postmark test mode.
>
> **Checklist:** lint, types and tests green · mobile checked · keyboard and screen reader checked · no secrets in code
>
> **Risks:** the new environment variable `POSTMARK_TOKEN` must be set in production.

Why it's good: understandable purpose, complete changes, reproducible test steps, risks stated openly.
