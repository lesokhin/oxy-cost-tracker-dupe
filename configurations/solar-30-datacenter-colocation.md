# Behind-the-meter power and carbon removal bundle for hyperscalers

## Trigger threshold
**Factor:** Solar LCOE (utility-scale US)
**Threshold value:** <$30/MWh
**Current proximity:** 🟡 Approaching ($58–60/MWh as of 2025; timeline revised to 2030–2033+ — trend reversed in 2024–2025 due to financing costs and tariffs)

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
| Solar LCOE reaches <$30/MWh | Mixed | Trend reversed in 2024–2025 (financing costs, tariffs); now 2030–2033+ timeline; directionally likely but timing extended |
| Holocene energy intensity reduction (<1,800 kWh/tonne) | Fragile | No public performance data; critical for cost economics |
| Hyperscaler demand for long-term contracted DAC removal | Mixed | Microsoft paused new carbon removal purchases April 2026 (data center emissions +23.4% YoY; recalibrating); existing 1PointFive deal intact but new pipeline at risk; structural demand thesis intact but near-term demand signal weakened |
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

---
*Created: May 2026*
*Last updated: 2026-05-03*
*Triggered by: Pre-emptive — solar $30/MWh threshold not yet crossed; timeline extended to 2030–2033+*
