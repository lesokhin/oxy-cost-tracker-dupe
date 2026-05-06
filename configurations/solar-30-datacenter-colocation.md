---
id: solar-30-datacenter-colocation
trigger:
  factor: solar-lcoe
  threshold: 30
  unit: $/MWh
  proximity: approaching

requires_capabilities:
  - id: hyperscaler-bd-function
    status: not-started
    lead_time_months: "12-18"
    critical_path: false
    build_or_acquire: build
  - id: dac-plant-operations
    status: partial
    lead_time_months: "12"
    critical_path: false
    build_or_acquire: build
    notes: Needs full STRATOS operational track record before hyperscalers commit

it_requires:
  - id: class-vi-permits-non-permian
    name: EPA Class VI permits outside Permian Basin
    current_state: permian-only
    required_state: permits-in-datacenter-geographies
    critical_path: true
    lead_time_months: "24-36"
    changes:
      - Permitting applications filed in Virginia or Arizona in 2026
      - Geological survey and characterization in target geographies
      - Regulatory engagement with non-Texas EPA regional offices
  - id: thermal-integration-engineering
    name: Data center waste heat integration with DAC cycle
    current_state: none
    required_state: validated-thermal-integration-design
    critical_path: false
    lead_time_months: "18-24"
    changes:
      - Pilot-scale thermal integration test
      - Engineering spec for co-located plant design
      - Vendor qualification for heat exchange equipment
  - id: non-permian-dac-site-infrastructure
    name: IT infrastructure for non-Permian DAC sites
    current_state: permian-only
    required_state: repeatable-site-infrastructure-playbook
    critical_path: false
    lead_time_months: "12-18"
    changes:
      - Regional Azure presence for target geographies
      - Standardized DCS deployment package
      - Solar interconnection and EMS template

om_readiness: not-started
decision_gate: operational
start_transition_by: "2028-2029"
notes: >
  Solar threshold timeline revised from 2028-2030 to 2032-2035+ due to tariff-driven
  cost reversals (Section 232 metals, AD/CVD on SE Asian cells). Prior start_transition_by
  of 2026-Q2 was calibrated to the 2028 projection. With threshold now 2032-2035+,
  the 24-30 month lead time means the critical path items (Class VI permitting in
  non-Permian geographies, hyperscaler BD) should begin around 2028-2029, not immediately.
  CORSIA reconnaissance (Class VI permit in Virginia or Arizona) still warranted as
  low-cost option-building but not yet the primary urgency it was under the 2028 timeline.
---

# Behind-the-meter power and carbon removal bundle for hyperscalers

## Trigger threshold
**Factor:** Solar LCOE (utility-scale US)
**Threshold value:** <$30/MWh
**Current proximity:** 🟡 Approaching ($60/MWh today; projected 2032–2035+; prior 2028–2030 projection revised due to tariff-driven cost reversals)

## The cost assumption that breaks
Data center operators (Microsoft, Google, Amazon, Meta) face two simultaneous and growing constraints: they need massive quantities of low-cost, reliable power, and they need verified carbon removal to meet net-zero commitments. Currently these are purchased separately — power from utilities or PPAs, carbon credits from offset markets. The assumption that these must be separate purchases breaks when a single provider can offer both from the same physical infrastructure at a cost point that beats the sum of the two separate purchases.

At $60/MWh solar, the energy cost component of DAC is ~$159/tonne — too high to offer a bundled product at competitive total cost. At $30/MWh, energy drops to ~$80/tonne, and if Holocene chemistry reduces energy intensity to 1,800 kWh/tonne, the energy cost falls to ~$54/tonne. At that level, a combined power + carbon removal product becomes structurally attractive relative to a data center operator buying grid power separately and purchasing carbon credits separately.

## The new configuration
Oxy co-locates DAC plants with data center campuses, providing: (1) dedicated solar generation that powers both the data center and the DAC plant, (2) verified carbon removal credits from the DAC operation, and (3) potentially waste heat from data center operations to reduce DAC thermal energy requirements. The data center operator gets a single contract covering power and carbon — Oxy operates both the energy and the carbon infrastructure.

This is a different business than selling carbon credits into the voluntary market. It is a long-term infrastructure services contract with a hyperscaler, structured like a utility concession.

### Assets deployed
- DAC plant technology (Carbon Engineering / Holocene IP)
- Solar development capability (established through STRATOS 145MW installation)
- Carbon Engineering project development team (siting, permitting, construction)
- Class VI injection site access or geological sequestration partnerships near data center corridors (Virginia, Texas, Arizona, Iowa — major US data center clusters)

Assets to add: Data center thermal integration engineering capability; power purchase and energy management systems; project finance capability for large bilateral infrastructure deals.

Assets not needed: Existing Permian CO2 pipeline network (irrelevant to this configuration — data centers are not co-located with the Permian Basin at scale).

### Labor model
Requires a new business development function focused on hyperscaler relationships — people who can negotiate 10–20 year infrastructure contracts with Microsoft, Google, Amazon facilities teams. This is different from both oilfield commercial teams and carbon credit sales teams. The operational model (DAC plant + solar) is continuous with existing LCV operations.

### Capital structure
Each co-located DAC-plus-solar installation is a project-financed asset, similar to how large solar farms are financed. The hyperscaler provides a long-term offtake contract (power + carbon removal) that serves as the revenue contract for project financing. Oxy's balance sheet exposure is limited to equity in each project; debt is project-level against the offtake contract.

This is capital-light relative to Oxy's current DAC buildout model, where Oxy bears full balance sheet risk. The hyperscaler's creditworthiness backs the project debt.

### Revenue model
Bundled $/MWh + $/tonne contract, structured as a single monthly payment. The hyperscaler does not see two separate line items — they buy "clean power with carbon removal" as a unified product. Oxy's economics: power revenue at $35–50/MWh (above $30/MWh solar cost) plus carbon removal at $150–200/tonne (below current $300+ voluntary market price, but with near-zero counterparty risk vs. VCM spot market). 45Q credit on sequestered CO2 supplements the carbon revenue during the policy window.

## Why this wasn't viable before
At $60/MWh solar and $450/tonne DAC cost, the bundled product price would need to be ~$500+/tonne carbon equivalent to cover costs — far above what hyperscalers will pay when they can buy nature-based offsets at $10–50/tonne. The configuration becomes viable when solar gets cheap enough that the power component generates positive margin, subsidizing the carbon removal component's cost reduction, and the bundled price falls within range of hyperscaler willingness to pay for high-integrity removal.

The second enabler is hyperscaler demand maturation: Microsoft, Google, and Amazon have all made public commitments requiring carbon *removal* (not just offsets) by 2030–2050. As those deadlines approach and voluntary carbon market supply of high-integrity removal remains constrained, willingness to pay for long-term contracted DAC removal increases.

## Incumbent blindspot
- **Pure-play DAC companies** (Climeworks, Heirloom, Sustaera): No power generation capability; cannot offer the bundled product. Would need to partner with a solar developer for every project, adding transaction cost and complexity.
- **Solar developers / utilities** (NextEra, AES): No DAC technology or carbon sequestration capability; cannot offer the carbon removal component.
- **Hyperscalers building their own**: Possible but unlikely — Microsoft's investment in Helion (fusion) shows willingness to fund long-term energy bets, but operating physical carbon removal infrastructure is outside their core competence.

Oxy is the only entity with both (a) proprietary DAC technology and project development experience at scale and (b) large-scale solar installation experience (from STRATOS). The combination is not easily assembled by a competitor without years of development.

## What it requires to be true

| Dependency | Solid / Fragile | Reason |
|---|---|---|
| Solar LCOE reaches <$30/MWh | Mixed | Directionally likely but timing now 2032–2035+ (revised from 2028–2030); Section 232 polysilicon tariffs (decision pending late June 2026) and persistent AD/CVD stack are the current uncertainty; IEEPA tariffs voided Feb 2026 (partial relief) |
| Holocene energy intensity reduction (<1,800 kWh/tonne) | Fragile | No public performance data; critical for cost economics |
| Hyperscaler demand for long-term contracted DAC removal | Solid | All major hyperscalers have public removal commitments; demand is structural |
| Data center siting near viable CO2 sequestration geology | Mixed | Texas (good geology) and Virginia (data center hub, poor local geology) are the key test cases |
| 45Q credit survives to supplement carbon revenue | Fragile | Policy risk; configuration is viable without 45Q if DAC cost falls below $150/tonne |
| Waste heat integration feasible at data center design | Fragile | Requires engineering validation; could reduce thermal energy requirements by 20–30% |

## Incumbent response
- **E&P competitors:** No DAC technology, no solar capability, no hyperscaler relationships — no plausible response path
- **Utilities:** Could build solar for hyperscalers but cannot offer carbon removal; would need to partner with a DAC company, adding complexity and sharing margin
- **Industrial gas companies:** No DAC at scale, no solar; could not replicate on any near-term timeline

## Stress test
Configuration breaks if: (a) hyperscalers develop in-house DAC capability (low probability — requires geological sequestration access and operations at scale), (b) a lower-cost carbon removal technology (enhanced weathering, ocean alkalinity, BECCS) achieves scale before DAC cost falls enough (dilutes DAC premium), or (c) regulators do not certify co-located DAC-data center carbon removal as additional (if the data center's power demand drives the solar build, the CO2 removal may not qualify as additional under MRV frameworks).

## Judgment call
This is a genuine new configuration because it assembles two capabilities — solar project development and DAC operations — that no existing competitor has combined. The moat is not the DAC technology (which will eventually be replicated) but the *operational track record* of running DAC at scale, combined with solar development experience, at the moment hyperscalers need to sign 10–15 year contracts. Companies that have not operated a DAC plant by 2028 will not win long-term hyperscaler contracts — buyers will not accept first-of-kind risk on infrastructure with 10-year contract terms.

The timing dependency on solar reaching $30/MWh is the key variable. If that happens in 2028 as projected, and Holocene chemistry delivers on energy intensity, Oxy has a 2–3 year window before competitors can assemble comparable capabilities. That window is the configuration's durability.

## Operating model delta

### Capabilities to build or acquire

| Capability | Build / Acquire / Partner | Lead time | Status |
|---|---|---|---|
| Hyperscaler enterprise sales and BD | Build (senior hires from infrastructure / cloud sector) | 12–18 months | Not started |
| Data center siting and co-location engineering | Build / Partner (data center design firms) | 12 months | Not started |
| Thermal integration engineering (waste heat → DAC) | Build (R&D + engineering) | 18–24 months | Not started |
| Project finance for off-balance-sheet DAC-solar assets | Build (structured finance team) | 12 months | Not started |
| Long-term infrastructure contract legal framework | Build (specialist counsel) | 6 months | Not started |
| Class VI permitting near data center corridors (Virginia, Arizona) | Partner (local geological consultants) | 24–36 months | Not started |

### Capabilities to unwind or redeploy
The voluntary carbon market sales function — currently selling DAC credits bilaterally to corporate buyers — partially shifts to selling bundled infrastructure contracts to hyperscalers. These are different sales motions: VCM sales are relatively short-cycle, relationship-driven, and credit-focused; infrastructure contracts are 12–18 month sales cycles, facilities-team-driven, and reliability-focused. Some personnel will transition; others will not.

DAC plant siting criteria expand beyond Permian Basin geology. The current site selection model optimizes for CO2 storage geology, solar irradiance, and water availability in West Texas. The colocation model adds a new constraint: proximity to hyperscaler campus clusters (Northern Virginia, Phoenix AZ, central Iowa, central Texas). These geographies have different geology, different solar profiles, and different regulatory environments for Class VI permitting. A new siting playbook is required.

### Transition timeline
**Minimum lead time before threshold:** 24–30 months. Class VI permitting outside the Permian Basin is the long-lead item — regulators in Virginia and Arizona have less experience with geological CO2 sequestration than Texas, making permitting timelines less predictable. Hyperscaler sales cycles run 12–18 months from first contact to signed contract. Both must complete before a plant can be financed and constructed.
**Operating model readiness:** Not started
**Critical path item:** Class VI permit secured in at least one non-Permian data center geography. Without this, Oxy cannot credibly offer the configuration to hyperscalers — they need confirmed sequestration before committing to a 15-year contract.

### The readiness gap
**Timeline revision (May 2026):** The solar $30/MWh threshold has been revised from 2028–2030 to 2032–2035+ due to sustained tariff-driven cost reversals (Section 232 metal tariffs, AD/CVD on SE Asian cells, Section 232 polysilicon investigation pending). IEEPA tariffs were voided (Feb 2026) providing partial relief, but remaining tariff stack keeps cost pressure elevated. The prior urgency framing ("start operating model transition now — threshold 24 months away") no longer applies.

Revised posture: The 24–30 month lead time for Class VI permitting outside the Permian and hyperscaler BD means the operating model transition should begin around 2028–2029, not immediately. The one exception is CORSIA eligibility reconnaissance (confirming that STRATOS credits qualify for aviation compliance buyers) — this is a low-cost option-building activity that should continue regardless of solar timeline.

**Hyperscaler demand watch point:** The Microsoft carbon removal pause (April 2026, still in effect) reduces near-term hyperscaler demand urgency slightly. However, the long-term structural demand (Microsoft/Google/Amazon removal commitments) is unchanged — the pause is capital allocation behavior, not a revision to net-zero commitments. Hyperscaler BD engagement should begin as a light-touch relationship program in 2026–2027, intensifying as the solar threshold approaches in 2029–2030.

If Section 232 polysilicon tariffs are **not enacted** (presidential decision by late June 2026) and EIA's 43.4 GWdc 2026 deployment forecast materializes, the learning-curve decline could resume — potentially pulling the timeline back toward 2030. Watch the late-June 2026 Section 232 decision as a lead indicator for whether to revise this timeline again.

---
*Created: May 2026*
*Last updated: 2026-05-06*
*Triggered by: Pre-emptive — solar $30/MWh threshold not yet crossed*
