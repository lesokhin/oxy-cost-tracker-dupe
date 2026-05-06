# Portfolio summary: transition plan batch
Generated: 2026-05-06
Scope: All configurations with proximity 🟡 Approaching or closer

---

## Configurations in scope

| Configuration | Proximity | Lead time needed | Start now? | Plan |
|---|---|---|---|---|
| loe-7-autonomous-operator | 🔴 Near ($7.85/BOE; floor Q3-Q4 2026) | 18–24 months from decision | **OVERDUE — decision needed by June 2026** | [2026-05-loe-7-autonomous-operator.md](2026-05-loe-7-autonomous-operator.md) |
| 45q-cut-eor-pivot | 🟡 Approaching (28% from $130/tonne) | 2 months (contract review), 8–11 months (full) | **Yes — contract review should begin immediately** | [2026-05-45q-cut-eor-pivot.md](2026-05-45q-cut-eor-pivot.md) |
| carbon-200-compliance-market-pivot | 🟡 Approaching (VCM ~$250–350; threshold $200; Microsoft pause active) | 12 months | **Yes — CORSIA supply gap justifies action regardless of threshold** | [2026-05-carbon-200-compliance-market-pivot.md](2026-05-carbon-200-compliance-market-pivot.md) |
| 45q-85-lcv-triage-and-option-preservation | 🟡 Approaching (53% from $85/tonne; legislative step-change risk) | Playbook only — 0 execution lead time if playbook ready | **Yes — prepare playbook now; do not execute** | [2026-05-45q-85-lcv-triage-and-option-preservation.md](2026-05-45q-85-lcv-triage-and-option-preservation.md) |
| solar-30-datacenter-colocation | 🟡 Approaching (~50% from $30/MWh; threshold 2032–2035+) | 24–36 months (Class VI permitting must start 2028–2029) | Monitor Section 232 decision (late June 2026); no build action needed until 2028 | [2026-05-solar-30-datacenter-colocation.md](2026-05-solar-30-datacenter-colocation.md) |
| plant2-30lr-gigascale-buildout | ⚫ No data (Plant 2 FID pending) | 12–18 months post-FID | Wait for FID; begin immediately when announced | [2026-05-plant2-30lr-gigascale-buildout.md](2026-05-plant2-30lr-gigascale-buildout.md) |

---

## Shared resource conflicts

### 1. co2-flow-optimisation-system (shared: 45q-cut and 45q-85)
Both the EOR pivot and the triage plan require the same IT capability: a system to dynamically route CO2 between sequestration-eligible and EOR-only wells based on economic conditions. This is a single system, not two. Build it once under the 45q-cut-eor-pivot plan; it serves both scenarios. **Do not create separate builds.**

### 2. offtake contract review (shared: 45q-cut, 45q-85, carbon-200)
All three configurations require a review of 1PointFive offtake contracts for 45Q contingency clauses and pricing floor provisions. This is one legal workstream. Assign a single legal team lead; the review deliverable serves all three plans. Estimated 2–3 months of outside counsel time.

### 3. Class VI permitting — non-Permian sites (shared: solar-30, plant2-30lr)
Both the colocation and gigascale configurations require Class VI permits for new injection sites outside the existing Permian permit portfolio. These should be pursued as a coordinated site selection and permitting program. Filing two applications simultaneously is more efficient than two separate processes. **Begin coordination when the first of the two triggers fires** (Plant 2 FID is the earlier trigger; begin non-Permian Class VI pre-application work within 6 months of FID).

### 4. CORSIA MRV infrastructure (shared: carbon-200, dac-200-industrial-co2-supplier)
The MRV reporting pipeline extension to generate ICAO-compatible output is a prerequisite for carbon-200 (compliance pivot). It is also the foundation for the dac-200 industrial CO2 supplier configuration's high-integrity credit sales. Build it once as part of the carbon-200 plan; the industrial CO2 configuration inherits it.

### 5. BD function build (partial conflict: loe-7 vs. carbon-200 vs. solar-30)
Three configurations require different BD functions:
- loe-7: Permian operators and OFS industry contacts (SaaS licensing)
- carbon-200: Airline procurement, government ministries, sovereign buyers (compliance BD)
- solar-30: Hyperscaler data center site selection teams

These are **different skill sets and should not share headcount** — the buyers, procurement cycles, and deal structures are entirely different. However, they share corporate development organizational infrastructure (legal templates, partnership framework, NDA management). Consider a shared services layer for legal/contracts that supports all three BD functions.

---

## Parallel vs. sequential

### Can run fully in parallel (no shared resource conflicts):
- loe-7-autonomous-operator + carbon-200-compliance-market-pivot
- 45q-cut-eor-pivot + loe-7-autonomous-operator
- 45q-85 playbook preparation + any of the above

### Sequential dependencies (must wait):
- **plant2-30lr → solar-30 Class VI permitting coordination:** Begin non-Permian Class VI pre-application after Plant 2 FID, coordinating across both plans.
- **45q-cut-eor-pivot contract review → 45q-85 playbook:** The triage playbook uses the contract review output; complete the review before finalizing the triage playbook.
- **plant2-30lr FID → dac-200-industrial-co2-supplier and dac-150-policy-independent-scaler reassessment:** FID data enables revised LR calculation which updates all downstream threshold timing.

### Conditional sequencing:
- If VCM carbon pricing falls below $200/tonne before CORSIA BD function is operational (which it may, given Microsoft pause): accelerate carbon-200 CORSIA registry work from Month 12 to Month 6 priority.
- If 45Q legislation moves before EOR pivot contract review is complete: invoke existing contract contingency clauses immediately without waiting for the optimization system.

---

## The single most important decision in the next 30 days

**Should Oxy invest in productizing Nexus as an external SaaS offering?**

This is the loe-7 strategic decision gate, and it is the decision with the most irreversible consequences of all decisions pending across the portfolio:

- The competitive window closes at ~October 2027 (17 months from now). If the decision is made in June 2026, the critical path (18-month multi-tenant architecture build) barely fits inside the window.
- If the decision slips to September 2026, the window is already closed before the product could launch. The question shifts from "capture the exclusive window" to "enter a competitive market."
- Every other decision in this portfolio has a re-entry option if delayed. This one does not — you cannot recapture an expired first-mover window.
- The LOE floor ($7.00/BOE) arrives Q3–Q4 2026, which is the demonstration event that starts the competitor clock. The interval from that demo to competitor readiness is fixed at 33 months. The interval from today to product launch depends entirely on when this decision is made.

**The 45q contract review is the second-highest urgency action** but it is not a strategic gate — it is a 2-month legal task that can be executed at operating-authority level. The Nexus decision requires CEO and board alignment.

**The CORSIA BD function investment is the third priority** — it is a hedge against Microsoft VCM pause becoming permanent and should not wait for the carbon-200 threshold to be formally crossed.

---

## Key calendar events to watch (next 6 months)

| Date | Event | Impact on portfolio |
|---|---|---|
| June 10, 2026 | IRS Notice 2026-1 safe harbor expiration | 45Q legislative uncertainty increases; if Congress acts after this date, EOR pivot and triage plans become more urgent |
| Late June 2026 | Section 232 solar tariff decision | Could push solar-30 threshold right by 2–3 years if tariffs are severe |
| June 2026 | Richard Jackson becomes Oxy CEO | Plant 2 FID decision now his call; first capital allocation signal in Q2 2026 earnings (late July/early August) |
| Q2 2026 earnings (late July/Aug 2026) | Oxy Q2 earnings call | LOE trajectory (confirm Q3 floor timing); LCV capex guidance; Plant 2 FID signal; OxyChem sale completion |
| Q3 2026 | LOE floor demonstrated publicly | Starts competitor productization clock; this is the event that makes loe-7 urgency visible externally |
| End 2026 | STRATOS Phase 1 facility resolution | Determines whether 500K t/yr nameplate is achievable; affects all configurations that assume STRATOS at full capacity |
