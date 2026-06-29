---
name: website-ai-slop-finder
description: "Audit any website URL for AI slop — the visual, typographic, copy, layout, and color patterns that mark a site as AI-generated. Produces a scored Markdown report with severity-tiered findings and a ready-to-paste fix checklist for a developer or coding agent. Use this skill when the user shares a URL and asks: 'check for AI slop', 'is this site AI-generated', 'audit this design', 'find the slop', 'what's wrong with this design', 'give me a fix report', or wants a checklist to hand to Claude Code or Cursor — even if they don't use the word 'slop'."
compatibility: Requires internet access for web fetching. Chrome MCP tools (mcp__Claude_in_Chrome__*) strongly recommended for visual inspection — without them, font and color findings may be UNCLEAR.
license: MIT
metadata:
  author: Bensigo
  version: "1.0"
---

# Website AI Slop Finder

Given a URL, inspect the site and score it against the 46-pattern AI slop catalog in
`references/slop-patterns.md`. Produce one `.md` file containing a scored audit report
and an agent fix checklist.

---

## Steps

### 1 — Get the URL
If not in the user's message, ask for it. Nothing else is needed to start.

### 2 — Inspect the site

**HTML fetch (always):** Use `mcp__workspace__web_fetch`. Extract:
- `font-family` values — flag Inter, Geist, Space Grotesk, Instrument Serif
- Gradient and color values in CSS or inline styles
- Section eyebrow labels (small uppercase text above headings)
- Numbered markers: 01, 02, 03 as section decorators
- Card border styles: check for thick single-side borders
- Body copy: scan for em-dashes (— or `&mdash;`), "theatre/theater", buzzwords

**Screenshots (if Chrome MCP available):**
Navigate with `mcp__Claude_in_Chrome__navigate`, then screenshot with
`mcp__Claude_in_Chrome__computer`. Capture: hero, a mid-section, footer — minimum 3 shots.
Screenshots catch rendered fonts, actual gradient colors, card styling, and image quality
that HTML alone misses.

If Chrome tools aren't available, note "visual inspection not available" in the Summary and
mark font/color findings as UNCLEAR where uncertain.

### 3 — Score against the pattern catalog

Read `references/slop-patterns.md`. Check every pattern against your observations.

Label each as **FOUND**, **CLEAR**, or **UNCLEAR**. Only report FOUND and UNCLEAR.

Assign severity:
- **HIGH** — instantly marks the site as AI-generated (01/02/03 markers, purple gradient,
  side-tab card border, eyebrow pill chip, Inter everywhere, identical card grid)
- **MEDIUM** — weakens brand distinctiveness (cream background, theatre copy, em-dash overuse,
  hero metric layout, gradient text, repeated section kickers)
- **LOW** — subtle compound tell (monotonous spacing, aphoristic cadence, buzzwords, bounce easing)

### 4 — Save and present output

Run: `python3 scripts/generate_report.py` — it writes the skeleton file.
Then fill in your findings using the templates below.

Save as `[domain]-ai-slop-report.md` in the outputs directory.
Present with `mcp__cowork__present_files`.
Tell the user the total score and top 2 critical fixes in one sentence.

---

## Report template

```markdown
# AI Slop Audit — [Site Name]
**URL:** [url]
**Date:** [YYYY-MM-DD]
**Slop score:** [X / 46 patterns triggered]

---

## Summary
[2–3 sentences: what's strong, what's failing, overall verdict.]

---

## Findings

### 🔴 High severity ([N] found)

**[Pattern name]** — [Category]
Where: [exact element, section, or quoted copy]
Why it matters: [one sentence]
Fix: [one concrete action]

### 🟡 Medium severity ([N] found)
[same structure]

### 🟠 Low severity ([N] found)
[same structure]

### ⚪ Unclear — needs visual confirmation
[Pattern name] — [why it couldn't be confirmed]

---

## Strengths (do not change)
- [design choice] — [why it's working]
```

## Fix checklist template

```markdown
---

## Agent Fix Checklist
> Paste into Claude Code, Cursor, or your coding agent. Work top to bottom.
> Do not modify items in the "Do NOT change" section.

### Must fix (high severity)
- [ ] [verb] [exact element] — [what to change it to]

### Should fix (medium severity)
- [ ] [verb] [exact element] — [what to change it to]

### Consider fixing (low severity)
- [ ] [verb] [exact element] — [what to change it to]

### Do NOT change
- [element] — [why it's a strength]
```

---

## Gotchas

- **Cream vs white:** `#FAF9F6`, `#F5F4EE`, `#FDFBF7` all look "white" but carry warm yellow — compare to true `#FFFFFF`. If there's visible warmth, it's the cream pattern.
- **Font names hide in `<link>` URLs.** If no `font-family` in inline styles, check `<link href="...fonts.googleapis.com/css?family=Inter...">`.
- **Both spellings count.** Scan for "theatre" and "theater".
- **Em-dashes in HTML.** Count both `—` (literal) and `&mdash;` (entity).
- **The fix checklist is for a coding agent.** Each item must be specific enough to execute without follow-up. Bad: "fix the typography." Good: "Replace `font-family: 'Inter', sans-serif` on `h1–h3` with a distinctive display font (e.g. Fraunces, Bricolage Grotesque)."
- **Quote exact copy.** For every copy finding, paste the verbatim text from the page.
- **Strengths section is not optional.** Every site has something working. Name it explicitly so a coding agent doesn't break it.

---

## Reference

`references/slop-patterns.md` — full 46-pattern catalog with detection instructions.
Read it at Step 3 before scoring.
