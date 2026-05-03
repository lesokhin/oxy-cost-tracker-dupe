# Analytical Framework

This project uses a five-step method for identifying durable competitive advantage through cost curve analysis. Every analysis task should map to one or more of these steps.

---

## Step 1 — Map the current business model as cost assumptions

Every business model bets that certain factors stay expensive, slow, scarce, or hard to coordinate. Make those bets explicit. Ask: what would have to get cheap, fast, or commoditized for this model to break — or for a superior configuration to emerge?

For Oxy this is documented in `framework/business-model.md`.

---

## Step 2 — Identify the relevant factor cost curves

For each business model, identify the five to ten factor costs that most determine its configuration. Track each with:
- Current cost or capability level
- Rate of improvement over the last three to five years (Wright's Law logic where applicable)
- The threshold at which the business model or a competitor's would materially change

Oxy's eight tracked factors are in `factors/`. Each factor file follows the schema in `factors/_template.md`.

---

## Step 3 — Detect threshold crossings, not just trends

A declining cost curve matters less than recognizing when it crosses a threshold that changes unit economics. Watch for:
- Startups in the space shifting from technical to commercial focus
- Incumbents acquiring instead of building
- Key input prices crossing psychologically or economically significant levels
- Previously specialized capabilities becoming commodity APIs or services

Tracked thresholds with current status are in `framework/thresholds.md`.

---

## Step 4 — Generate new configurations

When a cost assumption breaks, ask what combination of assets, labor, and capital becomes newly viable. This is a creative and judgment-driven step, not a data analysis step. Record candidate configurations in `framework/thresholds.md` under the relevant threshold.

---

## Step 5 — Stress-test the configuration

For each candidate configuration ask:
- What does this depend on being true?
- Which of those dependencies are solid and which are fragile?
- What is the incumbent response and can they replicate this configuration given their existing cost structure and incentives?

---

## Wright's Law quick reference

Cost per unit falls by a fixed percentage (the **learning rate**) every time cumulative production doubles.

`C(n) = C(1) × n^(-b)` where `b = log(1 - learning_rate) / log(2)`

Benchmarks relevant to Oxy:
| Technology | Learning rate | Source |
|---|---|---|
| Solar PV (LCOE) | 24% | PMC/NREL 2022 |
| Li-ion batteries | ~18% | BNEF |
| DAC liquid solvent (estimate) | 10–15% | BCG, Belfer Center |
| DAC solid sorbent (Climeworks estimate) | 10–12% | Climeworks / BCG |
| Nuclear / large industrial | 0–5% | Historical |
| Permian drilling (D&C cost) | Maturing — ~8–10% in active phase | Enverus, operator filings |

DAC learning rate is the most analytically uncertain number in this project. The second plant capital cost is the first real data point. Record it immediately when available.

---

## Separation of data and judgment

Data tasks: updating factor files with reported actuals, recalculating trend rates, checking threshold proximity.

Judgment tasks: assessing whether a threshold crossing represents a genuine configuration change or a temporary fluctuation, identifying new configurations, stress-testing incumbents.

Always label which type of task you are performing. Never embed judgment conclusions inside data tables.
