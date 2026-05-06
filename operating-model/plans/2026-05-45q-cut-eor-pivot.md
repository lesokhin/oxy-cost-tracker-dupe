# Transition plan: 45q-cut-eor-pivot
Generated: 2026-05-06
Threshold proximity: 🟡 Approaching — 45Q at $180/tonne; threshold $130/tonne (28% away); legislative proposals at $36–130 range circulating
Estimated threshold crossing: 6–18 months (dependent on Congressional action; IRS Notice 2026-1 safe harbor expires June 10 — inflection date for policy clarity)

## Decision gate
None. The EOR pivot is an operational adjustment, not a strategic transformation. Normal operating authority sufficient to begin offtake contract review and CO2 flow optimization work.

---

## Business capability diff

| Capability | Current status | Action required | Lead time | Critical path? |
|---|---|---|---|---|
| co2-pipeline-operations | Operational | UNCHANGED — existing 1,600-mile CO2 pipeline network operational | — | — |
| carbon-credit-sales | Operational | NEEDS COMPLETION — current contracts assume $180/tonne 45Q floor; contracts require review for 45Q contingency clauses and minimum floor language | 2 months | **Yes — legal review is first gate** |
| co2-flow-routing-flexibility | Partial | NEEDS COMPLETION — CO2 flow split between EOR and sequestration-only wells needs dynamic optimization for 45Q scenario | 6–9 months | No (parallel with contract review) |
| dac-plant-operations | Partial (commissioning) | UNCHANGED — STRATOS operational trajectory unchanged by this plan | — | — |

---

## IT diff

| IT capability | Current status | Action required | Lead time | Critical path? |
|---|---|---|---|---|
| offtake-contract-review-system | Not started | **MUST BUILD** — contract management tooling to flag 45Q-dependent revenue provisions in existing and pipeline offtake agreements; triggers legal review workflow | 2 months | **Yes — blocks downstream planning** |
| co2-flow-optimisation-system | Not started | **MUST BUILD** — real-time optimization of CO2 routing between sequestration-eligible wells (45Q credits) vs. EOR-only wells; adjustable based on 45Q credit level | 6–9 months | No (parallel after contract tooling) |

---

## Blocking service constraints

None. The EOR pivot does not require changes to nexus-core-platform tenancy or external API. CO2 pipeline SCADA is operational and the optimization system integrates to existing historian infrastructure.

---

## Data governance considerations

Low risk. The CO2 flow optimization system reads from existing SCADA and historian data (both internal). No new external data exposure. Standard data governance for operational systems applies.

---

## Critical path

**Offtake contract review (2 months) → CO2 flow optimization build (6–9 months) = 8–11 months total**

The contract review is short but must happen first — it identifies which contracts already have 45Q contingency language and which are exposed. The CO2 flow optimization system runs in parallel once the contract scope is established.

The practical "ready to execute EOR pivot" date is when both are complete: reviewed contracts with contingency language AND a system to dynamically optimize CO2 routing. Without the optimization system, the pivot is a manual operational change rather than a managed transition.

---

## Readiness verdict

**⚠ SHOULD START NOW**

`start_transition_by` was listed as "immediate" in the configuration file. The contract review (2-month task) should have begun in Q1 2026. The IRS Notice 2026-1 safe harbor expiration on June 10, 2026 is the next concrete policy inflection point — any legislative action becomes more likely after that date.

The current 28% distance from the $130/tonne threshold is not large given the political environment. Legislative proposals at $36 and $85/tonne are actively in circulation. A single Congressional committee vote could bring this threshold to 🔴 Near within weeks.

**The contract review is a 2-month task with essentially zero downside — it should begin immediately regardless of whether the threshold is crossed.**

---

## Sequenced action plan

**Month 0–1 (May–June 2026): Contract review**
- Pull all existing 1PointFive offtake contracts and pipeline LOIs
- Flag all contracts with revenue assumptions dependent on 45Q ≥ $130/tonne
- Identify contracts lacking 45Q contingency clauses; prioritize for renegotiation
- Build offtake-contract-review-system (2 months; small tooling task)
- Legal counsel: prepare contingency language templates for new contracts

**Month 1–3 (Jun–Aug 2026): Contract hardening**
- Renegotiate contracts lacking contingency language (priority: large-volume, longest-duration)
- Add minimum floor triggers, pricing adjustment mechanisms, and force majeure language for legislative change
- Pipeline: require all new contracts include contingency language as standard terms

**Month 2–8 (Jul 2026 – Jan 2027): CO2 flow optimization**
- Design phase: map all STRATOS CO2 output routing options (sequestration-eligible vs. EOR-only)
- Build co2-flow-optimisation-system — real-time dashboard + optimization model
- Test against historical operations data
- Commission at STRATOS operational control center

**Month 8–11 (Jan–Mar 2027): Integration**
- Run parallel operations: existing routing + optimization system output side-by-side
- Validate optimization recommendations against manual operations
- Full handover to automated optimization system

**On threshold crossing (any month): Execute pivot**
- Activate CO2 flow routing toward EOR-premium wells immediately
- Apply contingency contract clauses; notify affected offtake customers
- Reduce sequestration-only well injection rate proportional to 45Q reduction
- Report to LCV management with updated unit economics

---

## Dependencies on other configuration transitions

- **45q-85-lcv-triage:** This plan (EOR pivot) is the first response; triage is the deeper response if 45Q falls below $85/tonne. The two plans are sequential contingencies, not alternatives. Execute this plan first; escalate to triage if the cut is more severe.
- **carbon-200-compliance-market-pivot:** The compliance pivot addresses VCM revenue replacement. The EOR pivot addresses operational economics. Both can execute simultaneously and are complementary, not competing.

---

## Risk: what breaks this configuration even after threshold is crossed

1. **EOR CO2 price assumptions:** The EOR pivot is viable only if EOR CO2 commands enough value to bridge the 45Q gap. At WTI below ~$55/bbl, EOR CO2 value may not fully compensate for lost 45Q revenue. Monitor oil price in parallel with 45Q legislation.

2. **Sequestration eligibility:** Some contracts require verifiable geological sequestration (not EOR) for carbon credit purposes. Shifting CO2 to EOR wells may forfeit the carbon credit on that volume even if 45Q itself is unchanged. The contract review must distinguish sequestration-only volume from EOR-eligible volume.

3. **STRATOS Phase 1 facility:** The ongoing Phase 1 facility issue could limit CO2 output, reducing the EOR pivot's volume benefit. If STRATOS is operating at partial capacity, the EOR optimization impact is proportionally reduced.
