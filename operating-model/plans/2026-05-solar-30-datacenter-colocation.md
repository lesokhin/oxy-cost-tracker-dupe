# Transition plan: solar-30-datacenter-colocation
Generated: 2026-05-06
Threshold proximity: 🟡 Approaching — solar LCOE ~$60/MWh; threshold $30/MWh; ~50% away
Estimated threshold crossing: 2032–2035+ (Lazard 2025 and Wood Mackenzie 2025 data; $30/MWh not in near-term projections for utility-scale US PV)

## Decision gate
**Operational decision gate:** The colocation strategy requires a capital allocation decision (~$100–300M for first colocation site, depending on whether Oxy builds greenfield or acquires brownfield). This is below the full strategic gate threshold but requires CEO/board authorization given the capital size and the entry into a new business model (data center operations or land lease to hyperscalers).

Note: `start_transition_by` was revised from Q2 2026 to 2028–2029. **No action required in 2026 except:** (a) monitor Section 232 solar tariff late-June 2026 decision, which could alter solar LCOE trajectory; (b) begin Class VI well permitting on the non-Permian DAC site (see critical path below).

---

## Business capability diff

| Capability | Current status | Action required | Lead time | Critical path? |
|---|---|---|---|---|
| hyperscaler-bd-function | Not started | **MUST BUILD** — relationship management with Microsoft Azure, Google, Amazon AWS data center site selection teams; understand co-location deal structures (land lease vs. JV vs. PPA) | 12–18 months | No — can start 2028 |
| co2-pipeline-operations | Operational | UNCHANGED — CO2 pipeline from DAC to injection wells is the core asset | — | — |
| dac-plant-operations | Partial | NEEDS COMPLETION — Plant 2 must be online; colocation thesis requires scale (1M+ t/yr combined capacity) to justify dedicated data center infrastructure | Dependent on Plant 2 FID | No |

**Note:** The colocation configuration is only worth building in earnest after Plant 2 FID. The thesis requires co-located excess solar power feeding both DAC operations and data center workloads. Plant 1 alone at 500K t/yr is insufficient to make the co-location economics work.

---

## IT diff

| IT capability | Current status | Action required | Lead time | Critical path? |
|---|---|---|---|---|
| class-vi-permits-non-permian | Not started | **MUST BUILD** — EPA Class VI injection well permits for a new DAC site outside the Permian Basin (the colocation thesis may require a different geography for solar/data center co-location); 24–36 month EPA review | 24–36 months | **Yes — LONGEST SINGLE ITEM** |
| thermal-integration-engineering | Not started | **MUST BUILD** — engineering design for DAC waste heat recovery feeding data center thermal management (or vice versa); site-specific design | 18–24 months | No (parallel with permitting) |
| non-permian-dac-site-infrastructure | Not started | **MUST BUILD** — if co-location requires a non-Permian site: CO2 pipeline spur, power grid interconnection, construction management | 12–18 months | No (follows permit approval) |

---

## Blocking service constraints

None at current state. The colocation configuration does not interact with nexus-core-platform or existing services.

**Future constraint:** If the colocation site is a new geography, it creates a separate SCADA infrastructure need (non-permian DAC site). This is a greenfield build, not a constraint on existing infrastructure.

---

## Data governance considerations

Low risk for this configuration. The colocation configuration involves real estate, engineering, and commercial relationships — not data systems integration. The hyperscaler BD function may involve sharing DAC operational data with potential partners (performance data, capacity guarantees). Standard NDA protections apply.

---

## Critical path

**Class VI permit application start (Month 0) → EPA review and approval (24–36 months) = 24–36 months minimum**

The Class VI permitting timeline is the single constraint that governs everything else. EPA Class VI permits for CO2 injection wells have historically taken 2–4 years. This is not a task Oxy can compress through internal investment — it is a regulatory timeline.

**Critical implication:** If Oxy wants the colocation configuration executable by 2032 (when solar LCOE may cross $30/MWh), Class VI permit applications for non-Permian sites must begin no later than **2028–2029**. If they begin in 2028, approval arrives 2030–2032 — aligned with the solar threshold.

**Recommendation:** Begin Class VI site selection and pre-application work in 2028. Monitor solar LCOE trajectory annually (Lazard annual LCOE report, typically Q2).

---

## Readiness verdict

**ADEQUATE LEAD TIME — with conditional watch**

The threshold is 6–9 years away. The critical path (Class VI permitting, 24–36 months) needs to begin approximately 2028–2029 — 2–3 years from now. Current inaction is correct.

**Conditional watch:** The Section 232 solar tariff decision expected late June 2026 could meaningfully alter the solar LCOE trajectory. If tariffs are imposed, utility-scale US solar costs increase, pushing the $30/MWh threshold further right. If tariffs are not imposed or are narrow in scope, the 2032–2035 timeline may compress. Reassess proximity after the June 2026 decision.

**Second conditional watch:** If Plant 2 FID announces a capacity or cost structure significantly different from the base case (500K t/yr, ~$1B capex), it changes the co-location scale economics. The thesis requires 1M+ t/yr combined; if Plant 2 capex is dramatically lower, a faster path to 1M t/yr becomes available.

---

## Sequenced action plan

**Now–2028 (Monitor and pre-position):**
- Annual Lazard LCOE check (Q2 each year); update proximity assessment
- June 2026: assess Section 232 solar tariff decision impact
- Post Plant-2 FID: recalculate whether colocation economics change based on confirmed LR
- 2027–2028: Begin site selection analysis for non-Permian DAC/colocation candidate sites (low-cost activity, can be desk research)

**2028 (Begin long-lead items):**
- Begin Class VI permit pre-application work (site selection, geological assessment, injection test plan) — 3–6 months of prep before formal filing
- File Class VI permit application by mid-2028 (targeting 2030–2031 approval)
- Begin hyperscaler BD function build (12–18 months; target full operational capability by 2030)

**2029–2030 (Build in parallel with permitting):**
- Thermal integration engineering design phase
- Hyperscaler BD: establish relationships with Microsoft, Google, Amazon data center site selection teams
- Non-permian DAC site infrastructure: begin permitting and grid interconnection work (parallel with Class VI permitting)
- Board capital allocation request: ~$100–300M for first co-location site (once permit timeline is clear)

**2030–2032 (Execute on permit receipt):**
- Class VI permit received; begin injection well construction
- Non-Permian DAC site infrastructure construction
- Hyperscaler partner signed (land lease or JV for co-located data center)
- Thermal integration engineering complete; implementation begins

**2032+ (Operational):**
- Configuration executable when solar LCOE crosses $30/MWh threshold
- First co-located DAC + data center site operational

---

## Dependencies on other configuration transitions

- **plant2-30lr-gigascale-buildout:** Plant 2 FID and confirmed learning rate is a prerequisite for the colocation configuration to make sense at scale. If Plant 2 is delayed or cancelled, the 1M t/yr capacity assumption fails and the colocation thesis weakens.
- **dac-200-industrial-co2-supplier:** At $200/tonne DAC cost, the colocation configuration is more attractive — lower operational cost at the co-located site. The two configurations share the Class VI permitting investment.

---

## Risk: what breaks this configuration even after threshold is crossed

1. **Hyperscaler data center demand shift:** If AI compute demand shifts to nuclear, offshore wind, or other siting preferences before 2032, the demand for solar-co-located data center sites may not materialize as expected. Monitor Microsoft, Google, and Amazon data center siting announcements.

2. **Grid interconnection delays:** Non-Permian sites with good solar resources may face multi-year transmission interconnection queues (common in US Southwest). This adds time beyond the Class VI permitting timeline.

3. **Section 232 tariff severity:** If imposed at >25% on imported solar panels, utility-scale solar LCOE in the US increases enough to push the $30/MWh threshold to 2035–2040 rather than 2032–2035. This does not break the thesis but extends the timeline.

4. **DAC energy intensity improvement:** If Holocene's ~1,800 kWh/tonne target materializes (vs. current 2,650 kWh/tonne), the DAC operation uses less electricity — reducing the solar co-location benefit (less excess solar to sell to data centers). The colocation economics assume high energy demand at the DAC site.
