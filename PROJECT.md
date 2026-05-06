# Oxy Cost Factor Tracker — Project Reference

*Complete description of the project, its analytical method, folder structure, and every file.*

---

## What this project is

This project systematically tracks the cost curves that determine whether Occidental Petroleum's business model holds together — and identifies the new business configurations that become viable as those costs cross specific thresholds.

The core thesis, drawn from the analytical framework in `framework/analytical-framework.md`, is this: **durable competitive advantage rarely comes from better insight or operational efficiency. It comes from recognizing when a cost curve has crossed a threshold that makes a new combination of assets, labor, and capital viable — before competitors recognize it.**

Oxy is an unusual subject for this analysis because it is running two structurally different business models simultaneously:

- **Engine 1 — Permian upstream oil and gas:** A mature, capital-intensive extraction business whose economics depend on drilling efficiency, lifting costs, and oil price.
- **Engine 2 — Low Carbon Ventures (1PointFive):** A nascent direct air capture and carbon management business whose economics depend on DAC cost curves, policy credits, and corporate carbon markets.

The two engines share physical infrastructure (CO2 pipelines, Permian geology, surface acreage) in ways that create both competitive advantage and mutual dependency. Engine 1 cash generation currently funds Engine 2 buildout. If oil prices fall at the same time DAC costs remain high and policy credits are cut, both engines are stressed simultaneously.

This project tracks eight specific cost factors across both engines, monitors eleven threshold values that would change Oxy's strategic options, maintains eight candidate new business configurations that become viable as those thresholds are crossed, runs nine quantitative simulations that measure value at risk and operational impact at each threshold, and generates dated operating model transition plans for configurations that require near-term action. Claude Code runs periodic research scans to update the data, reassess threshold proximity, and revise configurations when the underlying economics change.

---

## The analytical method (five steps)

The project follows a structured five-step method documented in full in `framework/analytical-framework.md`. Every task maps to one of these steps.

**Step 1 — Map cost assumptions.** Every business model bets that certain factors stay expensive, slow, or scarce. Make those bets explicit. Oxy's are documented in `framework/business-model.md`.

**Step 2 — Track factor cost curves.** For each relevant factor: current level, rate of change, and the threshold at which the business model would materially change. Eight factors are tracked in the `factors/` directory.

**Step 3 — Detect threshold crossings.** A declining cost curve matters less than recognizing when it crosses a specific level that changes unit economics. Eleven thresholds are monitored in `framework/thresholds.md`.

**Step 4 — Generate new configurations.** When a cost assumption breaks, ask what new combination of assets, labor, and capital becomes viable. Eight pre-seeded configurations live in `configurations/`. Claude Code generates new ones when thresholds are crossed.

**Step 5 — Stress-test configurations.** For each configuration: what does it require to be true, what is the incumbent response, and what breaks it even after the threshold is crossed. Every configuration file includes these sections explicitly.

---

## Folder structure

```
oxy-cost-tracker/
│
├── CLAUDE.md                          ← Claude Code reads this at every session start
├── PROJECT.md                         ← This file. Human reference; not used by Claude Code
│
├── framework/                         ← The analytical foundation. Read before any analysis task.
│   ├── analytical-framework.md        ← The five-step method and Wright's Law reference
│   ├── business-model.md              ← Oxy's two engines and their cost assumptions (Step 1)
│   └── thresholds.md                  ← All tracked thresholds with current proximity status
│
├── factors/                           ← One file per tracked cost factor
│   ├── CLAUDE.md                      ← Factor update protocol, data entry format, critical distinctions
│   ├── _template.md                   ← Template for adding new factors
│   ├── dac-capture-cost.md            ← DAC cost per tonne: the central bet in Oxy's LCV thesis
│   ├── 45q-policy.md                  ← 45Q tax credit value and legislative risk
│   ├── solar-lcoe.md                  ← Solar energy cost: the physical floor on DAC economics
│   ├── permian-loe.md                 ← Lease operating expense: upstream cash machine efficiency
│   ├── permian-well-costs.md          ← Drilling and completion cost: capital efficiency of growth
│   ├── carbon-credit-pricing.md       ← Corporate carbon credit pricing: LCV revenue variable
│   ├── oil-price.md                   ← WTI vs. Oxy breakeven: upstream FCF driver
│   └── plant-2-capex.md               ← Plant 2 capital cost: the most important pending data point
│
├── configurations/                    ← Candidate new business configurations (Step 4)
│   ├── README.md                      ← Index of all configurations and their trigger thresholds
│   ├── _template.md                   ← Template for adding new configurations
│   ├── dac-200-industrial-co2-supplier.md
│   ├── dac-150-policy-independent-scaler.md
│   ├── solar-30-datacenter-colocation.md
│   ├── plant2-30lr-gigascale-buildout.md
│   ├── 45q-cut-eor-pivot.md
│   ├── 45q-85-lcv-triage-and-option-preservation.md
│   ├── carbon-200-compliance-market-pivot.md
│   └── loe-7-autonomous-operator.md
│
├── simulations/                       ← Quantitative risk and opportunity models
│   ├── utils.py                       ← Shared utilities: save(), footnote(), color constants
│   ├── 01_dual_failure.py / .md       ← Upstream FCF + LCV simultaneous stress test
│   ├── 02_learning_rate.py / .md      ← DAC cost threshold crossing years by LR scenario
│   ├── 03_45q_sunset_race.py / .md    ← Learning curve vs. 45Q expiry clock race
│   ├── 04_demand_squeeze.py / .md     ← 45Q cut + carbon credit decline combined impact
│   ├── 05_energy_cost_trap.py / .md   ← Solar floor: minimum achievable DAC cost
│   ├── 06_capital_starvation.py / .md ← WTI FCF floor for each LCV capex level
│   ├── 07_corsia_supply_gap.py / .md  ← DAC vs. CORSIA mandatory demand; supply scarcity
│   ├── 08_loe_competitive_window.py / .md ← Nexus productization NPV and decision window
│   └── 09_45q_cut_timing.py / .md     ← 45Q cut value at risk and learning-curve self-healing
│
├── presentations/                     ← MARP executive presentations (generated by Claude Code)
│   └── README.md                      ← How to generate and render presentations
│
├── scripts/
│   └── md-to-pptx.js                  ← Converts MARP .md to editable .pptx (node script)
│
├── operating-model/                   ← Operating Model as Code
│   ├── README.md                      ← Concept, traceability chain, update protocol
│   ├── current/                       ← Current state declarations
│   │   ├── capabilities.yaml          ← Business capabilities with measurable attributes
│   │   ├── assets.yaml                ← Physical assets, IP, and structural moats
│   │   ├── it-capabilities.yaml       ← IT capabilities linked to business capabilities
│   │   ├── services.yaml              ← Core IT services and their constraints
│   │   └── infrastructure.yaml        ← Thin layer; references IaC repos
│   ├── schema/
│   │   └── it-capability.schema.yaml  ← Schema reference for all YAML files
│   └── plans/                         ← Generated transition plans with index
│       └── README.md                  ← Convention, index of generated plans, and key constraints
│
├── research/
│   └── sources.md                     ← Primary sources and search queries for each factor
│
├── updates/                           ← Dated research logs written by Claude Code
│   └── README.md                      ← Convention and index for update logs
│
└── .claude/
    └── commands/                      ← Slash commands: type /name in Claude Code to invoke
        ├── weekly-scan.md             ← Full sweep of all eight factors
        ├── update-factor.md           ← Update a single named factor
        ├── check-thresholds.md        ← Print current threshold status table (no new research)
        ├── explore-configurations.md  ← Generate or review configurations for a threshold
        ├── plan-transition.md         ← Compute OM diff and write transition plan
        ├── generate-executive-briefing.md  ← Generate MARP executive presentation
        └── generate-pptx.md           ← Convert MARP .md to editable .pptx
```

---

## Every file, explained

### Root

**`CLAUDE.md`**
The only file Claude Code loads in every session regardless of what task is being performed. Kept deliberately short. Contains: project purpose in two sentences, the complete file map (including `simulations/`), four universal conventions (cite sources, append don't overwrite, label projections, don't add factors without updating thresholds), a seven-step checklist defining what "done" looks like for any research task (ending with: if `om_readiness` should change, run `/plan-transition`), and a short list of what to avoid. Everything task-specific lives in subdirectory files rather than here, to keep this file scannable.

**`PROJECT.md`**
This file. A human-readable reference covering the full project. Not used by Claude Code during sessions — it is too long and too general to include in every context window. Read this when setting up the project, onboarding someone new, or reviewing the project's scope.

---

### `framework/`

**`analytical-framework.md`**
Documents the five-step method in full, with Wright's Law explained and a benchmark table of learning rates for technologies relevant to Oxy (solar at 24%, DAC liquid solvent at 10–15%, Permian drilling at 8–10%). Claude Code reads this when making judgment calls about what a new data point means, how to classify a threshold crossing, or whether something qualifies as a genuine configuration change versus an efficiency gain. The distinction between data tasks and judgment tasks is stated explicitly here.

**`business-model.md`**
The Step 1 output. Documents Oxy's two-engine structure after the OxyChem sale, with precise description of the assets, capital structure, and — critically — the implicit cost assumptions embedded in each engine. The upstream engine's assumptions (lifting costs stay low, oil stays above $50, drilling efficiency keeps improving) and the LCV engine's assumptions (DAC costs fall via learning curve, 45Q survives, corporate carbon demand holds) are stated as explicit bets, not background facts. The structural entanglement between the two engines is mapped in a table. This file does not change unless Oxy's business model changes materially.

**`thresholds.md`**
The single source of truth for which threshold values matter and what their current proximity status is. Contains two tables: the active threshold registry (eleven rows, one per threshold, with current value, threshold value, proximity emoji, last assessed date, and notes) and a crossed thresholds section (empty as of May 2026). Below the tables, a detailed section describes the configuration implications of each threshold — what specifically changes about Oxy's strategic options when each level is crossed. Also contains the operating model readiness summary table — for each configuration with proximity 🟡 or closer, it lists the OM readiness status, lead time required, whether to start now, and a link to the generated transition plan. Claude Code updates the proximity column whenever a factor file receives new data that changes the proximity status.

---

### `factors/`

**`CLAUDE.md`** (inside `factors/`)
Loaded by Claude Code only when working in the `factors/` directory. Contains the update protocol (six ordered steps), the data entry format with the required source/date/unit/type fields, and the critical distinctions that must be maintained: Climeworks (solid sorbent) vs. Oxy/Carbon Engineering (liquid solvent) cost data are separate series and must never be combined; LOE (operating cost, $/BOE) and D&C cost (capital cost, $/well) are different metrics tracked in different files; actuals, estimates, and projections must be labeled and never mixed in trend calculations; and carbon credit pricing has three distinct components (45Q credit, VCM bilateral contract price, spot/registry listed price) that must not be conflated.

**`_template.md`**
The schema every factor file follows. Contains: why this factor matters for Oxy, threshold value and meaning, current trajectory with learning rate if applicable, threshold proximity with emoji, a data log table, notes and caveats, and related factors. Using the template when adding a new factor ensures Claude Code can traverse all factor files with predictable field names.

**`dac-capture-cost.md`**
The most important factor file. Tracks the cost per tonne of CO2 captured by Oxy's liquid-solvent DAC technology (Carbon Engineering / Holocene). Two subsections: Oxy/CE (liquid solvent) and Climeworks (solid sorbent, reference only). The Oxy series has only one real data point — STRATOS at approximately $400–500/tonne — because no commercial-scale liquid-solvent plant existed before STRATOS. The learning rate (10–15% per doubling of cumulative capacity, per BCG and Belfer Center) is therefore an estimate from academic literature and Climeworks' experience, not a measured Oxy figure. This file contains a note that Plant 2 capex (tracked separately in `plant-2-capex.md`) will provide the first real learning rate data point and should trigger an immediate update to all cost projections in this file.

**`45q-policy.md`**
Tracks the 45Q tax credit value for DAC projects under current US law, its legislative history, and the range of proposals that would reduce it. Two thresholds: $130/tonne (forces reliance on corporate carbon market) and $85/tonne (model structurally loss-making at STRATOS costs). Contains a scenario table showing the impact on STRATOS unit economics at each credit level. Treats 45Q as politically variable rather than a declining cost curve — the analytical tool is scenario analysis, not Wright's Law. IRS Notice 2026-1 safe harbor (June 10, 2026) is the next key inflection date.

**`solar-lcoe.md`**
Tracks utility-scale solar LCOE in the US. Relevant to Oxy because STRATOS runs on a dedicated 145MW solar installation and future DAC plants will be similarly solar-powered. The key insight noted in this file: STRATOS's energy cost is locked at 2025 solar economics for its operating life; only plants built after solar reaches $30/MWh will benefit from cheaper energy. The file therefore tracks both current solar LCOE and its directional trajectory, with a note to watch for when plants 3+ are being designed. Threshold crossing estimate revised to ~2032–2035+ due to AD/CVD tariff impacts on imported solar cells.

**`permian-loe.md`**
Tracks Oxy's reported Lease Operating Expense per barrel of oil equivalent for US onshore production. Contains a detailed breakdown of the six components of the "ruthless operations" automation program that drive LOE reduction: route-less field operations, Nexus exception-based surveillance, autonomous artificial lift optimization, predictive maintenance, automated drilling, and pad scale-up. Each component has an estimated LOE contribution. The threshold ($7.00/BOE) represents the automation floor — the point where further improvement requires new technology rather than continued rollout of existing methods. Q1 2026 actual: $7.85/BOE (12% above floor; floor expected Q3–Q4 2026).

**`permian-well-costs.md`**
Tracks drilling and completion cost per well in the Permian Basin. This is capital cost (what Oxy spends to add new production), not operating cost — it belongs in a separate file from LOE. The 13% year-over-year reduction in 2024–2025 is partly technology (automated rigs, longer laterals) and partly service cost deflation. No single threshold — this is a continuous efficiency driver. The file notes to track $/lateral foot as the efficiency-normalized metric since lateral lengths are increasing.

**`carbon-credit-pricing.md`**
Tracks the market price of DAC-quality carbon removal credits. Three distinct revenue streams are kept separate: the 45Q government credit (in `45q-policy.md`, not here), voluntary carbon market bilateral contract prices for DAC credits, and publicly announced offtake deal volumes. The key data challenge noted in this file: Oxy does not disclose per-tonne prices in bilateral agreements, so the $250–350/tonne range is analyst estimate. Microsoft's April 2026 pause is the key recent development — Microsoft was estimated to represent 80–90% of high-durability CDR volume.

**`oil-price.md`**
Tracks WTI crude price against Oxy's breakeven structure. Two thresholds: $50/bbl (upstream FCF compresses below LCV funding requirement) and $40/bbl (at or below Permian operating breakeven). This is the most exogenous factor in the project — it is driven by OPEC+ decisions, global demand, and US production growth, none of which Oxy controls. Q1 2026 average: $71.93/bbl. May 6 close: $95.08/bbl (Iran deal framework announced). The file notes to track the 12-month strip price (relevant for capital planning) separately from the spot price.

**`plant-2-capex.md`**
Tracks the capital cost of Oxy's second commercial-scale DAC plant (South Texas DAC Hub at King Ranch) relative to STRATOS ($1.3B for 500,000 t/yr nameplate). This file is unique in that its primary data point does not yet exist — FID has not been announced. The file contains the exact formula for calculating the implied learning rate from whatever capex is announced, and explicit instructions to cascade that update through `dac-capture-cost.md` and `framework/thresholds.md` immediately. This is the single most important pending data point in the entire project: it is the first real-world measurement of the liquid-solvent DAC learning curve. DOE $500M grant restored April 2026; Richard Jackson (current LCV head) becomes CEO June 2026.

---

### `configurations/`

**`README.md`**
Index of all configuration files with their trigger threshold, a one-sentence summary, and status (Draft / Active / Superseded). When Claude Code creates a new configuration file, it updates this index.

**`_template.md`**
The schema every configuration file follows. Contains: trigger threshold and current proximity, the cost assumption that breaks, description of the new configuration with subsections for assets/labor/capital/revenue model, why it wasn't viable before, the incumbent blindspot, a dependency table with solid/fragile labels, the incumbent response, a stress test, an explicit judgment call section labeled as not data analysis, and an **operating model delta** section. The operating model delta specifies: what capabilities Oxy needs to build or acquire (with a table of lead times and current status), what existing capabilities need to change or redeploy, the minimum lead time before the threshold, operating model readiness status, the critical path item, and a readiness gap assessment comparing lead time required against time remaining before the threshold is crossed.

**`dac-200-industrial-co2-supplier.md`**
Triggered by DAC cost falling below $200/tonne. Configuration: Oxy treats captured CO2 as a merchant commodity sold to industrial buyers (food and beverage, greenhouse agriculture, concrete curing, chemical feedstocks) rather than sequestered for credit revenue. The moat is the 1,600-mile CO2 pipeline network. Operating model delta: industrial CO2 sales function, liquefaction infrastructure at pipeline termini (18–24 month critical path), and industrial buyer qualification process. Transition should start ~2029 given the threshold is ~2032–2037. Currently: 🟢 Far from trigger.

**`dac-150-policy-independent-scaler.md`**
Triggered by DAC cost falling below $150/tonne. Configuration: at $150/tonne capture cost with $180/tonne 45Q, Oxy earns a margin on sequestration alone — no corporate offtake required. Pure sequestration becomes a self-financing industrial operation. Unlocks gigascale deployment without VCM dependency. Currently: 🟢 Far — requires 6+ capacity doublings at base 15% LR.

**`solar-30-datacenter-colocation.md`**
Triggered by solar LCOE falling below $30/MWh. Configuration: Oxy co-locates DAC plants with hyperscaler data center campuses, offering a bundled power and carbon removal contract. Operating model delta: hyperscaler enterprise sales function, Class VI permitting in non-Permian geographies (24–36 month critical path, must start 2028–2029), thermal integration engineering. Threshold timeline revised to ~2032–2035+ due to tariff-driven cost reversals. Currently: 🟡 Approaching (~$60/MWh today). Plan generated: `operating-model/plans/2026-05-solar-30-datacenter-colocation.md`.

**`plant2-30lr-gigascale-buildout.md`**
Triggered if Plant 2 capex implies a learning rate above 30% per capacity doubling. Configuration: Oxy restructures 1PointFive as a technology licensor and EPC contractor for subsequent plants. Operating model delta: IP licensing framework, EPC management capability, multi-tenant O&M model (12–18 months post-FID). Correct posture is to wait for FID data before starting the operating model build. Currently: ⚫ No data — FID pending. Plan generated: `operating-model/plans/2026-05-plant2-30lr-gigascale-buildout.md`.

**`45q-cut-eor-pivot.md`**
Triggered if 45Q credit drops below $130/tonne. Configuration: Oxy redirects captured CO2 to EOR rather than pure sequestration, using the EOR CO2 value to replace lost credit revenue. Operating model delta: CO2 flow routing optimization system (6–9 months) and offtake contract review (2 months — the critical path item that should already be underway). The fastest-executing configuration; physical infrastructure is already in place. Currently: 🟡 Approaching. Plan generated: `operating-model/plans/2026-05-45q-cut-eor-pivot.md`.

**`45q-85-lcv-triage-and-option-preservation.md`**
Triggered if 45Q credit drops below $85/tonne. Defensive configuration: STRATOS is structurally loss-making at current capture costs at this level. Triage actions: reduce STRATOS to 20–30% capacity (EOR-only operations), halt growth capex, pursue 1PointFive minority stake sale to ring-fence the option. The key analytical point: this is a contingency plan, not a strategy — the playbook must be shelf-ready before the threshold is crossed, not written after. Currently: 🟡 Approaching (step-change legislative risk). Plan generated: `operating-model/plans/2026-05-45q-85-lcv-triage-and-option-preservation.md`.

**`carbon-200-compliance-market-pivot.md`**
Triggered when VCM bilateral carbon credit pricing falls below $200/tonne. Configuration: Oxy restructures 1PointFive's commercial model around mandated compliance buyers (CORSIA aviation, Article 6.4 sovereign purchasers) rather than voluntary ESG buyers. The key distinction: compliance buyers have legal obligations and cannot defer purchases the way Microsoft deferred in April 2026. CORSIA supply gap analysis (Simulation 7) shows STRATOS is one of two CORSIA-eligible DAC projects globally against 146–236M tonnes of mandatory demand — effectively a monopoly within the DAC compliance segment. Currently: 🟡 Approaching (Microsoft pause active; VCM at $250–350/tonne). Plan generated: `operating-model/plans/2026-05-carbon-200-compliance-market-pivot.md`.

**`loe-7-autonomous-operator.md`**
Triggered when Oxy's Permian LOE reaches $7/BOE. Configuration: Oxy commercializes the Nexus platform as a software-plus-services product licensed to other Permian operators. Operating model delta: Nexus productization for external sale (18–24 month critical path), customer success function, multi-tenant data isolation architecture — both blocked by `nexus-core-platform` with `tenancy: single` and `external_api: false` in `services.yaml`. **Critical gap: LOE floor arrives Q3–Q4 2026 (~3–5 months); 18-month critical path already exceeds the ~17-month competitive window from May 2026.** Currently: 🔴 Near ($7.85/BOE Q1 2026, 12% above floor). Plan generated: `operating-model/plans/2026-05-loe-7-autonomous-operator.md`.

---

### `simulations/`

Each simulation is a pair: a Python script that generates a chart (`simulations/NN_name.py`) and a companion markdown file (`simulations/NN_name.md`) that documents what the simulation tests, its variables, key parameters with sources, how to interpret the output, the quantified results, and update instructions when input data changes.

**`utils.py`**
Shared utilities imported by all simulation scripts. Provides `save()` (saves PNG to `simulations/` with consistent naming), `footnote()` (adds a source footnote to any figure), and color constants (GREEN, GREY, RED, BLUE, ORANGE, AMBER) used across all charts for visual consistency.

**`01_dual_failure` — Upstream FCF + LCV simultaneous stress test**
Two-panel chart: FCF heatmap (WTI × 45Q) and LCV P&L vs. 45Q. Key finding: upstream FCF dominates combined P&L by 99.6% at current values. The 45Q credit shifts the upstream FCF breakeven by only $0.4/bbl — WTI is the overwhelmingly dominant risk variable. Upstream FCF at $70/bbl is +$4.14B.

**`02_learning_rate` — DAC cost threshold crossing years by LR scenario**
Cost trajectories for four LR scenarios (0%, 7.7%, 15%, 30%) from STRATOS at $450/tonne. Key finding: at 15% LR (base case), $200/tonne is reached ~2042; at 30% LR (upside), ~2034. The gap between base and upside scenarios is 8 years — Plant 2 FID resolves which scenario applies.

**`03_45q_sunset_race` — Learning curve vs. 45Q expiry clock**
Asks whether the learning curve reduces costs to self-sustaining levels before 45Q expires in 2038. Key finding: only 30% LR crosses the $150/tonne self-financing threshold before 2038 (by ~2 years). Base 15% LR misses $200/tonne by ~4 years. The race is not won at base-case assumptions.

**`04_demand_squeeze` — 45Q cut + carbon credit decline combined**
P&L sensitivity when both 45Q and carbon credit decline simultaneously. Key finding: at current costs ($450/tonne), breakeven requires 45Q + carbon credit = $450/tonne. At $130/tonne 45Q + $300/tonne credit = $430 — already $20/tonne loss-making. Correlated-decline scenario per Simulation 9 is separate (45Q cut with carbon credit held fixed).

**`05_energy_cost_trap` — Solar floor: minimum achievable DAC cost**
Tests whether cheap solar can close the DAC cost gap on its own. Key finding: even with $30/MWh solar + Holocene's ~1,800 kWh/tonne target, energy cost falls to ~$54/tonne but total cost stays at ~$345/tonne (non-energy costs are fixed at ~$291/tonne). The $200/tonne threshold requires energy contribution to be negative — physically impossible. Energy cost is not the binding constraint on the long-run economic floor.

**`06_capital_starvation` — WTI FCF floor for LCV capex**
Discretionary FCF = (WTI − $52) × $230M − $830M dividend. Key finding: at $70/bbl, discretionary FCF is +$3.31B — all LCV capex levels are fundable. At $55/bbl, FCF is −$140M — no LCV option is fundable without external capital. The minimum WTI to fund base LCV capex ($400M) is $57.4/bbl.

**`07_corsia_supply_gap` — DAC vs. CORSIA mandatory demand**
Two-panel: timeline of DAC supply vs. CORSIA demand (dual y-axis, deliberately different scales) and log-scale bar comparison. Key finding: STRATOS + Plant 2 combined at nameplate covers only 4–6% of CORSIA annual mandatory-phase demand (15.9–25.7M t/yr). But because STRATOS is one of only two CORSIA-eligible DAC projects globally, it is the effective monopoly within the DAC compliance segment — 3,000× supply shortage against registered DAC credits as of May 2026.

**`08_loe_competitive_window` — Nexus productization NPV and window**
Gantt chart (productization period vs. exclusive revenue window) and NPV vs. decision delay curve. Key finding: competitive window closes at ~17 months of delay from May 2026 (October 2027). Base case NPV if starting now: ~$118M. NPV decay rate: ~$7M per month of delay. After the cliff, the product remains viable but enters a market with established competition (SLB/Halliburton/Baker Hughes).

**`09_45q_cut_timing` — 45Q cut value at risk and self-healing timeline**
Two-panel: value-at-risk heatmap (cut year × cut severity) and learning-curve self-healing gap period lines. Key findings: peak value at risk is ~$1.05B (cut to $0 in 2030, when capacity is at maximum but credit life remains). Gap period for a 2026 cut to $0: 8.3 years at 15% LR, 4.3 years at 30% LR. By 2033, even a complete elimination leaves only a 1.3-year gap at 15% LR — the learning curve is a meaningful hedge against legislative risk, but only if deployment continues.

---

### `research/`

**`sources.md`**
For each of the eight tracked factors: a table of primary sources with type, URL, and update cadence, followed by specific search queries Claude Code uses when running `/weekly-scan` or `/update-factor`. The source hierarchy is: primary sources (Oxy SEC filings, earnings calls, direct press releases) before secondary aggregators; specialist technical publications before mainstream financial press; government procurement data and academic preprints for technology cost data. Also includes a general Oxy monitoring section with quarterly checks regardless of specific factor updates.

---

### `updates/`

**`README.md`**
Documents the naming convention for update log files (`YYYY-MM-DD-[type].md`), the four types (weekly, earnings, event, threshold), what each type of log should contain, and an index table. The index starts with a single entry for project initialization and grows as Claude Code adds dated logs during research sessions. Threshold-crossing logs are the most detailed — they include a full analysis of the configuration implications, not just a note that the value changed.

---

### `.claude/commands/`

These are slash commands: instructions Claude Code executes when you type `/command-name` during a session. They do not run automatically — you invoke them explicitly.

**`weekly-scan.md`** — `/weekly-scan`
The primary recurring workflow. Checks all eight factor files, searches for new data on each using queries from `research/sources.md`, updates factor files where new data is found, notes "no update" where it isn't, recalculates threshold proximity, updates `framework/thresholds.md`, and writes a dated summary in `updates/`. Includes a special instruction: if Plant 2 FID is announced during any scan, this overrides everything else and triggers a cascade update through `plant-2-capex.md`, `dac-capture-cost.md`, and `framework/thresholds.md`.

**`update-factor.md`** — `/update-factor [factor-name]`
Updates a single named factor. Takes one argument: the factor file name without the `.md` extension (e.g., `/update-factor permian-loe`). Useful after Oxy quarterly earnings, when you know specific new data is available and don't need a full scan. Includes the same cascade logic as the weekly scan for the Plant 2 capex special case.

**`check-thresholds.md`** — `/check-thresholds`
Prints a status table of all eleven thresholds with current values, threshold values, proximity status, and last-assessed dates. Does no new research — reads from existing factor files only. Useful as a session opener to orient yourself, or after manually updating a factor to see the impact on the overall picture. Also flags any factor where the last-assessed date is more than 60 days ago.

**`explore-configurations.md`** — `/explore-configurations [threshold]`
Generates or reviews business configurations for a specific threshold, or runs across all thresholds if no argument is given. For each threshold: reads the configuration implications in `framework/thresholds.md`, reviews any existing configuration files, assesses whether they are current given the latest factor data, and asks whether any configurations are missing. For new configurations it generates, it uses `configurations/_template.md` and enforces the key analytical test: could a competitor replicate this within three years? Also assesses operating model readiness for each approaching threshold and flags where transitions should already be underway. Automatically triggered by the `weekly-scan` command when threshold proximity changes.

**`plan-transition.md`** — `/plan-transition [configuration-id]`
The core Operating Model as Code command. Reads current state from all `operating-model/current/` YAML files, reads target state from the specified configuration's YAML frontmatter, computes the structural diff (MUST BUILD / NEEDS COMPLETION / UNCHANGED), identifies the critical path, calculates the readiness verdict (comparing lead time to time-to-threshold), and writes a dated plan file to `operating-model/plans/`. Flags decision gates that require leadership authorization before execution. Run with `all` to generate plans for all approaching configurations and a portfolio-level summary of resource conflicts and parallel vs. sequential opportunities.

**`generate-executive-briefing.md`** — `/generate-executive-briefing`
Generates a MARP executive presentation from the full current state of the project: factor files (current values and trajectories), all nine simulation `## Results` sections (quantified risk figures), all eight configuration files (incumbment blindspots, OM readiness), current operating model YAML (blocking constraints), and all generated transition plans (readiness verdicts and critical paths). Synthesizes into a 20–24 slide deck with a narrative spine: Oxy's cost bets, quantified simulation findings, the three transitions requiring immediate action, and three named decisions with deadlines. Writes to `presentations/oxy-executive-briefing.md`. Run after `/explore-configurations all` and `/plan-transition all`. Requires MARP CLI: `npm install -g @marp-team/marp-cli`.

**`generate-pptx.md`** — `/generate-pptx`
Converts `presentations/oxy-executive-briefing.md` to an editable `.pptx` using the `scripts/md-to-pptx.js` Node.js script. All text, tables, and layout are native PowerPoint objects — fully selectable and editable. Designed for pasting into a corporate template using "Use Destination Theme" in PowerPoint. Requires pptxgenjs: `npm install -g pptxgenjs`.

---

### `operating-model/`

This directory implements Operating Model as Code — declarative specifications of current and target operating model state that make the diff between them computable.

**`README.md`**
Explains the IaC analogy, the directory structure, the traceability chain from business bet to infrastructure, the update protocol, and the key constraint fields (`tenancy: single`, `external_api: false`) in `services.yaml` that block specific configurations.

**`current/capabilities.yaml`**
Declares what Oxy can currently do at the business level, with measurable attributes (coverage percentages, LOE impact, production uplift). Each capability has a `status` (operational / partial / not-started), links to its supporting IT capability, and notes on deployment progress. Also declares capabilities not yet started that are required by configurations, making gaps explicit and computable.

**`current/assets.yaml`**
Declares Oxy's physical assets, IP, and structural moats with `replaceability` ratings and notes on which configurations depend on each asset. The PI historian dataset is declared here as a `competitive_moat: true` asset, linking it to the Nexus licensing configuration's durability argument.

**`current/it-capabilities.yaml`**
Declares what IT can currently deliver with measurable SLOs — latency, availability, model accuracy, sensor coverage. Each IT capability links upward to a business capability (`supports_business_capability`) and downward to services (`depends_on_services`). Also declares IT capabilities not yet built that are required by configurations, with lead times and critical path flags. The `class-vi-permits-non-permian` and `thermal-integration-engineering` capabilities here are what block the solar-30-datacenter-colocation configuration.

**`current/services.yaml`**
Declares core IT services with their key constraints. The most important entry is `nexus-core-platform` with `tenancy: single` and `external_api: false` — these two fields are what block the `loe-7-autonomous-operator` configuration from executing. When either field changes (Nexus is productized), update this file and re-run `/plan-transition loe-7`. Also documents the `federated-learning-pipeline` service as a not-yet-built option for protecting the PI historian training data when Nexus is opened to external customers.

**`current/infrastructure.yaml`**
Thin layer declaring infrastructure nodes and their constraints. The `field-edge-compute` node's `constraint: intermittent-connectivity` field is what determined the autonomous lift architecture — models run locally at edge when connectivity drops. The `non-permian-dac-site-infrastructure` entry is declared as not-started, making the gap for the solar-30 configuration explicit.

**`schema/it-capability.schema.yaml`**
Human-readable schema reference for all YAML files. Documents required and optional fields for each file type, status enumerations, and the specific field values (`tenancy: single`, `decision_gate: strategic`, `critical_path: true`) that trigger automated actions in the `/plan-transition` command.

**`plans/README.md`**
Documents the naming convention for plan files, the index of all generated transition plans (with link, configuration, generated date, and urgency verdict), what each plan contains, when to generate a plan, and the key constraint to track. Plans older than 6 months should be reviewed and regenerated if factor data has changed materially. As of May 2026, six individual plans plus one portfolio summary have been generated.

---

### `presentations/`

**`README.md`**
Documents how to generate and render presentations: the slash command to run in Claude Code, the MARP CLI commands for HTML and PDF output, the pptxgenjs command for editable .pptx, and the paste-into-corporate-template workflow. Prerequisites, file naming convention for versioning, and Chrome/Chromium requirements for PDF are all documented here.

Generated presentation files live here after Claude Code writes them. They are not committed to source control by default — add `presentations/*.html`, `presentations/*.pdf`, and `presentations/*.pptx` to `.gitignore` if using git. The MARP source `.md` file is committed so generation can be reproduced.

---

### `scripts/`

**`md-to-pptx.js`**
Node.js script that parses a MARP markdown file and produces an editable `.pptx` using pptxgenjs. Handles all slide types present in the executive briefing: title slides, content slides with plain text, table slides (native PowerPoint tables, not images), two-column slides, and code/ASCII blocks. Strips MARP-specific CSS directives, converts emoji proximity indicators to text labels, and preserves inline bold and italic. Output uses a plain navy/white/amber palette with no slide master, making it easy to apply a corporate template without style conflicts. Run directly with `node scripts/md-to-pptx.js <input.md>` or via the `/generate-pptx` slash command.

---

## How to use the project

**Initial setup**
```bash
# Create directories
mkdir -p oxy-cost-tracker/.claude/commands
mkdir -p oxy-cost-tracker/presentations
mkdir -p oxy-cost-tracker/scripts

# Install CLI tools (once)
npm install -g @marp-team/marp-cli   # for HTML and PDF rendering
npm install -g pptxgenjs             # for editable .pptx

cd oxy-cost-tracker
# Copy all files from the download into this structure
claude
```

**First session**
```
/check-thresholds
```
Orients you to where each factor stands without doing any research.

**Regular cadence**
```
/weekly-scan
```
Run this weekly or after any significant news event affecting Oxy, DAC, or Permian operations. Takes 10–20 minutes of Claude Code search time.

**After Oxy earnings (quarterly)**
```
/update-factor permian-loe
/update-factor oil-price
/update-factor permian-well-costs
```
Earnings calls are the most reliable source for LOE actuals, D&C cost guidance, and FCF breakeven confirmation. Run these specifically rather than a full scan to get clean, sourced updates from the primary filing.

**When Plant 2 FID is announced**
```
/update-factor plant-2-capex
```
This is the highest-priority event in the project. The command file includes instructions to cascade the learning rate calculation through the entire DAC cost analysis automatically.

**When exploring strategic options**
```
/explore-configurations all
```
or
```
/explore-configurations dac-200
```
Run this any time you want Claude Code to assess whether existing configurations are current and whether any new ones should be generated given the latest cost data.

**When generating or refreshing operating model transition plans**
```
/plan-transition loe-7
/plan-transition 45q-cut
```
Or for all approaching configurations at once:
```
/plan-transition all
```
Plans are written to `operating-model/plans/` with a dated filename. Each plan includes the business and IT capability diff, blocking service constraints, critical path with lead times, readiness verdict, and a sequenced monthly action plan. The `all` argument also generates a portfolio summary identifying shared resource conflicts and the single most important decision across all active transitions.

**To generate an executive briefing**
```
/weekly-scan
/explore-configurations all
/plan-transition all
/generate-executive-briefing
```
Then in terminal:
```bash
# HTML and PDF
marp presentations/oxy-executive-briefing.md --html --allow-local-files --output presentations/oxy-executive-briefing.html
marp presentations/oxy-executive-briefing.md --pdf --allow-local-files --output presentations/oxy-executive-briefing.pdf
```

**To generate an editable .pptx for your corporate template**
```
/generate-pptx
```
Or directly in terminal:
```bash
node scripts/md-to-pptx.js presentations/oxy-executive-briefing.md
```
Open `presentations/oxy-executive-briefing.pptx` in PowerPoint. Select all slides, copy, paste into your corporate template using "Use Destination Theme" to apply your fonts and colors while keeping all text editable.
