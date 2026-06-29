# AI Slop Pattern Catalog
> Source: impeccable.style/slop (46-pattern catalog) + 925studios AI slop guide
> Last updated: 2026-06-29

This is the reference catalog used by the website-ai-slop-finder skill.
Each pattern includes: name, category, detection method, and what to look for.

---

## Category 1 — Visual Details (7 patterns)

**VD-1: Side-tab accent border**
The single most recognizable AI-generated UI tell. A thick colored border on ONE side of a
rounded card (left or top), clashing with the border-radius.
Look for: `border-left: 4px solid [color]` or `border-top: 4px solid` on cards with `border-radius`.

**VD-2: Glassmorphism everywhere**
Blur/frost effects and glass cards used decoratively rather than to solve a real layering problem.
Look for: `backdrop-filter: blur()`, `background: rgba(255,255,255,0.1)`, frosted overlays on
sections, cards, or navbars that don't need layering context.

**VD-3: Hairline border with wide shadow**
A 1px border paired with a wide, diffuse box-shadow on the same element. A recurring generated-UI
signature — commit to one: defined edge OR soft elevation, not both.
Look for: `border: 1px solid` + `box-shadow: 0 20px 60px rgba(...)` on the same element.

**VD-4: Repeating-gradient stripes**
Diagonal or horizontal repeating-gradient stripes used as surface decoration.
Look for: `repeating-linear-gradient` in background styles on sections or cards.

**VD-5: Extreme border-radius on cards**
Cards, sections, or inputs rounded to 24px+ on small elements, turning everything into blobs.
Cards top out around 12–16px; full-pill is for tags and buttons only.
Look for: `border-radius: 24px` or higher on card containers.

**VD-6: Amateurish hand-drawn SVG**
Hand-coded SVG illustrations of scenes or mascots that read as amateur doodles.
Look for: inline `<svg>` elements with `<path>` drawing scenes or characters (not icons).

**VD-7: Frosted/glass card on a plain background**
Glassmorphism applied to cards sitting on a flat background with no actual layering need.
A tell because it implies depth that isn't there.

---

## Category 2 — Typography (10 patterns)

**TY-1: Flat type hierarchy**
Font sizes too close together across headings, subheadings, and body text. No clear visual
rhythm. Aim for at least a 1.25 ratio between type scale steps.
Look for: h1/h2/h3/body sizes within 4–6px of each other.

**TY-2: Icon tile stacked above heading**
A small rounded-square icon container sitting above a heading — the universal AI feature-card
template. Every generator outputs this exact shape.
Look for: `<div class="icon-container">` or similar wrapper above `<h3>` in feature sections.

**TY-3: Italic serif display headline**
An oversized italic serif used as the primary hero headline. Has become the universal AI-startup
landing page hero move. Fine in isolation; a tell when repeated across thousands of sites.
Look for: `font-style: italic` on the h1 combined with a serif font-family.

**TY-4: Hero eyebrow / pill chip**
A tiny uppercase letter-spaced label sitting immediately above an oversized hero headline,
or the same text rendered inside a pill/badge shape.
Look for: `<p class="eyebrow">`, `<span class="label">`, or small pill badges directly above h1.

**TY-5: Repeated section kicker labels**
Every section opens with a tiny uppercase tracked label (e.g. "FEATURES", "PRICING", "HOW IT WORKS")
above its heading. Turns a brand page into AI editorial scaffolding.
Look for: the same small-caps or tracked label pattern appearing before every section heading.

**TY-6: Oversized hero headline**
A full-sentence headline set at display size (80px+) dominates the viewport. A punchy 1–2 word
headline at that size is fine; a long sentence is the problem.
Look for: h1 text longer than ~6 words set at 72px or larger.

**TY-7: Crushed letter spacing**
Letter spacing pulled tighter than normal on headings, to the point characters lose their shapes.
Look for: `letter-spacing: -0.05em` or tighter on body text or small headings.

**TY-8: Overused / default font**
Inter, Geist, Space Grotesk, or Instrument Serif — fonts so common on AI-built sites they no
longer feel distinctive. The new wave of 2026 AI sites converges on these faces.
Look for: `font-family: 'Inter'`, `'Geist'`, `'Space Grotesk'`, `'Instrument Serif'` in CSS.

**TY-9: Single font for everything**
Only one font family used across the entire page — headings, body, labels, buttons.
Look for: only one `font-family` declaration in the stylesheet for all elements.

**TY-10: All-caps body text**
Long passages of body text set in uppercase, destroying readability.
Look for: `text-transform: uppercase` on paragraphs or content blocks longer than ~3 words.

---

## Category 3 — Color & Contrast (5 patterns)

**CC-1: AI color palette (purple-violet gradient + cyan-on-dark)**
Purple/violet gradients and cyan accents on dark backgrounds are the #1 most recognizable
AI color combination. Immediate tell.
Look for: `#6B21A8`, `#7C3AED`, `#8B5CF6`, `#06B6D4` in gradients or as primary brand colors.

**CC-2: Dark mode with glowing accents**
Dark backgrounds with colored `box-shadow` glows around elements. The default "cool" look
of AI-generated UIs.
Look for: `box-shadow: 0 0 20px [color]` or `box-shadow: 0 0 [X]px rgba(...)` on elements
inside dark-background sections.

**CC-3: Gradient text**
Text rendered with a gradient fill rather than a solid color. Common on headings and metric
numbers. Decorative rather than meaningful.
Look for: `-webkit-background-clip: text` + `background: linear-gradient(...)` on text elements.

**CC-4: Gray text on colored background**
Gray text (`color: #888` or similar) placed on a colored (non-white) background, creating a
washed-out, low-contrast result.
Look for: light gray `color` values on elements inside colored containers.

**CC-5: Cream / beige palette**
Warm off-white or cream used as the primary page background — the "tasteful default" AI surface,
reached for by reflex. Fine in isolation; a tell when combined with other patterns.
Look for: `background: #FAF9F6`, `#F5F4EE`, `#FFFBF5`, or similar warm off-white on `body` or
main container.

---

## Category 4 — Layout & Space (8 patterns)

**LS-1: Hero metric layout**
Big number + small label + 3–4 supporting stats in a grid below. Used everywhere, trusted
nowhere. Signals credibility through statistics rather than through substance.
Look for: a large display-size number (revenue, users, uptime) followed by a row of 3–4
smaller metric+label pairs.

**LS-2: Identical card grids**
A grid of same-sized cards each containing icon + heading + short text, repeated identically.
The default AI homepage feature layout. No visual hierarchy, no variation.
Look for: `display: grid; grid-template-columns: repeat(3, 1fr)` with all cards having the
same height and identical internal structure.

**LS-3: Monotonous spacing**
The same gap or padding value used throughout the page with no rhythm or variation.
Look for: a single spacing value (e.g. `gap: 24px`, `padding: 24px`) repeated identically
across all sections and components.

**LS-4: Nested cards**
Cards inside cards, creating visual noise and excessive depth. Flatten the hierarchy: use
spacing, typography, and dividers instead of nesting containers.
Look for: `.card` elements containing child `.card` or `.card-inner` elements.

**LS-5: Numbered section markers (01 / 02 / 03)**
Large display-size numbers used as section labels or decorative elements. Used as scaffolding
when sections aren't actually a sequence that benefits from numbering.
Look for: large `01`, `02`, `03` text in section headers or as background decoration.

**LS-6: Line length too long**
Text lines wider than ~80 characters make reading hard. The eye loses its place tracking back
to the start of the next line.
Look for: absence of `max-width` on text containers, or `max-width` set wider than ~75ch.

**LS-7: Content overflowing its container**
Content renders wider than its container, spilling out or forcing horizontal scrollbar.
Look for: `overflow-x: scroll` on `body`, or elements with fixed widths wider than the viewport.

**LS-8: Cramped padding**
Text too close to the edge of its bordered or colored container. Less than 8px of padding
inside a card or button.
Look for: `padding: 4px` or less inside bordered containers.

---

## Category 5 — Motion (3 patterns)

**MO-1: Bounce or elastic easing**
Bounce and elastic easing on UI elements (dialogs that spring in, cards that overshoot).
Feels dated and tacky on interface elements.
Look for: `cubic-bezier` values that overshoot (e.g. values above 1 or below 0), or
`animation: bounce` / `elastic` keyframe names.

**MO-2: Layout property animation**
Animating `width`, `height`, `padding`, or `margin` causes layout thrash and janky performance.
Should use `transform` and `opacity` instead.
Look for: CSS transitions or animations targeting `width`, `height`, `top`, `left`, `padding`,
or `margin`.

**MO-3: Image hover transform (scale/rotate)**
Scaling or rotating an image on hover. A recurring generated-UI signature.
Look for: `img:hover { transform: scale(...) }` or `transform: rotate(...)` on hover.

---

## Category 6 — Copy (4 patterns)

**CO-1: Em-dash overuse**
More than 1–2 em-dashes in body copy is an AI cadence tell. AI loves to use em-dashes
to connect clauses that should be separate sentences or use commas.
Look for: `—` (em-dash) appearing 3+ times in body paragraphs, or more than once per sentence.

**CO-2: Marketing buzzwords**
Generic SaaS phrases that say nothing specific about the product.
Full list of tells: streamline, empower, supercharge, world-class, enterprise-grade,
next-generation, cutting-edge, seamless, robust, leverage, unlock, revolutionize, game-changing,
best-in-class, all-in-one, end-to-end, harness, elevate, transform, accelerate.
Look for: any of these words in headlines, hero copy, or feature descriptions.

**CO-3: Aphoristic-cadence copy**
Sections or paragraphs that land on a short manufactured-contrast rebuttal.
Pattern: "[negative framing]. [short positive restatement]."
Example: "No dashboards full of noise. Just the numbers."
One instance is fine; the repeated pattern across multiple sections is the tell.

**CO-4: Theater framing copy**
Dismissing something as "theatre" or "theater" as a rhetorical move.
Example: "no paperwork theatre", "no security theater", "cut the performance theater".
Say plainly what the product does instead of what it dismisses.
Look for: the words "theatre" or "theater" in marketing copy.

---

## Category 7 — Imagery (1 pattern)

**IM-1: Broken or placeholder image**
`<img>` tags with empty `src`, missing `src`, or placeholder values like `src="/placeholder.png"`
or `src="https://placehold.co/..."`.
Look for: `src=""`, `src="#"`, `src="/images/placeholder"`, or placehold.co / lorempixel / picsum
URLs in image tags.

**IM-2: Stock photography / AI illustrations (visual inspection required)**
Hero images featuring generic stock people (diverse group, laptops, bright office) or abstract
3D AI-generated blobs/shapes with no brand specificity.
Look for: Unsplash/Pexels URLs in image `src`, or descriptions suggesting generic imagery.
Requires visual inspection to confirm.

---

## Category 8 — General Quality (8 patterns)

**GQ-1: Low contrast text**
Text that doesn't meet WCAG AA contrast requirements (4.5:1 for body, 3:1 for large text).
Look for: light gray text (`#999`, `#aaa`, `#bbb`) on white backgrounds, or any text on
colored backgrounds without contrast checking.

**GQ-2: Skipped heading level**
Heading levels that skip (e.g. h1 → h3 with no h2). Breaks screen reader navigation.
Look for: heading sequence in the HTML — check for gaps like `<h1>` followed directly by `<h3>`.

**GQ-3: Tight line height**
Line height below 1.3x the font size on body text, making multi-line text hard to read.
Look for: `line-height: 1.1` or `line-height: 1.2` on paragraphs.

**GQ-4: Tiny body text**
Body text below 12px — hard to read especially on high-DPI screens.
Look for: `font-size: 10px`, `11px`, or `12px` on paragraph or content text.

**GQ-5: Justified text**
`text-align: justify` on body text without CSS hyphenation creates rivers of whitespace.
Look for: `text-align: justify` in paragraph styles.

**GQ-6: Wide letter spacing on body text**
Letter spacing above 0.05em on body text disrupts natural character groupings.
Look for: `letter-spacing: 0.1em` or higher on paragraph or body text.

**GQ-7: Body text touching viewport edge**
Body paragraphs rendering flush against the left or right viewport edge.
Look for: absence of horizontal `padding` on the body container for mobile viewports.

**GQ-8: Positioned child clipped by overflow container**
A `overflow: hidden` container wrapping an absolutely-positioned child, clipping tooltips,
menus, or popovers.
Look for: `overflow: hidden` on a parent that contains `position: absolute` children.

---

## Quick-scan checklist (run these first)

When auditing, scan for these high-signal patterns first — if you find 3+, it's almost
certainly an AI-generated site:

1. Font is Inter, Geist, or Space Grotesk
2. Purple-to-blue gradient anywhere
3. Section eyebrow labels on every section
4. 01 / 02 / 03 numbered markers
5. Identical feature card grid (icon + heading + text × 6)
6. "Supercharge", "seamless", "empower", or similar buzzword in hero copy
7. Side-tab accent border on cards
8. Cream/beige background + dark overlay sections
9. Em-dash appearing 3+ times in body copy
10. Gradient text on headings or metric numbers
