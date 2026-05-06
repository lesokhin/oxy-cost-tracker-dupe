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

**Quantify before configuring.** When a threshold is approaching, run or update the relevant simulation before generating a new configuration. The `simulations/` directory contains nine rerunnable models that measure value at risk, competitive window NPV, FCF floors, gap periods, and learning-curve self-healing timelines. A simulation finding ("$1.05B peak value at risk for a 2030 45Q elimination") is more useful than a qualitative proximity assessment alone, and it anchors the operating model urgency calculation.

---

## Step 4 — Generate new configurations

When a cost assumption breaks, ask what combination of assets, labor, and capital becomes newly viable. This is a creative and judgment-driven step, not a data analysis step. Record candidate configurations in `configurations/` (one file per configuration using `configurations/_template.md`); update the index in `configurations/README.md` and the configuration implications section in `framework/thresholds.md`.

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
| Technology | Learning rate | Notes | Source |
|---|---|---|---|
| Solar PV (LCOE) | 24% long-run; currently stalled | AD/CVD and Section 232 tariffs reversed US cost curve 2024–2026; $30/MWh threshold pushed to ~2032–2035+ | NREL, Lazard, Wood Mackenzie |
| Li-ion batteries | ~18% | Consistent; EV demand driving continuous doublings | BNEF |
| DAC liquid solvent | **15% base case / 30% upside** | No empirical data yet — Plant 2 FID is first real measurement; simulations use 15% (base) and 30% (upside) scenarios; gap between scenarios is ~8 years to $200/tonne | BCG, Belfer Center; project scenarios |
| DAC solid sorbent (Climeworks) | 10–12% | Separate technology curve; do not combine with Oxy/CE liquid solvent series | Climeworks / BCG |
| Nuclear / large industrial | 0–5% | Bespoke engineering; minimal learning between units | Historical |
| Permian drilling (D&C cost) | **~13–16% YoY currently** (was 8–10% structural rate) | Automation tailwind (route-less operations, autonomous lift, pad scaling) is accelerating above long-run structural rate; will revert toward 8–10% as automation matures | Enverus; Oxy earnings Q4 2025, Q1 2026 |

DAC learning rate is the most analytically uncertain number in this project. The Plant 2 FID capex announcement is the first real data point for the liquid-solvent curve — record it immediately and cascade through `factors/dac-capture-cost.md`, `framework/thresholds.md`, and all simulations. The difference between 15% and 30% LR is the difference between DAC becoming cost-competitive in ~2042 vs. ~2034 (Simulation 2).

---

## Separation of data and judgment

Data tasks: updating factor files with reported actuals, recalculating trend rates, checking threshold proximity.

Judgment tasks: assessing whether a threshold crossing represents a genuine configuration change or a temporary fluctuation, identifying new configurations, stress-testing incumbents.

Always label which type of task you are performing. Never embed judgment conclusions inside data tables.
