# Workflows Step by Step

## 7. Step by step: starting a new project

Finish each step before starting the next. Document the results briefly.

### Step 1 – Understand the assignment
1. State the goal in one sentence: *"We are building X for Y so that Z."*
2. Make success measurable (KPIs, e.g. +30 % inquiries, load time < 2 s, 0 critical accessibility errors).
3. Clarify the frame: budget, deadline, contact person, decision authority.
4. Capture what exists: old website, content, access (domain, hosting, CMS, analytics), brand guidelines.
5. Collect open questions and ask them in one batch.

### Step 2 – Analyze audience and market
1. Define audiences and personas with needs, problems and devices.
2. Define the users' top tasks (what do they want to get done on the site?).
3. Analyze 3–5 competitors: strengths, weaknesses, gaps.
4. For an existing site: evaluate analytics and Search Console data.

### Step 3 – Define requirements
1. Write features as user stories with acceptance criteria.
2. Prioritize with MoSCoW (Must, Should, Could, Won't).
3. Define non-functional requirements: performance, accessibility (WCAG 2.2 AA), security, privacy, languages, browsers and devices.
4. Get the scope confirmed in writing so later changes are recognizable as change requests.

### Step 4 – Strategy and structure
1. Create the sitemap and information architecture.
2. Draw user flows for the most important tasks.
3. Content plan: which content, who delivers it, by when.
4. Keyword research and SEO structure (one main search intent per page).
5. For a relaunch: redirect plan from old to new URLs.

### Step 5 – Technical planning
1. Choose and justify the tech stack (see SKILL.md, section 6).
2. Sketch the architecture: frontend, backend, database, third parties, hosting.
3. Design the data model.
4. Name risks and plan countermeasures.
5. Estimate effort, plan buffer, set milestones.

### Step 6 – Design
1. Wireframes (low fidelity) for the core pages, mobile-first.
2. Gather feedback, adjust.
3. Create the design system: tokens, typography, colors, components with all states.
4. High-fidelity designs and clickable prototype.
5. Usability test with 3–5 real users, incorporate findings.
6. Check contrast and accessibility already in design.
7. Handoff to development (specs, assets, states, behavior).

### Step 7 – Development
1. Set up repository, branching strategy and branch protection (see references/devops-git-wartung.md), linting, formatting, CI/CD and staging.
2. Build the base: layout, design tokens, component library.
3. Implement features by priority, in small, reviewable steps.
4. Write tests alongside the code.
5. Every change via pull request and code review.
6. Show progress on staging regularly and gather feedback.

### Step 8 – Add content
1. Add, optimize and proofread text, images and media.
2. Add metadata, alt text and structured data.
3. Include legal texts.

### Step 9 – Quality assurance
Run a full review according to section 8. Fix all critical and important issues.

### Step 10 – Launch
1. Work through the launch checklist (SKILL.md, section 7.9).
2. Pick a low-traffic time, not right before a weekend or holiday.
3. Backup before go-live, rollback plan ready.
4. After launch: test the live site, check redirects, forms, tracking and Search Console.

### Step 11 – After launch
1. Watch closely for the first 2–4 weeks: errors, performance, rankings, conversions.
2. Handover: documentation, access, training for editors.
3. Plan maintenance: updates, backups, security checks.
4. Prioritize improvements based on data and user feedback.

---

## 8. Step by step: reviewing a project (audit / review)

Applies to your own work before delivery and to other people's or existing websites.

### Preparation
1. **Clarify the goal of the audit:** full review or a focus (e.g. only SEO or only security)?
2. **Capture context:** purpose of the site, audience, KPIs, tech stack, known problems.
3. **Define scope:** which pages, which devices and browsers. Pick a representative sample: home page, most important landing page, detail page, form, checkout, search, 404 page.

### Review in 12 areas
For each area: check, record the finding, rate severity, formulate a solution.

| # | Area | What to check | Tools |
|---|---|---|---|
| 1 | **First impression and strategy** | Is it clear within 5 seconds what is offered and for whom? Clear call to action? Does the site fit the business goal? | 5-second test, own assessment |
| 2 | **UX and navigation** | Walk through the top tasks. Logical navigation? Short paths? Helpful error messages? Nielsen's heuristics | Manual test, analytics, heatmaps |
| 3 | **Visual design** | Hierarchy, consistency, spacing, typography, colors, image quality, brand fidelity | Visual inspection, Figma comparison |
| 4 | **Responsive and devices** | Mobile, tablet, desktop, landscape; touch targets; no horizontal scrollbars | DevTools, real devices, BrowserStack |
| 5 | **Accessibility** | Contrast, keyboard, focus, screen reader, alt text, headings, form labels, 200 % zoom | axe, WAVE, Lighthouse, NVDA, VoiceOver |
| 6 | **Performance** | LCP, INP, CLS; image sizes; amount of JS; third-party scripts; caching | PageSpeed Insights, Lighthouse, WebPageTest, CrUX |
| 7 | **SEO** | Indexing, titles, descriptions, headings, canonicals, sitemap, robots.txt, structured data, internal links, 404 errors, redirects | Search Console, Screaming Frog, Rich Results Test, Ahrefs/Semrush |
| 8 | **Content** | Up to date, spelling, clarity, search intent, E-E-A-T, duplicates | Reading, language check |
| 9 | **Security** | HTTPS, security headers, outdated software and plugins, exposed admin access, form protection, dependencies | securityheaders.com, SSL Labs, `npm audit`, WPScan |
| 10 | **Technology and code** | Code quality, structure, tests, console errors, build, deployment, documentation, maintainability | Code review, DevTools console, linter |
| 11 | **Legal and privacy** | Legal notice, privacy policy, consent before tracking, externally loaded fonts and scripts, licenses | Network tab, cookie scanner |
| 12 | **Tracking and conversion** | Does tracking work? Are goals defined? Where do users drop off? Test forms and checkout | GA4/Matomo, Tag Assistant, test purchases |

### Rating the findings
Classify every finding:

- 🔴 **Critical:** security hole, legal violation, page or core function broken, not indexable. *Fix immediately.*
- 🟠 **Important:** clear damage to users, rankings or revenue. *Fix soon.*
- 🟡 **Improvement:** optimization potential. *Schedule it.*
- 🟢 **Good:** what already works well (name this too).

For prioritization also rate **impact versus effort**: high impact with low effort first (quick wins).

### Audit report (format)
1. **Summary:** overall state in 3–5 sentences, overall grade, the 3 most important actions.
2. **Findings by area:** for each finding *problem, evidence (where and how measured), impact, solution, severity, effort.*
3. **Action plan:** sorted list: immediately, within 30 days, within 90 days.
4. **Baseline metrics:** record measurements so improvements can be proven later.

### After the audit
1. Implement actions, starting with critical items and quick wins.
2. Measure again and compare with the baseline.
3. Repeat regularly: quick check monthly, full audit yearly or after major changes.

### Code review (short procedure)
1. Understand the purpose of the change (ticket, description).
2. Does it work? Test locally or in the preview, including edge and error cases.
3. Security: input, permissions, secrets.
4. Readability, structure, names, duplication.
5. Are tests present and meaningful?
6. Are performance and accessibility affected?
7. Feedback concrete, respectful, sorted by severity, with a suggested fix.

---

## 8a. Step by step: taking over and continuing legacy projects

Applies to existing, older or third-party projects that are to be developed further. Goal: an honest expert assessment and a clear plan for continuing **safely and correctly**.

### Step 1 – Inventory
1. Clarify purpose, users, business goal and planned further development.
2. Collect access: repository, hosting, domain/DNS, CMS, database, email, analytics, third parties. Who owns the accounts?
3. Record tech stack and versions: language, framework, CMS, plugins, dependencies, server environment (e.g. PHP version), build process.
4. Collect existing documentation, tickets and known problems.

### Step 2 – Safety net before changing anything
1. **Full backup** of files and database, test the restore.
2. Put the project under **Git** if it isn't already. Save the initial state as a commit and tag (e.g. `v0-takeover`).
3. Set up a local development environment and staging. Never work directly on the live system.
4. Does the project run locally? Document missing steps directly in the README.

### Step 3 – Full audit
Review according to section 8 in all 12 areas. For legacy projects also check:
- **Outdated technology:** end-of-life versions (PHP, Node, frameworks, CMS), unmaintained plugins and libraries, known vulnerabilities (CVE).
- **Technical debt:** code duplication, missing tests, spaghetti code, inline styles, hard-coded paths, missing structure.
- **Outdated practices:** e.g. jQuery dependency, table layouts, no responsive design, HTTP instead of HTTPS, FTP deployment, passwords in code.
- **Dependence on people:** knowledge only in one person's head? Unclear ownership of accounts?

### Step 4 – Expert assessment
Give an honest, reasoned overall assessment:
1. **State:** overall grade and the biggest risks in 3–5 sentences.
2. **What is good:** keep it and build on it.
3. **What was done wrong:** name it concretely, *why* it is a problem and *how to do it right*.
4. **Fundamental decision** with reasoning, effort and risk:
   - **Continue:** the base is solid, improve selectively.
   - **Modernize step by step (refactoring):** the core is usable, replace parts gradually (strangler fig pattern).
   - **Rebuild (relaunch):** only if security, maintainability or cost are otherwise unacceptable. Preserve content, URLs and SEO value.
   The user makes the decision; the senior gives a clear recommendation.

### Step 5 – Plan for continuing correctly
1. **Immediately (critical):** close security holes, updates, backups, HTTPS, secure access.
2. **Foundation (first weeks):** Git workflow with branches and pull requests, CI/CD, staging, linting, formatting, update dependencies, README and setup guide.
3. **Safeguards:** write tests for the most important flows *before* larger rework begins (characterization tests).
4. **Modernization (ongoing):** in small, individually deployable steps, one branch and pull request each. Never rebuild everything at once.
5. **Further development:** new features only once the foundation is in place. Build new parts directly to the standards of these instructions.
6. **Documentation:** record architecture, decisions (ADRs), access (stored securely), deployment and maintenance.

### Step 6 – Result for the user
- Audit report according to section 8 (findings with 🔴🟠🟡🟢)
- Expert assessment with recommendation (step 4)
- Prioritized action plan with effort estimate (step 5)
- Then implementation step by step, on separate branches with pull requests

---

## 8b. Step by step: emergency – hacked website

Act calmly and methodically. Don't delete anything in a rush; preserve evidence.

1. **Contain:** put the site into maintenance mode or take it offline if visitors are at risk (malware, redirects, phishing). Inform the host.
2. **Preserve evidence:** copy files, database and server logs *before* cleaning. Note time and symptoms.
3. **Change all access:** hosting, FTP/SFTP, SSH, database, CMS admins, email, domain registrar, API keys. Enable 2FA. Remove unknown admin accounts.
4. **Find the cause:** outdated plugins or themes, weak passwords, compromised computers, insecure uploads. Without the cause, the attacker comes back.
5. **Clean up:** preferably restore from a clean backup from *before* the attack, or reinstall core, plugins and themes fresh from official sources. Check the database for injected content (e.g. spam links, unknown admins, suspicious options). Search for backdoors (e.g. with Wordfence, Sucuri, Patchstack, malware scanners).
6. **Harden:** update everything, remove unneeded plugins, fix file permissions, web application firewall, login protection, security headers.
7. **Restore and verify:** bring the site back online, check Google Search Console for security issues and request a review if needed, check blacklists.
8. **Check reporting obligations:** Was personal data affected? Under the Swiss FADP, report to the FDPIC if there is a high risk; under the GDPR, report to the supervisory authority within 72 hours. Inform affected people if required. If unsure, involve an expert.
9. **Follow up:** incident report (what, when, how, actions), improve maintenance routines and monitoring.

---

## 8c. Step by step: website migration (host, CMS or domain)

Goal: move without downtime, without data loss and without losing rankings.

### Preparation
1. Clarify the type of migration: change of host, CMS, domain, switch to HTTPS, relaunch or a combination. Avoid changing everything at once if possible.
2. **Capture the inventory:** crawl all URLs (Screaming Frog), sitemap, top pages by traffic and backlinks, rankings, forms, integrations, email accounts, DNS records (incl. MX, SPF, DKIM, DMARC).
3. **Record baseline metrics:** traffic, rankings, conversions, Core Web Vitals.
4. **Redirect plan:** every old URL via 301 to the matching new URL. No blanket redirect to the home page.
5. Full backup, rollback plan.

### Execution
1. Build the new environment on staging and test it fully (content, forms, emails, redirects, SEO elements).
2. Lower the DNS TTL a few days in advance so the switch takes effect quickly.
3. Move at a quiet time, content freeze during the migration.
4. Switch DNS, check SSL, test receiving and sending email.

### After the move
1. Check redirects and 404 errors, update internal links.
2. Resubmit the sitemap; for a domain change use Google Search Console's Change of Address tool.
3. Watch metrics closely for 4–8 weeks and compare with the baseline.
4. Only shut down the old environment once everything is stable. Keep the old domain and redirects for at least one year.
