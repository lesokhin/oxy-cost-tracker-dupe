# /generate-executive-briefing

Generate a MARP presentation for Oxy executives connecting cost factor trajectories,
simulation-quantified risks, business configurations, and operating model transition plans.

Run this after all three upstream commands have been run:
- `/weekly-scan` — factor files current
- `/explore-configurations all` — configuration files current
- `/plan-transition all` — transition plan files generated

## Prerequisites
- `/weekly-scan` run recently (factor files current)
- `/explore-configurations all` run (configuration files current)
- `/plan-transition all` run (plans in `operating-model/plans/` are current)
- MARP CLI installed: `npm install -g @marp-team/marp-cli`

---

## Steps

### 1. Read framework context
Read `framework/business-model.md`.
Extract: two-engine structure, core cost assumptions per engine, capital structure constraint.

Read `framework/thresholds.md`.
Extract: full threshold table with current values, proximity status.
Extract: operating model readiness summary — which configurations are flagged "Start now."

### 2. Read all factor files
Read each file in `factors/` (skip CLAUDE.md and README if present).
For each factor, extract:
- Current value (with date)
- Trend direction and rate of change (from `## Current trajectory`)
- Threshold proximity emoji and distance percentage
- The single most important trajectory insight (what changes this factor most)

Factors to read:
- `factors/dac-capture-cost.md`
- `factors/solar-lcoe.md`
- `factors/45q-policy.md`
- `factors/permian-loe.md`
- `factors/permian-well-costs.md`
- `factors/carbon-credit-pricing.md`
- `factors/oil-price.md`
- `factors/plant-2-capex.md`

### 3. Read all simulation result files
Read the `## Results` section of each `simulations/0*.md` file.
For each simulation, extract:
- The single most important quantified finding (one number + context)
- The decision or action that finding informs

Simulations to read (read only `## Results` and `## Key finding` sections for efficiency):
- `simulations/01_dual_failure.md` — upstream FCF dominance; 45Q moves breakeven by $0.4/bbl
- `simulations/02_learning_rate.md` — threshold crossing years by LR scenario
- `simulations/03_45q_sunset_race.md` — which LR scenarios beat the 2038 clock
- `simulations/04_demand_squeeze.md` — breakeven margin at current assumptions
- `simulations/05_energy_cost_trap.md` — minimum achievable cost even with cheap solar
- `simulations/06_capital_starvation.md` — WTI FCF floor for each LCV capex level
- `simulations/07_corsia_supply_gap.md` — DAC % of CORSIA demand; supply scarcity
- `simulations/08_loe_competitive_window.md` — NPV of Nexus window; monthly decay
- `simulations/09_45q_cut_timing.md` — peak value at risk; gap period by cut year and LR

### 4. Read each configuration file
For each file in `configurations/` (skip README.md and _template.md):
Extract:
- Trigger threshold and current proximity emoji
- The new configuration in one sentence
- The incumbent blindspot in one sentence
- Whether classified as durable or defensive
- `om_readiness` and `start_transition_by` from frontmatter (if present)
- `decision_gate` value — strategic gates require named leadership decisions
- `requires_capabilities`: each capability, its status, lead time, and critical_path flag
- `it_requires`: each IT item, its lead time, and critical_path flag

### 5. Read current operating model state
Read `operating-model/current/it-capabilities.yaml` and `operating-model/current/services.yaml`.
Extract: any service constraints that block configurations (`tenancy: single`, `external_api: false`).

### 6. Read operating model transition plans
For each file in `operating-model/plans/` matching `YYYY-MM-*.md` (skip README.md and portfolio-summary):
Extract:
- Readiness verdict (⚠ CRITICAL GAP / ⚠ SHOULD START NOW / ADEQUATE LEAD TIME / WAIT)
- Critical path statement (the chain and total months)
- The first action required (Month 0–1)
- The decision gate text (if applicable)

Also read `operating-model/plans/YYYY-MM-portfolio-summary.md` (most recent):
Extract: the single most important decision in the next 30 days.

### 7. Synthesize the narrative spine
Before writing any slides, state this spine explicitly (internal reasoning, not a slide):

**Thesis:** Oxy is running nine quantified cost bets simultaneously. Three have transition
deadlines inside the next 18 months. The operating model — specifically the IT layer —
is where two of those bets either win or are forfeited by inaction.

**Structure of the argument:**
1. The two-engine model has explicit cost thresholds, not vague targets
2. Nine simulations have now quantified: value at risk, competitive windows, FCF floors,
   and self-healing timelines for each threshold scenario
3. Factor data shows three thresholds are 🔴 Near or 🟡 Approaching with near-term timing
4. Operating model transition plans have assessed: six plans are generated, three require
   immediate action, one is critically past its start date
5. The single most consequential decision across the portfolio is the Nexus productization
   gate — because it is the only one where delay is irreversible

Do not proceed to slide writing until this spine is confirmed internally.

---

## Slide structure (20–24 slides + appendix)

### Slide 1: Title
Project name, date, "Confidential — Internal Use Only"
One-line subtitle: "Nine simulations. Six transition plans. Three decisions."

### Slide 2: The core argument
Four declarative sentences, no bullets, no hedging.
States conclusion first: which thresholds are active, what the IT layer determines,
what the stakes are for the three urgent decisions.
Do not write: "we recommend", "we should consider", "there may be opportunities."
Write: "The Nexus productization window closes October 2027. Every month of delay
costs $7M NPV. The decision has not been made."

### Slide 3: Two engines, eight cost bets
Table: Engine | Factor | Current value | Threshold | Proximity | Consequence if crossed
Include all 8 factors with their actual current values from Step 2.
The "Consequence if crossed" column states what changes for Oxy's business when that threshold is reached,
with the simulation number in parentheses (e.g. "Nexus window opens; closes Oct 2027 (Sim 08)").
Keep each consequence under 45 characters so it fits on one table line.

### Slide 4: From cost bet to action — the analytical chain
ASCII diagram showing the chain:
```
Factor (current value)
  → Threshold (specific number)
    → Simulation (quantifies value at risk)
      → Configuration (new operating model)
        → OM Transition Plan (critical path, months needed)
          → Decision (owner, deadline)
```
One sentence explaining why the chain matters: the IT operating model is not a support
concern — it is where two of six configurations either become executable or don't.

### Slide 5: Threshold status today
Full table: Factor | Current value | Threshold | Proximity | Consequence if crossed | OM Plan status
Use data from Step 2 (factor files) and Step 6 (plan verdicts).
Include proximity emojis. "OM Plan status" column uses: ⚠ CRITICAL GAP / ⚠ SHOULD START NOW / ADEQUATE LEAD TIME / WAIT / NOT YET GENERATED.
"Consequence if crossed" column: one short phrase per factor stating what changes when the threshold is reached.
Keep each consequence under 40 characters. Do not repeat the threshold value — state the business implication.

### Slide 6: Key simulation findings — the quantified risks
Table: Simulation | Key number | Decision it informs
Include the most decision-relevant finding from each simulation.
Focus on Sim 06, 07, 08, 09 (the four with the most direct action implications).
Label each number with source: "(Sim 08)" etc.

### Slide 7: The three transitions that must start now
Two-column layout. Left column: transition name, threshold, proximity, plan verdict.
Right column: single sentence on what happens if it starts late.
Configurations: loe-7 (CRITICAL GAP), 45q-cut (SHOULD START NOW), carbon-200 (SHOULD START NOW).
All three should have ⚠ in the slide heading.

### Slide 8: ⚠ LOE $7.85/BOE → Nexus licensing
What the configuration is (one sentence). Why it is durable vs. temporary.
Simulation 08 numbers: window closes [date], NPV if starting now [$M], NPV decay [$M/month].
The incumbent blindspot: OFS companies are not building for the operators — they are
selling to them, which is a different incentive structure.

### Slide 9: ⚠ IT: The Nexus architecture decision
First sentence: names the business bet this slide protects ("The $118M NPV depends on
a single architectural decision").
Two-column: Left = current state constraints (nexus-core-platform: tenancy single,
external_api false). Right = required state (multi-tenant-saas, versioned API).
Critical path from OM plan: [chain and total months].
Decision gate: what must be decided, by whom, and by when.
The cost of delay (from Sim 08): specific monthly NPV erosion figure.

### Slide 10: ⚠ Carbon credit risk → CORSIA pivot
Configuration in one sentence. Simulation 07 supply gap numbers.
STRATOS position: one of [N] CORSIA-eligible DAC projects; [X]% of annual mandatory demand.
Why mandated buyers are structurally different from voluntary buyers: one sentence.
OM plan verdict and first action required (Month 0–1 from carbon-200 plan).

### Slide 11: ⚠ 45Q at $180 → value at risk if cut
Simulation 09 peak value at risk figure ($ and cut scenario).
Gap period table (condensed — 4 cells: 2026 cut vs. 2030 cut, at 15% and 30% LR).
Why time reduces 45Q risk — but only if Plant 2 deploys: one sentence.
OM plan first action: contract review (2 months, due now).

### Slide 12: 45Q contingency: the triage playbook
45q-85 configuration in one sentence. Sim 09 gap periods for $85/tonne cut scenario.
Triage actions: reduce capacity to 20–30%, EOR-only, halt growth capex, 1PointFive minority stake.
OM plan verdict: playbook must be shelf-ready; decision threshold for invoking it.
The connection to upstream: Sim 01 finding — upstream FCF is the backstop during any gap period.

### Slide 13: Capital backstop: the WTI floor
Simulation 06: WTI → Discretionary FCF table (key cells only: $55, $70, $80).
Current WTI and where it sits relative to the funding thresholds.
Simulation 01 finding: 45Q variation shifts breakeven by only $0.4/bbl; WTI is 99.6% of the risk.
One sentence on OxyChem sale and its effect on the balance sheet buffer.

### Slide 14: Plant 2 FID: the learning rate pivot
Simulation 02/03: threshold crossing years by LR scenario (condensed table).
What Plant 2 capex resolves: the difference between a 15% LR and 30% LR is [N] years to $200/tonne.
Simulation 05: why energy cost alone cannot close the gap — minimum achievable cost floor.
OM plan status: WAIT — but activate immediately on FID.
One sentence on Jackson becoming CEO and what it means for FID timing.

### Slide 15: Configurations with adequate lead time
Solar-30 (datacenter colocation) and Plant2-30LR (gigascale buildout) — both on one slide or two.
For each: proximity, threshold crossing estimate, start_transition_by date, one sentence on critical path.
For each: include one "Miss window:" line — the consequence if the transition start date is not met.
What to watch: Section 232 solar tariff decision (late June 2026); Plant 2 FID announcement.
Use OM plan verdicts directly: ADEQUATE LEAD TIME and WAIT.

### Slide 16: Business model ↔ IT operating model
The core argument that for Oxy these are not separate concerns.
Two examples: (1) Nexus tenancy constraint blocks $118M revenue opportunity; (2) Class VI
permit timeline determines whether solar colocation is executable at all.
One sentence: the IT operating model is the rate-limiter, not the strategy.
Do not use generic "IT enables the business" language — name the specific constraint and revenue figure.

### Slide 17: The three decisions
Table: Decision | Deadline | Owner | Consequence of deferral (quantified where available from simulations)
Row 1: Nexus productization gate — June 2026 — CEO (Jackson) — window closes Oct 2027, $118M foregone
Row 2: 45Q offtake contract review — Immediate — LCV General Counsel — exposed at any legislative vote
Row 3: CORSIA BD function investment — Q3 2026 — LCV Commercial — miss 2028 first compliance deadline

### Slide 18: Cost of inaction
For each of the three decisions, one specific quantified consequence (from simulation results):
Nexus: Sim 08 — $7M NPV per month of delay; total loss if decision deferred 17 months = [$M].
45Q contracts: Sim 09 — [$ peak value at risk] exposed on unprotected contracts during 6-month window.
CORSIA BD: Sim 07 — STRATOS covers [X]% of CORSIA demand but is one of [N] eligible projects;
late entry = competing for contracted capacity rather than establishing it.

### Slide 19: How this project tracks these bets going forward
Two sentences describing the tracking system (weekly-scan → factor update → threshold reassessment → plan refresh).
The three watch events for the next 90 days: IRS June 10 safe harbor expiration, Section 232
solar tariff decision, Q2 2026 earnings for LOE trajectory and Plant 2 FID signal.
One sentence on what triggers a re-run of this briefing.

### Appendix A: Full threshold registry
Complete table from `framework/thresholds.md` — all 8 factors, current values, thresholds,
proximity, last assessed date, and notes.

### Appendix B: Simulation index
Table: Sim # | Title | Key finding | Source script
All 9 simulations with their one-line key finding and script name.

---

## Formatting rules

### THEME AND LAYOUT
- Use MARP theme: `gaia` with `class: invert` on most slides
- Accent color: `#E8A020` (Oxy amber) for headings and table headers
- Font size: 20px body, 36px H1, 28px H2
- Paginate: true

### CONTENT RULES — strictly enforced
- Budget content by RENDERED LINE COUNT, not sentence or paragraph count.
  MARP gaia/invert at 1280×720 provides ~18 visual lines of body space at 20px.
  Full-width slides: ~90 characters per visual line.
  Two-column slides: ~40 characters per visual line per column — text wraps twice as fast.
  Count rendered lines before writing. Every line over 18 will be cut off.
- Hard limit: 4 paragraphs per slide body on text-only slides. Each paragraph max 2 sentences.
- Table slides with intro text: maximum 1 sentence of intro (≤90 chars). No post-table footer
  text — move any concluding point into the slide heading or a follow-on slide.
- Two-column slides: maximum 5 short sentences per column (each ≤60 chars before natural wrap).
  If a column needs more, split the slide.
- No bullet points anywhere in the deck — use short declarative sentences, tables, or two-column layouts
- Every slide heading states the point, not the topic
  ✓ "Three transitions must start now"
  ✗ "Operating Model Overview"
- Every number must be the actual figure from factor files or simulation Results sections —
  never use a range when a specific number is available
  ✓ "$7.85/BOE current, $7.00 threshold" (from factors/permian-loe.md)
  ✓ "$118M NPV if starting now" (from simulations/08_loe_competitive_window.md Results)
  ✗ "LOE is approaching its floor"
  ✗ "significant NPV opportunity"
- All simulation figures must cite their source in parentheses: "(Sim 08)", "(Sim 09)", etc.
- Configurations flagged "Start now" or "CRITICAL GAP" get ⚠ in their slide heading
- OM plan critical paths must quote the exact chain and months from the plan file, not paraphrase
- IT slides must name the business bet they protect — first sentence connects constraint to revenue
- Use tables for: threshold registry, capability build plans, decision summary, simulation index
- Use two-column layout (CSS grid) for: urgency overview slide, before/after comparisons, constraint → required-state pairs
- Use ASCII diagram for: the cost bet → simulation → configuration → plan → decision flow

### TONE
- Direct and specific — every claim names a number or a named entity
- No hedging language: avoid "may", "could potentially", "might consider"
- No consulting filler: avoid "leverage", "synergies", "well-positioned", "holistic"
- No slide that could apply to a company other than Oxy
- Executives will read this in 8 minutes — prioritize signal over completeness

---

## What not to include
- Technology descriptions without a named business consequence and dollar figure
- Any configuration analysis not grounded in a specific threshold value
- Generic competitive advantage language without a named mechanism
- Bullet lists
- Simulation methodology or script details — only findings and implications
- Factor data older than the most recent `## Data log` entry in each factor file

---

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

---

## Output

Write to: `presentations/oxy-executive-briefing-[Mon]-[DD]-[YYYY].md` using today's date.
Format: three-letter month capitalized, zero-padded day, four-digit year.
Example: `presentations/oxy-executive-briefing-May-06-2026.md`

Then print exactly these two commands for the user to run (substituting the actual dated filename):

```bash
# Generate HTML (shareable, self-contained, no dependencies)
marp presentations/oxy-executive-briefing-May-06-2026.md --html --allow-local-files --output presentations/oxy-executive-briefing-May-06-2026.html

# Generate PDF (for email or printing)
marp presentations/oxy-executive-briefing-May-06-2026.md --pdf --allow-local-files --output presentations/oxy-executive-briefing-May-06-2026.pdf
```
