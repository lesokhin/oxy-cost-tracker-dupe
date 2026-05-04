# /generate-executive-briefing

Generate a MARP presentation for Oxy executives connecting the business operating model to the IT operating model. Run this after `/explore-configurations all` so configuration files reflect the latest threshold data.

## Prerequisites
- `/weekly-scan` has been run recently (factor files are current)
- `/explore-configurations all` has been run (configuration files are current)
- MARP CLI is installed: `npm install -g @marp-team/marp-cli`

## Steps

1. Read `framework/business-model.md`
   Extract: two-engine structure, core cost assumptions per engine, capital structure constraint

2. Read `framework/thresholds.md`
   Extract: full threshold table with current values and proximity status
   Extract: operating model readiness summary — identify which configurations are flagged "Start now" and which can wait

3. For each file in `configurations/` (skip README.md and _template.md):
   Extract:
   - Trigger threshold and current proximity emoji
   - The new configuration in one sentence
   - The incumbent blindspot in one sentence
   - Whether judgment call classifies it as durable or defensive
   - Operating model delta: capabilities to build, lead times, critical path item, readiness gap assessment, start_transition_by date if present
   - IT delta: if `it_requires` frontmatter block exists, extract each IT change with its lead time and whether it is critical path; if frontmatter is absent, read the operating model delta section and infer IT implications from the capabilities listed

4. Read `operating-model/current/it-capabilities.yaml` and `operating-model/current/services.yaml` if they exist
   Extract: any service constraints that block configurations (e.g. `tenancy: single`, `external_api: false`)
   If these files do not exist yet, infer IT constraints from the configuration operating model delta sections

5. Synthesize the narrative spine before writing any slides:
   - Oxy is making explicit cost bets, not just running a business
   - Each bet has a quantifiable threshold
   - Three thresholds are within 24 months and require operating model transitions that must start now
   - The IT layer is where the competitive moat lives for two of the five configurations
   - Three decisions need to be made now; two can wait
   Do not proceed to slide writing until this spine is clear

6. Write the MARP presentation to `presentations/oxy-executive-briefing.md` following the slide structure and rules below

7. After writing, print the two marp CLI commands (HTML and PDF) the user should run

## Slide structure (18–22 slides, excluding appendix)

1.  Title — project name, date, audience
2.  The core argument — four lines maximum, no bullets, states the conclusion upfront
3.  Oxy's two engines and their cost bets — table: engine / bet / current value / threshold / proximity
4.  How a cost bet becomes a threshold becomes a configuration — simple ASCII flow diagram
5.  Threshold status today — full table with proximity emojis and plain-English consequence column
6.  The three transitions that must start now — overview slide, one line per transition
7.  Configuration: LOE floor / Nexus licensing — what it is, why durable, revenue figure
8.  Operating model + IT: Nexus productization — capability table, critical path, the architectural decision deadline
9.  Configuration: Solar + datacenter colocation — what it is, why durable, revenue model
10. Operating model + IT: Class VI permitting and thermal integration — critical path, 2026 action required
11. Configuration: 45Q cut / EOR pivot — what it is, why it is a contingency not a strategy
12. Operating model: contract review — the 60-day task, why it must happen before a cut not after
13. The two configurations that can wait — Plant 2 learning rate and industrial CO2 supplier on one slide each or combined
14. Business model ↔ IT operating model connection — the core argument that for Oxy these are not separate concerns
15. The three decisions — table: decision / deadline / owner / consequence of deferral
16. What happens if these decisions are deferred — cost of inaction, specific and quantified where possible
17. How this project tracks these bets going forward — the tracking system in two sentences
18. Appendix: full threshold registry

## Formatting rules

THEME AND LAYOUT
- Use MARP theme: `gaia` with `class: invert` on most slides
- Accent color: `#E8A020` (Oxy amber) for headings and table headers
- Font size: 20px body, 36px H1, 28px H2
- Paginate: true

CONTENT RULES — strictly enforced
- Budget content by RENDERED LINE COUNT, not sentence or paragraph count.
  MARP gaia/invert at 1280×720 provides ~18 visual lines of body space at 20px.
  Full-width slides: ~90 characters per visual line.
  Two-column slides: ~40 characters per visual line per column — text wraps twice as fast.
  Count rendered lines before writing. Every line over 18 will be cut off.
- Hard limit: 4 paragraphs per slide body on text-only slides. Each paragraph max 2 sentences.
- Table slides with intro text: maximum 1 sentence of intro (≤90 chars). No post-table footer text —
  move any concluding point into the slide heading or a follow-on slide.
- Two-column slides: maximum 5 short sentences per column (each ≤60 chars before natural wrap).
  If a column needs more, split the slide.
- No bullet points anywhere in the deck — use short declarative sentences, tables, or two-column layouts
- Every slide heading states the point, not the topic
  ✓ "Three transitions must start now"
  ✗ "Operating Model Overview"
- Every number must be the actual figure, not a range, where precision is available
  ✓ "$8.11/BOE current, $7.00 threshold"
  ✗ "LOE is approaching its floor"
- Configurations flagged "Start now" get ⚠ in their slide heading
- IT slides must explicitly name the business bet they enable or protect — first sentence of every IT slide connects to the business consequence
- Use tables for: threshold registry, capability build plans, decision summary
- Use two-column layout (CSS grid) for: urgency overview slide, before/after comparisons
- Use ASCII diagram for: the cost bet → threshold → configuration flow

TONE
- Direct and specific — every claim names a number or a named entity
- No hedging language: avoid "may", "could potentially", "might consider"
- No consulting filler: avoid "leverage", "synergies", "well-positioned", "holistic"
- No slide that could apply to a company other than Oxy
- Executives will read this in 8 minutes — prioritize signal over completeness

## What not to include
- Technology descriptions without a named business consequence
- Any configuration analysis that isn't grounded in a specific threshold value
- Generic competitive advantage language
- Bullet lists

## MARP frontmatter to use

```yaml
---
marp: true
theme: gaia
class: invert
paginate: true
style: |
  section {
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 20px;
  }
  h1 { color: #E8A020; font-size: 36px; }
  h2 { color: #E8A020; font-size: 28px;
       border-bottom: 2px solid #E8A020;
       padding-bottom: 6px; }
  table { font-size: 16px; width: 100%; }
  th { background: #E8A020; color: #000; padding: 4px 10px; }
  td { padding: 4px 10px; }
  .cols { display: grid;
          grid-template-columns: 1fr 1fr;
          gap: 2rem;
          margin-top: 1rem; }
  .urgent::before { content: "⚠ "; color: #FF4444; }
  code { background: rgba(255,255,255,0.15);
         padding: 2px 6px; border-radius: 4px; }
---
```

## Output

Write to: `presentations/oxy-executive-briefing.md`

Then print exactly these two commands for the user to run:

```bash
# Generate HTML (shareable, self-contained, no dependencies)
marp presentations/oxy-executive-briefing.md --html --allow-local-files --output presentations/oxy-executive-briefing.html

# Generate PDF (for email or printing)
marp presentations/oxy-executive-briefing.md --pdf --allow-local-files --output presentations/oxy-executive-briefing.pdf
```
