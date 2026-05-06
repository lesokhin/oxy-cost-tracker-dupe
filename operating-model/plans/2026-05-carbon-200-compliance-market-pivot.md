# Transition plan: carbon-200-compliance-market-pivot
Generated: 2026-05-06
Threshold proximity: 🟡 Approaching — carbon credit ~$250–350/tonne bilateral; threshold $200/tonne; Microsoft pause active May 2026; VCM depth structurally limited
Estimated threshold crossing: 12–24 months (dependent on VCM recovery or Microsoft resumption; CORSIA first compliance deadline Jan 2028 creates independent urgency regardless of threshold crossing)

## Decision gate
**Operational decision gate:** Leadership must authorize formation of a compliance market BD function (government procurement, ICAO CORSIA, Article 6.4 sovereign) separate from the existing VCM corporate sales team. This is smaller than the loe-7 strategic gate but requires clear ownership assignment and budget (~$5–10M/yr for a 5–8 person specialized team).

The urgency case is independent of the threshold: CORSIA supply gap analysis (Simulation 7) shows STRATOS is one of two CORSIA-eligible DAC projects globally, against 146–236M tonnes of total Phase 1 demand. The compliance BD function is strategically warranted regardless of VCM pricing — but it becomes operationally urgent when VCM falls below $200/tonne.

---

## Business capability diff

| Capability | Current status | Action required | Lead time | Critical path? |
|---|---|---|---|---|
| carbon-credit-sales | Operational | NEEDS COMPLETION — current capability covers VCM corporate offtake; must extend to CORSIA eligibility documentation, Article 6.4 sovereign submissions, airline procurement processes | 12 months | No (extends existing capability) |
| hyperscaler-bd-function | Not started | **MUST BUILD** — this config repurposes this slot as a compliance/sovereign BD function (airlines, environment ministries, multilateral banks) rather than hyperscaler relationships | 12–18 months | **Yes** |
| co2-pipeline-operations | Operational | UNCHANGED | — | — |
| dac-plant-operations | Partial | UNCHANGED — STRATOS trajectory unchanged | — | — |
| corsia-registry-accreditation | Not started | **MUST BUILD** — formal registration on ICAO-eligible carbon registry; documentation of geological permanence; MRV audit trail for CORSIA compliance use | 12 months | **Yes** |

---

## IT diff

| IT capability | Current status | Action required | Lead time | Critical path? |
|---|---|---|---|---|
| corsia-mrv-reporting-extension | Not started | **MUST BUILD** — extend existing mrv-reporting-pipeline to generate ICAO CORSIA-compatible output format; audit chain from capture to geological injection to ICAO registry | 9–12 months | **Yes — needed for first airline contract** |
| article-64-registration | Not started | **MUST BUILD** — UNFCCC Article 6.4 mechanism submission capability; sovereign buyer reporting format | 12–15 months | No (parallel; lower urgency than CORSIA) |
| compliance-contract-management | Not started | **MUST BUILD** — government procurement contract management (longer cycles, different RFP processes than VCM bilateral deals); multi-year commitment tracking | 6 months | No (can follow registry accreditation) |

---

## Blocking service constraints

None. The compliance pivot does not require changes to nexus-core-platform. The mrv-reporting-pipeline (already operational for EPA Subpart RR) is the foundation for the CORSIA MRV extension.

**Data governance note:** Exposing MRV audit data to ICAO registries requires legal review of what data is shared externally. The EPA Subpart RR data is currently internal-only. International registry submissions may require more granular data than the current MRV pipeline produces. Validate scope before building the extension.

---

## Critical path

**CORSIA registry accreditation (12 months, parallel with MRV build) — both complete simultaneously = 12 months**

The registry accreditation and MRV extension can run in parallel. The first airline contract cannot be signed until both are complete. Neither depends on the other, but both must complete before commercial compliance BD can close.

The compliance BD team (hyperscaler-bd-function repurposed) can begin pre-sales conversations immediately — airlines are already evaluating CORSIA suppliers. Relationship development does not depend on registry completion.

---

## Readiness verdict

**⚠ SHOULD START NOW**

Two independent reasons:

1. **VCM fragility:** Microsoft pause is active as of May 6, 2026. No resumption announced. Microsoft was estimated to represent 80–90% of high-durability CDR volume. If the pause extends 6+ months or becomes a permanent reduction in commitment, VCM prices for DAC-quality credits could fall below $200/tonne before registry work is complete. A 12-month lead time started now means readiness in Q2 2027 — just before CORSIA mandatory phase Phase 3 begins.

2. **CORSIA supply gap:** STRATOS is one of two CORSIA-eligible DAC projects globally. First-mover positioning for airline compliance contracts is time-sensitive. Airlines are evaluating suppliers now for 2027 compliance. Starting engagement in 2027 means Oxy is a late entrant into a conversation already in progress.

The compliance BD investment (~$5–10M/yr) is small relative to the risk being hedged against VCM revenue collapse.

---

## Sequenced action plan

**Month 0–2 (May–July 2026): Foundation**
- Assign executive owner for compliance market BD (LCV commercial leadership)
- Begin CORSIA registry accreditation process (identify which registry: Isometric, Gold Standard, Verra; confirm ICAO eligibility requirements)
- Review mrv-reporting-pipeline for ICAO output format gaps
- Legal: identify Article 6.4 submission requirements, counsel with UNFCCC experience

**Month 2–6 (Jul–Nov 2026): Build BD capability and begin MRV extension**
- Hire 2–3 compliance BD specialists (ICAO/aviation procurement background, sovereign buyer background)
- Begin airline pre-sales conversations (target: major CORSIA-obligated international carriers)
- Begin MRV extension build (6-month track)
- Begin Article 6.4 registration process (12–15 month track, lower priority than CORSIA)

**Month 6–9 (Nov 2026 – Feb 2027): MRV completion and first contracts**
- MRV extension completes; CORSIA-compatible audit output available
- First CORSIA compliance contract negotiations (likely 2027–2028 compliance year volume)
- Compliance contract management system deployed

**Month 9–12 (Feb–May 2027): Registry accreditation completion**
- CORSIA registry accreditation complete
- First airline contract signed for 2027 mandatory phase compliance
- Article 6.4 capability operational (secondary priority)
- Full compliance BD team operational

**Month 12+ (May 2027+): Scale**
- Expand airline client base; target 3–5 airlines with 2027 compliance obligations
- Begin sovereign buyer conversations (Article 6.4; target: high-abatement-cost countries)
- Annual compliance BD cycle aligned to ICAO audit calendar

---

## Dependencies on other configuration transitions

- **45q-cut-eor-pivot:** EOR pivot affects CO2 routing but not carbon credit commercial model. Both can run simultaneously.
- **loe-7-autonomous-operator:** No shared resources. Independent tracks.
- **dac-200-industrial-co2-supplier / dac-150-policy-independent-scaler:** The CORSIA compliance infrastructure (MRV, registry accreditation) is a prerequisite for future configurations that involve high-volume carbon removal sales at lower unit economics. Starting now creates a foundation that later configurations inherit.

---

## Risk: what breaks this configuration even after threshold is crossed

1. **ICAO CORSIA eligibility criteria tightening:** If ICAO revises its Carbon Offsetting and Reduction Scheme to impose additional eligibility requirements (e.g., additionality tests, stricter permanence criteria), existing accreditation may not transfer. Monitor ICAO Technical Advisory Body decisions quarterly.

2. **CORSIA offset demand compression:** The simulation assumes airlines must comply at the projected volume. If voluntary emission reductions by airlines or new aircraft efficiency exceeds projections, mandatory offset demand falls. The 146–236M tonne range is an estimate; the bottom end is the conservative case.

3. **Pure-play DAC competitor enters compliance market:** Climeworks or a new entrant obtains CORSIA accreditation and undercuts on price. Less likely given their higher cost structures without EOR backstop, but not impossible if sovereign financing reduces their effective cost.

4. **VCM recovery:** If Microsoft resumes purchases at $300+/tonne, the threshold is not crossed and the compliance pivot remains contingency planning rather than active commercial strategy. This is the desired outcome — but building compliance BD capacity hedges against it not happening.
