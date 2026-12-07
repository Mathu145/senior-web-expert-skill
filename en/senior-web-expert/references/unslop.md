# Unslop: Designs That Don't Feel Vibecoded

> **Source and license:** adapted from **unslop** by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), https://github.com/heydamir/unslop, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). **Changes:** condensed, reworded and merged into the Senior Web Expert skill; translated into German for the German version; the story-video tooling, image references, glyph-effect code and the full right-to-left and CJK guides were left out. If the original unslop skill is installed, prefer it for a full redesign run. Keep this credit in every copy and adaptation.

Use this file whenever you design or review a UI, and always when a screen looks AI-generated: purple gradients, glows, gradient text, emoji labels, "New ✨" badges, glossy blobs, uppercase tracked labels, pulsing elements or uneven spacing.

## The core idea

Vibecoded UI spreads color and effects over the chrome (backgrounds, buttons, borders, labels). Designed UI keeps the chrome quiet and puts the richness into **one or two moments of real content** people remember: a carefully drawn chart, a rendered object from the product's world, a real product preview.

Unslopping keeps the product (features, content, section order) and makes every size, color, word and image deliberate. A screen that is clean but could belong to any product is not done yet.

**What good looks like:** one bright element per screen; quiet chrome with tinted neutrals and one accent; a visual you can explain in one sentence; headlines on calm, empty space with one primary and at most one secondary action; previews with plausible data and objects with real weight, light and shadow.

## How to run it

1. **Look at the real screen.** Render it and take a screenshot, so you judge what people see and not only the code. With only a live URL, save the page and work on a copy; with only a screenshot, rebuild it as one static HTML file first.
2. **Audit.** Go through the signs below and list every one you find, one line each with where it lives.
3. **Decide how much to change.**
   - *Heavy slop* (many signs across color, type, icons, copy): run all nine passes.
   - *Light slop:* polish only what the audit found, keep the existing brand, palette, type and layout. Bigger ideas go into the report as suggestions.
   - *No slop:* say so, suggest two or three small refinements with exact values, and apply them only if the user agrees. Never change a good screen just to make it different.
4. **Set the direction and stop.** Write the five lines below, show audit and direction to the user and wait for their answer before editing, unless they already said to just do it.
5. **Fix in nine passes, in order**, each across the whole screen before the next. Spacing first (everything reads differently once the rhythm is right), copy before type and layout (headline length decides size and position), visuals and motion last.
6. **Check** with the checklist at the end, render again, compare with the audit list.
7. **Report** the direction, a few lines per pass, and any image prompt you wrote.

Keep a run quick: render to check at most three times.

## Direction (five lines, from the product, never from trends)

- **Product:** what it does and for whom, in one plain sentence.
- **Character:** two or three concrete words, like "calm, exact, a little warm". Not allowed: clean, modern, sleek, minimal, premium (they describe every template).
- **World:** the place or material the product belongs to (a note app near paper and ink, a monitoring tool near instruments and night shifts). It sets the tint of the neutrals, the accent and the visual.
- **Moments:** one or two places where the screen gets rich color and detail, taken from what the product shows.
- **Signature:** one small detail only this product would have, used consistently (e.g. a live status dot, keycaps, a route line). One, not five.

A real brand (logo, color, typeface that is not slop) is kept and the direction is built around it. A violet-to-blue gradient, sparkles and glow are not brand, even in the logo, unless the user says so.

## The nine passes

### 1. Spacing
- Everything on a **4px grid** (2px only for nudges inside small controls).
- Same thing, same size: one row height and one gap per list, one padding per row of cards.
- Space shows grouping: smaller inside a group, larger between groups.
- Icons in one column, labels on one line, numbers right-aligned in one column.
- Padding by density: compact panels and sidebars ~16, cards 20–24, page edges 24–32.
- Navigation rows 32–36 tall with 2–4 between them; a section label sits closer to its items (e.g. 24 above, 8 below).
- Replace one-off values like `mt-[13px]` with steps from the scale.

### 2. Color
- **One neutral ramp**, slightly tinted toward the world; background, surfaces, borders and text all come from it.
- In apps and dashboards, surfaces stay neutral (people look at them for hours); the world shows in the accent, charts and moments. Landing pages may tint surfaces further.
- **Three text roles:** primary, secondary, muted.
- **One accent**, used rarely: the primary action, the selection or the one number that matters. A real brand color becomes the accent and leaves the surfaces.
- Text on the accent reaches **4.5:1**; darken the accent or use dark text if not.
- Semantic colors only carry meaning (green good, red error) and are toned to the palette.
- Remove hue-to-hue gradients, gradient text, colored glows and shadows, color blobs, neon borders. Borders are hairlines at 6–10 % of the text color. On dark themes, depth comes from surface steps and hairlines, not shadows.

### 3. Icons
- Emoji used as icons or decoration become line icons from **one set** (the project's own, otherwise e.g. Lucide).
- One size and stroke everywhere (16 or 18px, stroke 1.5), in the color of their text role, never their own colors.
- Same icon box width in every row, fixed gap of 8–10 to the label. Drop icons that add nothing; categories that need color get a small status dot.

### 4. Copy
- Headlines say what the product does for whom, so they couldn't fit another product. Use facts already on the page, invent nothing.
- No exclamation marks in interface text, no greeting headlines like "Welcome back! 👋"; the title names the context (page or period).
- Short labels ("Search", not "Search anything..."). Changes say what they compare to ("+12 % vs last month").
- No periods on headlines, labels, buttons and captions; only multi-sentence paragraphs keep them.
- No hype words (supercharge, seamless, unlock, magic, revolutionize, game-changing), no "AI-powered" everywhere.
- Unverifiable claims ("Loved by 10,000+ teams") are confirmed with the user and made quiet and specific, or removed.
- Mock data looks real; badges like "PRO", "New ✨" go away unless really needed, then as quiet text.

### 5. Type
- Choose type for the character in the direction; keep a real brand font. One interface family plus at most one partner (a mono for figures and meta, or a display face for large headlines).
- Few sizes, weights **400 and 500**, 600 at most for rare emphasis. No 700–900 headings, no gradient text, no italic for emphasis.
- Hierarchy from size and color, not weight. **Sentence case** everywhere (no uppercase, widely tracked labels).
- No negative letter spacing on small text; tight tracking only for large display text.
- Numbers with `tabular-nums` and **one format** across the screen.

### 6. Layout
- Keep sections and their order; proportions and alignment inside may change.
- Apps keep real app proportions: full viewport shell, sidebar 240–280, fluid content capped around 1440–1600. Never squeeze an app into a narrow centered column.
- Strongest landing hero: one wide scene image edge to edge, subject on one side, headline on the calm empty part, product view rising from the bottom. Without a scene: an asymmetric split (visual at least half the width) or text over a large product view. Everything stacked and centered is the template default.
- Long headlines align left. One primary and at most one secondary action. Quiet navigation: logo, links, one button; "Log in" as a text link.
- Compose the first screen as a whole, without a dead empty band. On mobile, stack in reading order and simplify dense previews instead of shrinking them (no text below 11px).

### 7. Details
- **Nested radius:** inner = outer minus padding, never below 4. Controls 8–10, cards 12–16, panels 14–20. Not everything is a pill.
- Counts and meta as quiet (often mono, muted) text; shortcuts as small keycaps.
- Charts: muted grid and labels, one accent per chart on the thing that matters, the rest in neutral steps. One main chart clearly largest; other data smaller and different in kind (list with thin bars, short table). Pick the chart type for the data (trend = line, comparison = bars, share = one stacked bar, goal = progress bar).
- Stat cards are numbers: label, big figure, change with reference. No sparklines or mini bars as filler. Vary card widths instead of identical cards in a row.
- Active state: a small surface step with a hairline highlight, not a gradient with glow. Hover and focus states inside the palette, visible focus ring.
- Logo: the product name in the main family plus a simple flat mark; no gradient wordmark, no sparkle tile.

### 8. Visuals
- Remove decorative filler: glossy blobs, orbs, nebulas, floating cubes, glowing grids, holographic brains, robots.
- A landing hero gets a visual that shows something true: a scene from the product's world (if an image tool is available, after asking the user, since generation can cost money) and/or a **product preview built in code** with plausible data.
- Dashboards and app screens rarely need generated images; their moments come from the product (a carefully drawn chart, real content, a physical object like a payment card built in code).
- Write the visual's subject as one sentence first. Prompt recipe: subject, setting, light and palette (name the page background color), one style, composition with room for text, exclusions (no text, logos, UI, watermark), format at twice the display size. Avoid prompts for grain or paper texture.
- Without an image tool: build what you can in code, put the prompt in the report and leave an empty slot of the right size (plain surface, no text).
- Images blend into the page (matching background or soft mask), are exported as WebP/AVIF with real alt text and fixed dimensions.

### 9. Motion
- Remove looping motion without reason (`animate-pulse`/`animate-ping` on things that aren't live, shimmer, breathing glows, floating elements, parallax).
- Remove `transition-all`, bouncy springs, `hover:scale` on cards.
- Keep motion that explains: hover = quick color or surface change, press = tiny scale down (0.97–0.98), menus fade and rise a few pixels, changed numbers tween.
- Transition only color, background, border, opacity and transform; never width, height, top, left or large blurs.
- **One easing curve** (e.g. `cubic-bezier(0.22, 1, 0.36, 1)`), durations: 120–180ms feedback, 160–220ms menus, 300–500ms entrances; at most one short entrance on load (fade and rise 6–12px, small stagger). Respect `prefers-reduced-motion`.

## Signs of slop (audit list)

| Group | Sign | Fix |
|---|---|---|
| Surfaces and color | Purple-to-blue or violet-to-pink gradients, gradient text, colored glows, color blobs, neon borders, glass cards with colored shadows, five near-identical text tints, everything highlighted | Neutral ramp, three text roles, one accent, hairlines, depth from surface steps |
| Type | 800–900 headings, uppercase tracked labels, too many sizes, mixed number formats, negative tracking on small text, italic emphasis | Few sizes, 400/500, sentence case, tabular figures, one format |
| Icons | Emoji as icons or status, emoji in pills, icons in many sizes and colors, ✨ for anything AI | One line icon set, one size, text-role color, or nothing |
| Spacing | Arbitrary values, uneven rows or card padding, groups closer to neighbors than to their own items, unbalanced section gaps | 4px scale, one height and gap, grouping by space |
| Copy | Greeting headlines, exclamation marks, changes without reference, wordy placeholders, hype words, periods on labels, fake-looking data | Plain, specific, referenced, plausible |
| Components | Glowing pills, badges everywhere, everything a pill, rainbow or glowing charts, sparklines in every stat card, identical cards side by side, gradient logo tile or glossy orb | Quiet text and keycaps, radius by size, one accent per chart, varied widths, flat logo |
| Landing pages | "✨ Introducing X" pill, generic headline ("Supercharge your workflow with AI"), shimmer headline, blobs behind the hero, everything centered, three or more buttons, unsourced social proof, parallax, emoji feature cards | Specific headline, one real visual, split layout, one or two actions, verified quiet proof |
| Visuals | Glossy 3D blobs, nebulas, robots, glowing brains, text baked into images, images with hard edges in a different black, a visual on every section | The product itself or one concrete metaphor, blended edges, one visual where it helps |
| Motion | Pulsing non-live elements, `transition-all`, `hover:scale`, bouncy springs, everything flying in, animating layout properties | Purposeful motion, one curve, transform and opacity only |

**Template look (after cleaning):** a pure grey page, Inter, white text and the old brand color on one button for a product whose world is warm; a headline that fits another product if you swap the name; an empty or generic hero visual; every product getting the same layout, type and palette. Let the direction decide instead.

## Starting tokens (adapt to the direction)

- **Spacing scale:** 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128. Inside controls 4–12, related items 2–8, between groups 12–24, sections 32–64 (landing 80–128). Rows 32 compact, 36 default, 40–44 touch.
- **Neutral ramp, dark (graphite):** deepest #0f0f10, page #141415, card #19191b, raised #232325, text #ededed / #a1a1a6 / #85858b, hairline = text at 8 %.
- **Neutral ramp, light (graphite):** page #fafafa, card #ffffff, raised #f4f4f5, text #171717 / #525252 / #737373. Warm ramps suit paper, wood, food and craft; ink ramps suit night, water and technical products. Keep saturation very low.
- **Accent:** a real brand color, otherwise from the world (warm: amber, coral; cool: cobalt, teal; natural: moss, sage). Avoid purple-blue unless the brand really is purple. A few percent of the screen.
- **Type scale:** meta 12, captions 13–14, body 14–15, card figures 28–32 tabular, page title 28–36, hero headline 56–72 desktop / 36–44 mobile at weight 400–500. Letter spacing 0 below 16px; display text from 40px may go to −0.02em, from 56px to −0.03em.
- **Type pairing by character:** precise/technical (Geist, Inter, IBM Plex Sans + a mono), warm/human (Instrument Sans, DM Sans, Figtree + optional serif for the hero), editorial (sans interface + Newsreader, Instrument Serif or Fraunces for headlines), playful (Space Grotesk, Bricolage Grotesque + a mono for labels).
- **Radius:** keycap/tag 4–6, row/input/button 8–10, card 12–16, panel 14–20.
- **Buttons:** hero 44–48 tall, navigation 32–36, side padding 16–20.

## Do not

- Rename the product or change what it is (features, content, section order) unless asked.
- Replace removed decoration with new decoration, or one trend with another (glass, grain, noise, neon, bento grids).
- Invent features, claims or data.
- Fall back to the same look for every product: the direction decides palette tint, type and visual.

## Checklist

- [ ] Direction written, every pass follows it
- [ ] All spacing on the 4px scale; equal things have equal sizes; icons, labels and numbers aligned
- [ ] One tinted neutral ramp, three text roles, one accent with enough contrast
- [ ] No hue gradients, gradient text, glows, colored shadows or color blobs
- [ ] No emoji in the interface; one icon set, one size and stroke
- [ ] Type chosen for the character, weights 400–600, sentence case, no italic emphasis, no negative tracking on small text
- [ ] No exclamation marks, no periods on short strings, no greeting headline, no unverified claims
- [ ] Numbers in one format with tabular figures
- [ ] Nested radii add up; buttons share the control radius
- [ ] Hero has a real visual or a product preview with at least one moment, never filler or a labeled placeholder
- [ ] First screen composed as a whole, no dead empty band
- [ ] No looping or bouncy motion, one easing curve, no animated layout properties
- [ ] **Template check:** if you swapped in another product's name, would the screen still fit? If yes, push the direction harder in copy, visual and signature

---

Adapted from unslop by Damir Sokolovsky (@heydamir), https://github.com/heydamir/unslop, CC BY 4.0. Keep this credit in copies and adaptations.
