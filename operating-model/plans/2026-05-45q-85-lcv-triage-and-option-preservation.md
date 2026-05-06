# Transition plan: 45q-85-lcv-triage-and-option-preservation
Generated: 2026-05-06
Threshold proximity: 🟡 Approaching — 45Q at $180/tonne; threshold $85/tonne (53% away); legislative proposals active at $36–130 range
Estimated threshold crossing: 12–24 months (contingent on legislative action; not a smooth curve — this is a step-change risk)

## Decision gate
None for contingency planning. A leadership decision is required only if the threshold is actually crossed — at which point normal operating authority is insufficient for the organizational scale of the triage (workforce reduction in LCV, minority stake sale, halt of growth capex). Pre-positioning the plan requires no gate.

The appropriate action now is: **prepare the playbook, do not execute it.** The triage plan should be a shelf-ready document that can be activated within 30 days of the threshold being crossed, not built from scratch at that moment.

---

## Business capability diff

| Capability | Current status | Action required | Lead time | Critical path? |
|---|---|---|---|---|
| dac-plant-operations | Partial | NEEDS COMPLETION → contingency: reduce to 20–30% nameplate capacity (EOR-only operations); halt STRATOS Phase 2 capex pending reassessment | Executable immediately on threshold crossing | No |
| carbon-credit-sales | Operational | NEEDS COMPLETION → contingency: transition remaining volume to EOR-premium pricing; renegotiate or invoke force majeure on sequestration offtake contracts | 2–3 months on threshold crossing | No |
| co2-pipeline-operations | Operational | UNCHANGED — EOR pivot continues to use full pipeline capacity | — | — |

**Capabilities to de-emphasize (not build):**
- nexus-external-product: halt investment; delay decision to post-stabilization
- industrial-co2-sales: do not begin ramp; defer until 45Q status clarifies
- hyperscaler-bd-function: scale back to skeleton team; defer full build

**Note:** This triage configuration is defensive. The "build" actions above are pre-positioning for a contingency, not investments in new capability. The primary lever is removing cost and redirecting existing assets.

---

## IT diff

| IT capability | Current status | Action required | Lead time | Critical path? |
|---|---|---|---|---|
| co2-flow-optimisation-system | Not started | Reprioritize: this becomes **high priority on threshold crossing** — needed to manage STRATOS CO2 flow at reduced capacity with EOR-only routing | 6–9 months | Yes — build now (before threshold, ideally) |
| dac-plant-control | Partial | Contingency: implement "reduced operations mode" control configuration; validate that DCS operates safely at 20–30% nameplate | 3 months on decision | No |

**Pre-positioning action:** The co2-flow-optimisation-system from the 45q-cut-eor-pivot plan (2-month IT build) is a prerequisite for this triage plan as well. Building it as part of the eor-pivot plan costs nothing extra and provides the operational control needed for the more severe triage scenario.

---

## Blocking service constraints

None unique to this configuration. The same mrv-reporting-pipeline and CO2 SCADA that support current operations are sufficient for the reduced-capacity triage mode.

---

## Data governance considerations

**1PointFive minority stake sale:** If Oxy pursues a partial equity sale in 1PointFive (the LCV subsidiary), due diligence by the buyer will require access to STRATOS operational data, CO2 capture performance data, and MRV records. This is the primary data governance event in a triage scenario. Prepare a data room now — not sharing the full historian, but the subset relevant to a strategic investor. Identify what data must be redacted (Permian operational data that is commingled with LCV data flows).

---

## Critical path

**Threshold crossing event → parallel execution tracks:**

Track A (immediate): Invoke offtake contract contingency clauses, halt growth capex, redirect CO2 to EOR wells (Days 1–30)

Track B (1–3 months): 1PointFive minority stake sale process initiation — board approval, investment banker mandate, data room preparation

Track C (2–6 months): Workforce restructuring in LCV segment — Holocene program minimum viable team, STRATOS reduced-ops staffing model

The minimum readiness requirement is having all three playbooks documented before the threshold is crossed. None of these tracks has a long lead time — they are execution-speed tasks once the decision is made. The risk is decision latency, not execution latency.

---

## Readiness verdict

**⚠ SHOULD START NOW — contingency planning only, not execution**

The 53% distance from $85/tonne is not close in a smooth-curve sense. But 45Q legislative risk does not move in a smooth curve. A Congressional vote could cross this threshold in a single day. The appropriate response is not to wait until proximity reaches 🔴 Near but to have the playbook complete now so that execution begins within days, not months, of the threshold crossing.

**The specific action to take now:** Write the triage playbook as a separate operational document (not this plan). The plan defines the structure; the operational playbook defines the names, numbers, and checklists needed for immediate execution.

---

## Sequenced action plan

**Now (May–June 2026): Contingency planning**
- Assign LCV CFO/COO owner for triage playbook
- Document STRATOS reduced-operations mode (20–30% capacity) — operating cost, staffing, safety protocols
- Inventory all offtake contracts for 45Q contingency clause status (shared task with 45q-cut-eor-pivot plan; do not duplicate)
- Initiate 1PointFive minority stake sale pre-positioning: identify potential strategic investors (infrastructure funds, sovereign wealth funds interested in permanent carbon removal), prepare non-disclosure agreement templates, maintain updated investor-facing summary of 1PointFive assets

**Month 1–3 (Jun–Aug 2026): Playbook completion**
- Document Holocene program minimum viable team (what is the smallest organization that preserves the option without full capex commitment?)
- Model EOR-only economics at $85/tonne 45Q: what WTI price makes the integrated model neutral? (Answer informs board threshold for invoking the triage)
- Pre-position co2-flow-optimisation-system build (begins as part of 45q-cut-eor-pivot plan; shares resource)

**On threshold crossing: Execute playbook**
- Day 1–7: Invoke contract contingency clauses; halt all non-committed LCV growth capex; brief board
- Day 7–30: Announce reduced-operations mode at STRATOS; redirect CO2 to EOR-priority wells
- Month 1–2: Mandate investment banker for 1PointFive minority stake; begin data room
- Month 2–6: Workforce restructuring in LCV; retain Holocene minimum viable team
- Month 6+: Re-evaluate based on legislative trajectory; resume growth if 45Q restored or cost trajectory absorbs gap

---

## Dependencies on other configuration transitions

- **45q-cut-eor-pivot:** This plan is the escalation of that plan. The EOR pivot addresses $130/tonne cuts; this addresses $85/tonne cuts. They share the contract review work and the co2-flow-optimisation-system. Do not build separate systems for the two plans.
- **carbon-200-compliance-market-pivot:** The compliance BD function is both a standalone hedge and the revenue replacement mechanism in a triage scenario. Accelerate the compliance pivot investment if triage is activated.
- **loe-7-autonomous-operator:** Triage activation should pause or scale back Nexus productization investment. The discretionary capital that would fund productization becomes unavailable in a triage scenario.

---

## Risk: what breaks this configuration even after threshold is crossed

1. **EOR backstop inadequacy at low WTI:** The triage assumes EOR CO2 value covers the 45Q gap at current WTI. If both 45Q falls below $85/tonne and WTI falls below ~$55/bbl simultaneously, the integrated model fails even with full EOR optimization. Simulation 1 (dual failure) models this scenario — the conclusion is that upstream FCF is the backstop, not EOR CO2 value. If both break, Oxy uses balance sheet and Berkshire relationship to weather the gap.

2. **1PointFive minority sale fails to clear:** If no credible strategic investor materializes for 1PointFive equity at a price Oxy finds acceptable, the option-preservation strategy fails. The sale is designed to ring-fence the LCV option; if it cannot be executed, Oxy must either carry the losses entirely on balance sheet or exit the LCV segment entirely.

3. **Holocene timeline slips further:** The triage assumes Holocene cost reduction provides a future off-ramp from the $450/tonne STRATOS cost. If Holocene encounters technical delays beyond 2029, the cost reduction that makes the model viable again is further away. The "preserve the option" strategy has diminishing value if the option's resolution date keeps receding.
