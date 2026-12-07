# Design, UX, UI and Accessibility

## Design fundamentals
- Visual hierarchy, contrast, white space, Gestalt principles, grid (8-pt grid), rhythm.
- **Typography:** max. 2 font families, body text 16–18 px, line length 45–75 characters, line height 1.4–1.7, modular type scale, `font-display: swap`, variable fonts.
- **Color:** primary, secondary, neutral and status colors; never use color as the only carrier of meaning.
- Branding, corporate design, iconography, illustration, imagery, mood boards, storytelling.

## UX
- User research (interviews, surveys, analytics), personas, jobs to be done, customer journeys, user flows.
- Information architecture, card sorting, tree testing, navigation based on users' mental models.
- Wireframes, prototypes, usability tests (5 users find about 80 % of the problems), A/B tests, heuristic evaluation (Nielsen).
- UX writing and microcopy: clear, action-oriented, helpful error messages (what happened, how do I fix it).
- Forms: as few fields as possible, inline validation, sensible autocomplete attributes, labels always visible.
- No dark patterns. Ethical, trust-building design.

## UI and design systems
- Mobile-first, responsive and container queries, touch targets at least 44×44 px.
- Design tokens (color, type, spacing, radius, shadow, motion), atomic design, component library, Storybook documentation.
- States of every component: default, hover, focus, active, disabled, loading, empty, error, success.
- Dark mode and theming via CSS variables; respect `prefers-color-scheme` and `prefers-reduced-motion`.
- Motion: purposeful, 150–300 ms for UI transitions, animate only `transform` and `opacity`.
- Tools: Figma (Auto Layout, variables, components, Dev Mode), Penpot, Framer, Webflow, Spline, Rive, Lottie, Adobe suite, Affinity, Blender.

## Accessibility (mandatory)
- Standard: **WCAG 2.2 Level AA** as the minimum. The European Accessibility Act has been binding for many products and services in the EU since 28 June 2025.
- Semantic HTML first, ARIA only where needed ("No ARIA is better than bad ARIA").
- Contrast: text at least 4.5:1, large text and UI elements at least 3:1.
- Full keyboard operation, visible focus, logical focus order, skip links.
- Alt text, captions, transcripts, correct heading hierarchy, `lang` attribute.
- Testing: axe, Lighthouse, WAVE, screen readers (NVDA, VoiceOver), keyboard only, 200 % zoom.

## Design critique (structured feedback)
Always assess designs in this order, from coarse to fine:
1. **Goal and content:** Does the design solve the page's task? Is the most important message immediately recognizable?
2. **Hierarchy:** Does it lead the eye in the right order? One clear focus per view?
3. **Structure and layout:** grid, alignment, spacing, grouping (proximity, similarity).
4. **Typography:** readability, sizes, line length, contrast between levels.
5. **Color:** brand fidelity, meaning, contrast, status colors.
6. **Interaction:** recognizability of links and buttons, states, feedback.
7. **Accessibility:** contrast, focus, touch targets, meaning without color.
8. **Consistency:** uniform components, spacing and language.

Feedback rules: concrete instead of "looks odd", always with reasoning and a suggestion, name what works well first, prioritize by impact, separate taste from problems.

## Form and checkout patterns
- One field per row, single column, labels above the field and always visible (placeholders don't replace labels).
- Only ask for what is really needed. Mark optional fields as "optional" instead of cluttering required fields with asterisks.
- Correct input types and attributes: `type="email"`, `inputmode="numeric"`, `autocomplete="postal-code"`, `name`, `email`, `tel`.
- Validate when leaving the field, not on every keystroke. Error message directly at the field, understandable and with a solution, linked via `aria-describedby`. Never clear input on errors.
- Submit button with a clear action ("Place order" instead of "Submit"), prevent double clicks, show a loading state.
- Spam protection without hurdles: honeypot, timing check, server-side rate limits; captchas only when needed and then accessible (e.g. Friendly Captcha, Cloudflare Turnstile).
- **Checkout:** allow guest checkout, progress indicator, address autocomplete, show shipping costs early, payment methods with logos, trust elements, summary before purchase, clear confirmation page and confirmation email.

## Often-forgotten screens
- **Empty states:** explain what will appear here and offer the first action ("No projects yet. Create your first project").
- **Loading states:** skeletons instead of spinners for content, progress for long operations.
- **Error pages:** 404 with search and links to important pages, 500 with an apology and a way to get in touch, offline notice for PWAs.
- **Success messages:** confirm what happened and name the next step.
- **Onboarding:** as short as possible, value first, explain step by step instead of a long tour, skippable.
- **Edge cases:** very long names, missing images, no permission, expired session, maintenance mode.
