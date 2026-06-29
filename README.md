# website-ai-slop-finder

A Claude skill that audits any website URL for AI-generated design patterns ("AI slop") and produces a scored Markdown report plus a ready-to-paste agent fix checklist.

## What it does

1. Fetches and visually inspects a website (HTML + screenshots via Chrome MCP)
2. Scores it against a catalog of 46+ AI slop patterns across 8 categories
3. Returns a `.md` file containing:
   - Severity-tiered findings with exact locations and fixes
   - A Strengths section (what to preserve)
   - An Agent Fix Checklist you can paste directly into Claude Code, Cursor, or any coding agent

## Pattern categories

- Visual Details (borders, glassmorphism, shadows, radius)
- Typography (Inter overuse, flat hierarchy, eyebrow chips, section kickers)
- Color & Contrast (purple gradients, cream backgrounds, gradient text)
- Layout & Space (01/02/03 markers, identical card grids, hero metrics)
- Motion (bounce easing, layout animation, image hover transforms)
- Copy (em-dash overuse, buzzwords, theatre framing, aphoristic cadence)
- Imagery (stock photos, placeholder images)
- General Quality (contrast, heading levels, line height)

## Installation

Copy the `website-ai-slop-finder/` folder into your Claude skills directory.

## Usage

In Claude Code or Cowork, trigger with any of:
- "Audit this site for AI slop: [URL]"
- "Check [URL] for AI design clichés"
- "Is [URL] AI-generated? Give me a fix report"
- "Find the slop on [URL] and give me a checklist for my agent"

## Structure

```
website-ai-slop-finder/
├── SKILL.md                    # Main skill instructions
├── references/
│   └── slop-patterns.md        # Full 46+ pattern catalog with detection instructions
└── evals/
    └── evals.json              # Test cases for skill evaluation
```

## Evaluating the skill

Test cases are in `evals/evals.json`. Run against a well-designed site (Stripe, Linear) and
an AI-generated site to verify the skill scores them differently. See
[agentskills.io/skill-creation/evaluating-skills](https://agentskills.io/skill-creation/evaluating-skills)
for the full eval workflow.
