# Transition plan: plant2-30lr-gigascale-buildout
Generated: 2026-05-06
Threshold proximity: ⚫ No data — Plant 2 FID not announced; capex not known; learning rate cannot be calculated
Estimated threshold crossing: Unknown — depends on FID announcement date and Plant 2 capex vs. STRATOS capex

## Decision gate
**This transition cannot begin until the following leadership decision is made:**

> Plant 2 Final Investment Decision (FID)

The FID is not a Nexus productization question or a commercial model question — it is a capital allocation decision of $900M–$1.5B+ for the next DAC plant. Until FID is announced and Plant 2 capex is public, the learning rate cannot be calculated, the threshold cannot be assessed, and this plan is pre-trigger planning only.

**Context on FID timing:** DOE $500M grant for Plant 2 was restored April 2026. Vicki Hollub is transitioning CEO role to Richard Jackson (current LCV head) in June 2026 — the incoming CEO's first major capital decision is likely the Plant 2 FID. Jackson's background is in LCV operations. The FID decision is likely in H2 2026 or 2027, but no public announcement has been made.

---

## Business capability diff

| Capability | Current status | Action required | Lead time | Critical path? |
|---|---|---|---|---|
| dac-technology-licensing | Not started | **MUST BUILD** — post-FID, if LR >30%, Oxy's DAC capex learning is commercially valuable; requires formal technology licensing program (patents, trade secrets framework, licensee qualification) | 12–18 months post-FID | **Yes** |
| epc-contractor-management | Not started | **MUST BUILD** — managing EPC contractors across multiple gigascale plants simultaneously; requires dedicated project management office (not just STRATOS experience) | 12–18 months post-FID | No (parallel) |
| industrial-co2-sales | Not started | **MUST BUILD** — at gigascale (5M+ t/yr), some CO2 must find markets beyond EOR; industrial CO2 sales capability (food-grade, industrial synthesis, e-fuel feedstock) required | 18–24 months post-FID | No (parallel) |

---

## IT diff

| IT capability | Current status | Action required | Lead time | Critical path? |
|---|---|---|---|---|
| ip-licensing-platform | Not started | **MUST BUILD** — technology licensing management system; tracks licensed IP, royalty calculation, licensee performance obligations; needed if technology licensing becomes a revenue line | 6–9 months post-FID | No |
| multi-tenant-o-and-m-platform | Not started | **MUST BUILD** — at 5M+ t/yr across multiple plants, a multi-tenant operations and maintenance platform to manage field teams, equipment, and regulatory reporting across geographies | 12 months post-FID | No |
| class-vi-permits-non-permian | Not started | **MUST BUILD** — gigascale requires new plant sites outside existing Permian Class VI permits; 24–36 month EPA review per site | 24–36 months post-FID | **Yes — shared with solar-30 plan; begin immediately post-FID** |

---

## Blocking service constraints

None currently. The gigascale buildout is a greenfield expansion that builds on existing capabilities rather than transforming them. The primary constraint is regulatory (Class VI permitting) and financial (capital availability), not system architecture.

---

## Data governance considerations

**Technology licensing risk:** If Oxy licenses DAC technology to third parties, it transfers knowledge about the key improvements that drove the >30% learning rate. IP management must carefully scope what is licensed (process parameters) vs. retained (operational data, Holocene proprietary improvements, Nexus optimization models). Licensing the construction IP is not the same as licensing the operational advantage.

---

## Critical path

**Plant 2 FID (Month 0) → learning rate calculation → strategic decision on technology licensing → dac-technology-licensing program build (12–18 months)**

Combined with the permitting track: Class VI permit applications for Plants 3+ sites must begin within 6 months of FID (to have permits in time for construction).

The overall critical path from FID to first licensed plant operational is approximately 5–7 years:
- Plant 2 construction (2–3 years post-FID)
- LR calculation from Plant 2 capex (Day 1 post-FID, based on announced capex)
- Technology licensing program (12–18 months)
- Licensee qualification, negotiation, FID (12–24 months after program established)
- Licensee plant construction (2–3 years)

---

## Readiness verdict

**WAIT — correctly not started**

No threshold data exists. Premature action on this configuration consumes resources with no information to guide them. The correct state is readiness to move quickly after FID, not pre-building capabilities that may not be needed.

**Trigger points to watch:**

1. **Plant 2 FID announcement** — highest-priority event in entire tracking project. When announced, immediately calculate LR using the formula in `factors/plant-2-capex.md`. If LR ≥ 30%, activate this plan immediately.

2. **Richard Jackson CEO transition (June 2026)** — Jackson's first public capital guidance will signal the probability and timing of Plant 2 FID. Watch for LCV capital allocation language in Q2 2026 earnings call.

3. **DOE grant conditions** — the restored $500M DOE grant may have timing conditions (FID by a certain date) that establish an outer bound on FID timing. Review grant terms when public.

---

## Sequenced action plan (post-FID)

**Day 1 of FID announcement:**
- Calculate learning rate from Plant 2 announced capex vs. STRATOS capex (formula: `1 - (Plant2_capex/STRATOS_capex)^(log(2)/log(cumulative_capacity_ratio))`)
- If LR ≥ 30%: activate this plan; alert board; begin strategic discussion on technology licensing vs. pure operator model
- Update `factors/plant-2-capex.md`, `factors/dac-capture-cost.md`, `framework/thresholds.md`
- Write update log entry

**Month 0–3 post-FID: Strategic decision on licensing**
- Board/CEO decision: should Oxy become a technology licensor or remain a pure operator?
- If licensor: mandate technology licensing program; begin IP inventory and trade secret classification
- If pure operator: focus on EPC contractor management for multiple plants; skip ip-licensing-platform build

**Month 1–6 post-FID: Long-lead items**
- Begin Class VI permit pre-application for Plants 3+ sites (critical path — 24–36 months; cannot delay)
- Begin EPC contractor management capability build (PMO for multi-plant operations)

**Month 6–18 post-FID: Core builds**
- dac-technology-licensing program: IP framework, licensee qualification criteria, royalty model
- multi-tenant-o-and-m-platform: design and build
- Industrial CO2 sales capability: market entry, regulatory approvals

**Month 18–30 post-FID: First licensee and scale**
- First technology licensee qualified and negotiations complete
- Class VI permits for Plants 3+ sites (if applications started at Month 1)
- First non-Permian DAC plant site construction begins (Oxy-operated)

---

## Dependencies on other configuration transitions

- **solar-30-datacenter-colocation:** Both plans require Class VI permits for non-Permian sites. These can be applied for simultaneously (same EPA process, different sites). Coordinate to avoid duplicating the permitting workstream.
- **dac-200-industrial-co2-supplier:** The gigascale buildout likely crosses the $200/tonne threshold during construction of Plants 3–5. The industrial CO2 supplier configuration becomes viable as a by-product of the gigascale expansion, not as a separate investment.
- **loe-7-autonomous-operator:** If Nexus is productized externally, it can be offered to operators of Oxy-licensed DAC plants — creating a bundled offer (DAC technology license + Nexus optimization platform). Not a dependency but a synergy if both plans execute.

---

## Risk: what breaks this configuration even after threshold is crossed

1. **Capital market conditions:** Gigascale DAC buildout requires $10–50B+ of capital across multiple plants. If interest rates remain elevated or ESG capital retreats from DAC, project finance for Plants 3+ may not be available at acceptable terms even with a confirmed >30% LR.

2. **LR does not hold across plant generations:** Wright's Law applies to cumulative production, but each DAC plant is currently bespoke engineering. If the LR is driven by one-time engineering improvements at Plant 2 rather than reproducible learnable elements, the rate will not persist to Plants 3+.

3. **Regulatory backstop removal:** The gigascale thesis depends on 45Q credit availability through the 12-year clock from each plant's commissioning. If 45Q is eliminated before gigascale economics are self-sustaining (i.e., before DAC cost falls below $300/tonne), the buildout stalls.

4. **Geopolitical displacement:** If the EU, UK, or Middle East develops industrial-scale DAC on a faster timeline with lower capex (different energy cost structures, different labor costs, different regulatory timelines), Oxy's technology licensing value proposition degrades. The US-based learning curve advantage is not automatically global.
