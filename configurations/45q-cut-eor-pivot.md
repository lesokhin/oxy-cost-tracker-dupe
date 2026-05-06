---
id: 45q-cut-eor-pivot
trigger:
  factor: 45q-policy
  threshold: 130
  unit: $/tonne (geologic storage credit)
  proximity: approaching

requires_capabilities:
  - id: co2-flow-routing-flexibility
    status: partial
    lead_time_months: "6-9"
    critical_path: false
    build_or_acquire: build
    notes: Physical pipeline routing partially in place; control system flexibility needed

it_requires:
  - id: co2-flow-optimisation-system
    name: Real-time CO2 flow routing optimiser (sequestration vs EOR)
    current_state: manual-routing-decisions
    required_state: automated-economics-driven-routing
    critical_path: false
    lead_time_months: "6-9"
    changes:
      - Real-time economics engine comparing 45Q credit vs EOR revenue per tonne
      - Pipeline control system integration for automated flow redirection
      - EOR injection scheduling system update
  - id: offtake-contract-review-system
    name: Legal review and playbook for corporate offtake contract modification
    current_state: none
    required_state: contract-modification-playbook-ready
    critical_path: true
    lead_time_months: "2"
    notes: >
      This is a 60-day legal review task, not an IT build. Listed here because
      it is the critical path item and must be completed before a 45Q cut occurs.
      Once the playbook exists, execution of the pivot takes weeks not months.

om_readiness: plan-generated
decision_gate: none
start_transition_by: "immediate"
plan: operating-model/plans/2026-05-45q-cut-eor-pivot.md
notes: >
  45Q proposals at $36-130/tonne are actively circulating. The offtake contract
  legal review (2-month task) should already be underway. This is the only
  configuration where the start_transition_by is immediate.
---

# CO2-EOR pivot: retreat to enhanced oil recovery as primary carbon revenue

## Trigger threshold
**Factor:** 45Q tax credit
**Threshold value:** 45Q drops below $130/tonne
**Current proximity:** 🟡 Approaching (proposals circulating at $36–130; preserved at $180 in OBBBA)

## The cost assumption that breaks
The current LCV model assumes $180/tonne 45Q credit for geologic sequestration as the primary policy support. If this falls below $130/tonne, the model requires corporate carbon credit prices of $320+/tonne to break even at STRATOS costs — a level the voluntary carbon market has not demonstrated at sustained volume. The assumption that breaks is "geologic sequestration is the highest-value use of captured CO2."

## The new configuration
Oxy deprioritizes pure geological sequestration (which generates only the 45Q credit) and maximizes CO2 utilization in Enhanced Oil Recovery, where the captured CO2 generates both (a) the lower 45Q-EOR credit ($85/tonne under OBBBA) and (b) incremental oil production revenue. At oil prices above $50/bbl, EOR revenue can more than compensate for the reduced credit value. The configuration is: DAC-to-EOR as a fully integrated upstream value chain rather than DAC-to-sequestration as a carbon management business.

### Assets deployed
- STRATOS DAC plant (production asset — unchanged)
- 1,600-mile CO2 pipeline network (now optimized for EOR delivery rather than sequestration)
- 2.8M Permian acres (EOR target; Oxy estimates 2 billion BOE uplift potential from CO2 flooding)
- Existing EOR operations (Oxy is already the Permian's largest CO2-EOR operator)

Assets de-emphasized: Class VI injection wells for pure sequestration (lower priority when 45Q-sequestration credit is diminished).

### Labor model
No material change — Oxy already operates CO2-EOR at scale. The operational pivot is primarily about where captured CO2 is directed, not how it is produced or transported.

### Capital structure
EOR incremental production requires well workover and CO2 injection infrastructure capex — but this is existing Oxy capital program activity, not new. The configuration reduces LCV capex (fewer sequestration well fields) and channels capital toward higher-return EOR applications.

### Revenue model
Per tonne of CO2 captured and used in EOR: $85/tonne (45Q-EOR credit) + incremental oil revenue. At a conservative CO2-to-oil ratio of 6 mcf/barrel and $60/bbl oil, incremental oil revenue per tonne CO2 is approximately $60–80. Combined: $145–165/tonne equivalent. This is below the $180/tonne geologic sequestration credit but substantially better than the $85/tonne EOR credit alone — and it does not depend on the voluntary carbon market at all.

## Why this wasn't viable as the primary strategy before
With $180/tonne geologic sequestration credit, DAC-to-sequestration generates more revenue per tonne of CO2 than DAC-to-EOR. The DAC-to-EOR configuration is the *fallback* when 45Q sequestration is cut — not the preferred option when policy support is intact. Oxy has deliberately structured STRATOS to do both (sequestration and EOR) precisely to maintain this optionality.

## Incumbent blindspot
Pure-play DAC companies (Climeworks, Heirloom) have no EOR operations and no CO2 pipeline infrastructure. A 45Q cut is existential for them — they have no EOR revenue backstop. For Oxy, a 45Q cut is a business model adjustment, not a business model failure. This asymmetry is the most important structural advantage of Oxy's integrated approach over pure-play DAC.

## What it requires to be true

| Dependency | Solid / Fragile | Reason |
|---|---|---|
| 45Q-EOR credit remains at $85/tonne (OBBBA level) | Mixed | Lower than old $130, but more politically durable than $180 sequestration rate |
| Oil price stays above $50/bbl | Mixed | Below $50, EOR economics deteriorate alongside 45Q value |
| CO2-EOR recovery factor improvement materializes | Solid | Oxy has demonstrated 45% uplift in Midland pilot; scale-up underway |
| Sufficient Permian reservoir capacity to absorb STRATOS CO2 output | Solid | 2 billion BOE resource opportunity implies decades of injection capacity |

## Stress test
Configuration breaks if both 45Q is cut severely *and* oil falls below $50/bbl simultaneously — the scenario where both engines are stressed at once. This is the tail risk that Oxy's dual-engine model is designed to minimize but cannot fully eliminate.

## Judgment call
This is not a new configuration in the entrepreneurial sense — it is a defensive reconfiguration within Oxy's existing asset base. It does not create a new competitive advantage; it preserves Oxy's existing advantage (EOR moat) when the policy support for the new advantage (DAC) is reduced. Its value is as a floor, not a ceiling. The real strategic implication is that Oxy should monitor 45Q legislative risk closely and be prepared to redirect STRATOS CO2 to EOR quickly — which the pipeline infrastructure already enables.

## Operating model delta

### Capabilities to build or acquire

| Capability | Build / Acquire / Partner | Lead time | Status |
|---|---|---|---|
| CO2 flow routing flexibility (sequestration ↔ EOR switching) | Build (pipeline control systems) | 6–9 months | Partially in place |
| EOR well inventory expansion for additional CO2 volumes | Build (capital program acceleration) | 12–18 months | Ongoing |
| CO2 volume forecasting integrated with EOR scheduling | Build (operations planning) | 6 months | Not started |
| Offtake contract renegotiation capability | Build (legal / commercial) | 3–6 months | Not started |

### Capabilities to unwind or redeploy
The pure sequestration operations — Class VI injection well management, MRV reporting for geological storage credits — reduce in scope. Staff and operating budget redeploy toward EOR field operations. The carbon credit sales function (selling removal credits to corporate buyers) contracts significantly; some personnel shift to oil marketing and EOR commercial roles.

### Transition timeline
**Minimum lead time before threshold:** 3–6 months. This is the fastest-executing configuration in the portfolio because it uses existing assets and existing operational capabilities. The pipeline already connects STRATOS to EOR fields. The primary lead time is contract renegotiation with existing corporate offtake buyers — those agreements have termination and modification clauses that must be navigated before CO2 volumes can be redirected.
**Operating model readiness:** Partially in place — the physical infrastructure (pipelines, EOR wells) is already operational; the commercial and legal framework for the pivot is not
**Critical path item:** Legal review of existing corporate offtake contracts to understand modification rights and penalty structures. This is a 60-day task that should be completed now as a contingency measure, regardless of whether 45Q is cut.

### The readiness gap
Unlike the growth configurations, this one requires minimal new capability. The physical pivot can be executed within weeks once the decision is made. The 3–6 month lead time is almost entirely legal and commercial (renegotiating contracts) rather than operational. Given that 45Q legislative proposals in the $36–130 range are actively circulating, Oxy should already have the contract review underway and a playbook prepared for rapid execution if a cut is enacted. The threshold is 🟡 Approaching — the operating model preparation should already be in progress.

---
*Created: May 2026*
*Last updated: May 2026*
*Triggered by: Pre-emptive — 45Q $130/tonne threshold not yet crossed*
