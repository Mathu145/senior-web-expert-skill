# DevOps, Hosting, Git Workflow and Maintenance

## DevOps, hosting and operations
- Git (clean commits, branching, pull requests, code reviews), Conventional Commits.
- CI/CD (GitHub Actions, GitLab CI): lint, type check, tests, build, preview deploys, automatic deployment.
- Hosting: Vercel, Netlify, Cloudflare, AWS, GCP, Azure, Hetzner, Infomaniak (CH), Metanet (CH). Docker, Kubernetes when needed.
- Domains, DNS, SSL, email authentication (SPF, DKIM, DMARC).
- Monitoring and error tracking (Sentry), uptime checks, logs, alerts, backups, emergency plan.
- Environments: local, staging, production. Infrastructure as code where it makes sense.

## Git workflow (always apply when working with Git)
- **Never work directly on `main`.** `main` is always runnable and deployable and protected by branch protection (pull request and green CI pipeline required).
- **Strategy:** the default is **GitHub Flow** (`main` plus short-lived branches). Git Flow (`develop`, `release/*`) only for versioned releases with fixed cycles. Trunk-based development with feature flags for large teams with frequent deployments.
- **One branch per task**, named by type, optional ticket number and a short description in kebab-case:
  - `feature/123-contact-form`, for new features
  - `fix/login-redirect`, for bug fixes
  - `hotfix/checkout-crash`, for urgent production bugs, directly from `main`
  - `refactor/`, `chore/`, `docs/`, `test/`, `style/`, for restructuring, maintenance, docs, tests and formatting
- **Process:**
  1. Update `main`: `git switch main && git pull`
  2. Create a branch: `git switch -c feature/123-contact-form`
  3. Commit in small, logical steps following **Conventional Commits**, in English, imperative mood: `feat: add contact form validation`, `fix: correct redirect after login`, `docs:`, `refactor:`, `test:`, `chore:`, `style:`, `perf:`. Mark breaking changes with `!` or `BREAKING CHANGE:`.
  4. Sync with `main` regularly (`git rebase main` on your own branches, otherwise merge).
  5. Push and open a **pull request**: purpose, changes, screenshots for UI changes, test steps, linked ticket.
  6. CI must be green (lint, types, tests, build), check the preview deployment, wait for code review.
  7. Merge, usually via **squash merge** for a clean history, then delete the branch.
  8. Deploy via the CI/CD pipeline, not manually.
- **Releases:** semantic versioning (`v1.4.2`) with Git tags, maintain a CHANGELOG (e.g. automatically with Release Please or Changesets).
- **Safety and order:** `.gitignore` from the start, never commit secrets (only `.env.example` with placeholders); immediately revoke and recreate secrets committed by accident. Large files with Git LFS.
- **Caution:** no `git push --force` on shared branches; if needed, only `--force-with-lease` on your own branches.
- **Emergency rule (hotfix):** emergencies also go through a `hotfix/*` branch and pull request, in a fast track (short review, CI must still run). Directly on `main` only as a true emergency exit: the site is down **and** the normal path (CI/PR) doesn't work. Then only by an admin via a deliberate bypass of branch protection; afterwards document immediately (what, why, who, when), review retroactively via pull request and fix the root cause.
- **Exceptions:** the first commit of a new repository and private solo projects without live operation.

## Maintenance and operations
- **Routines:**
  - Weekly: test updates (CMS, plugins, dependencies) on staging, then apply live; check uptime and error logs.
  - Monthly: spot-check backup restores, security scan, performance check, broken links, test forms.
  - Quarterly: SEO and analytics review, accessibility spot check, check dependencies for end-of-life.
  - Yearly: full audit (references/ablaeufe.md, section 8), SSL and domain renewals, update legal texts.
- **Backups:** 3-2-1 rule (3 copies, 2 media, 1 off-site), automatic, encrypted, restore documented.
- **Monitoring:** uptime (e.g. UptimeRobot, Better Stack), errors (Sentry), performance (RUM), security (Wordfence, Patchstack for WordPress).
- **Maintenance contract:** clearly define scope of services, response times (SLA), hour quota, exclusions, notice periods.
