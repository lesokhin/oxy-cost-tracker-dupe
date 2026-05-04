---
id: dac-200-industrial-co2-supplier
trigger:
  factor: dac-capture-cost
  threshold: 200
  unit: $/tonne
  proximity: far

requires_capabilities:
  - id: industrial-co2-sales
    status: not-started
    lead_time_months: "12-18"
    critical_path: false
    build_or_acquire: build
  - id: co2-liquefaction-operations
    status: not-started
    lead_time_months: "18-24"
    critical_path: true
    build_or_acquire: build

it_requires:
  - id: co2-commodity-trading-system
    name: CO2 commodity sales, scheduling, and logistics platform
    current_state: none
    required_state: commodity-sales-management-system
    critical_path: false
    lead_time_months: "12"
    changes:
      - Customer contract management and invoicing
      - CO2 delivery scheduling and pipeline capacity allocation
      - Quality certification tracking (food-grade, industrial-grade)
      - Integration with liquefaction operations systems
  - id: co2-quality-monitoring
    name: Continuous CO2 purity and quality monitoring for industrial delivery
    current_state: capture-verification-only
    required_state: customer-grade-quality-assurance
    critical_path: false
    lead_time_months: "9-12"
    changes:
      - In-line analyser integration at delivery points
      - Certificate of analysis generation per delivery
      - Customer-facing quality reporting portal

om_readiness: not-started
decision_gate: none
start_transition_by: "2029"
notes: >
  DAC threshold ~2032-2037. No urgency for operating model transition today.
  Commercial relationship-building with industrial CO2 buyers (qualifying Oxy
  as a supplier, understanding specs and reliability requirements) should begin
  ~2029. IT systems lead time of 12-18 months means engineering can start ~2030.
---

# Oxy as merchant CO2 supplier to industrial emitters

## Trigger threshold
**Factor:** DAC capture cost (liquid solvent)
**Threshold value:** <$200/tonne
**Current proximity:** 🟢 Far ($450/tonne today)

## The cost assumption that breaks
Industrial CO2 has historically been sourced from natural byproduct streams — ammonia plants, ethanol fermentation, natural gas processing — at $30–80/tonne delivered. At $450/tonne, DAC-sourced CO2 cannot compete for any industrial application. At $200/tonne, DAC CO2 is still more expensive than byproduct CO2, but for industries that need *guaranteed, location-flexible, year-round* CO2 supply — food and beverage carbonation, enhanced greenhouse agriculture, concrete curing, chemical feedstocks — the premium may be acceptable. Below $150/tonne, DAC CO2 becomes directly cost-competitive with some byproduct sources in geographies where those sources are scarce or unreliable.

## The new configuration
Oxy stops treating CO2 as a waste product to be disposed of (sequestration) or a production input (EOR) and starts treating it as a *merchant commodity* sold to industrial buyers at a margin. The 1,600-mile CO2 pipeline network becomes a distribution asset rather than a cost center. DAC plants are sited not just for geology and solar access but for proximity to industrial CO2 demand clusters.

### Assets deployed
- Existing CO2 pipeline network (1,600 miles) — the distribution moat; no competitor can replicate in under a decade
- STRATOS and subsequent DAC plants — the production asset
- Class VI injection sites — retained for sequestration volumes that don't find industrial buyers; 45Q credit still applies
- Carbon Engineering / Holocene IP — the production technology

Assets to add: CO2 compression and liquefaction capacity at pipeline termini for non-pipeline industrial customers; storage buffer capacity for seasonal demand variation.

Assets to shed or de-emphasize: pure geological sequestration volumes that generate only 45Q credit revenue (lower value than industrial sales at >$200/tonne).

### Labor model
Adds a commercial function that does not exist today: industrial CO2 sales, contracts, and logistics. This is closer to a gas utility or commodity chemical sales team than anything in Oxy's current workforce. The operational model (DAC plant operations, pipeline management) is unchanged.

### Capital structure
No new DAC capex required beyond the existing buildout plan. Incremental capex is compression and liquefaction at delivery points — modest relative to plant construction. The revenue model shift (from credit sales to commodity sales) improves cash flow predictability because industrial contracts are typically longer-term and volume-committed than voluntary carbon market spot sales.

### Revenue model
Industrial CO2 sales at $150–250/tonne delivered (below current DAC cost, above byproduct market in constrained geographies). Revenue stacks with 45Q credit on sequestered volumes. Eliminates dependence on voluntary carbon market pricing and corporate ESG commitment durability.

## Why this wasn't viable before
At $450/tonne capture cost, selling CO2 as a commodity at $150–250/tonne is selling below cost. The only way to make the economics work is the 45Q credit subsidy on sequestered volumes, which requires giving the CO2 to geology, not to industrial buyers. The configuration becomes viable when capture cost drops below delivered industrial price — which requires the threshold to be crossed.

## Incumbent blindspot
Existing industrial CO2 suppliers (Air Products, Linde, Air Liquide) source from byproduct streams with near-zero marginal cost of production — their cost structure is built around distribution and compression, not capture. They cannot produce CO2 at scale independent of the industrial processes that generate it as a byproduct. Oxy's DAC plants produce CO2 with no dependency on a co-located industrial process, making supply location-flexible and volume-scalable in ways byproduct sources are not.

The 1,600-mile pipeline network is the hard-to-replicate asset. Industrial gas companies distribute by truck and cylinder for small volumes, or by dedicated pipeline for large anchored customers. A merchant pipeline network serving multiple customers across a geography is a 30-year infrastructure build that no competitor is positioned to start today.

## What it requires to be true

| Dependency | Solid / Fragile | Reason |
|---|---|---|
| DAC cost reaches <$200/tonne | Fragile | Requires 4–6 capacity doublings at 15% LR; Plant 2 capex will clarify |
| Industrial buyers accept DAC-sourced CO2 premium | Fragile | Some industries require traceable, certified CO2; others are price-only buyers |
| Permian CO2 pipeline network reaches industrial demand centers | Solid | Network already exists; extension capex is incremental |
| 45Q credit still available for sequestered volumes | Fragile | Political risk; sequestration volumes provide the credit backstop |
| Holocene energy intensity reduction materializes | Fragile | No public performance data yet; critical for reaching $200/tonne |

## Incumbent response
- **E&P competitors:** No position in CO2 distribution; cannot respond without decades of pipeline construction
- **Pure-play DAC companies (Climeworks, Heirloom):** No pipeline infrastructure; would need to distribute by truck or build their own networks — prohibitively expensive at current scale
- **Industrial gas companies (Air Products, Linde):** Could attempt to build DAC capacity, but lack the geological sequestration infrastructure and Permian Basin position that gives Oxy the 45Q credit backstop during the transition

## Stress test
The configuration breaks if: (a) byproduct CO2 supply expands significantly (reducing industrial buyer willingness to pay premium), (b) industrial customers develop internal carbon capture rather than buying merchant CO2, or (c) the 45Q credit is eliminated before DAC cost reaches industrial parity, removing the sequestration revenue backstop that subsidizes the transition period.

## Judgment call
The moat is the distribution infrastructure, not the DAC technology itself. A competitor with better DAC technology but no pipeline network cannot serve dispersed industrial CO2 buyers cost-effectively. Oxy's technology is the production asset; the pipeline is the competitive advantage.

The fragility is timing: this configuration requires DAC cost to fall while 45Q credit survives, a simultaneous condition that is not guaranteed.

## Operating model delta

### Capabilities to build or acquire

| Capability | Build / Acquire / Partner | Lead time | Status |
|---|---|---|---|
| Industrial CO2 sales and contracting | Build (new commercial function) | 12–18 months | Not started |
| CO2 quality certification for food/beverage grade | Partner (third-party certifier) | 6–12 months | Not started |
| CO2 liquefaction and compression at pipeline termini | Build (capital project) | 18–24 months | Not started |
| Industrial customer logistics and scheduling | Build (operations function) | 12 months | Not started |
| Offtake contract legal and pricing frameworks | Build (legal/commercial) | 6 months | Not started |

### Capabilities to unwind or redeploy
The sequestration operations team partially shifts focus: instead of maximizing volumes injected into Class VI wells, they balance flows between industrial delivery and sequestration based on relative economics. The carbon credit sales function (currently selling to corporate voluntary buyers) expands to include industrial commodity buyers — a different customer type with different purchasing criteria (price and reliability over certification premium).

### Transition timeline
**Minimum lead time before threshold:** 18–24 months. Liquefaction infrastructure is the long-lead item — it requires permitting, engineering, and construction that cannot be compressed. Commercial and legal functions can be stood up in 6–12 months but need the physical infrastructure to follow.
**Operating model readiness:** Not started
**Critical path item:** Capital decision to build liquefaction capacity at Permian pipeline termini. This is an irreversible commitment that must be made before industrial customers will sign supply contracts, and before contracts are signed there is no revenue to justify the capex. Classic chicken-and-egg requiring Oxy to move first.

### The readiness gap
DAC cost is currently $450/tonne — roughly 4–6 capacity doublings from the $200/tonne threshold. At current deployment pace that is approximately 2032–2037, providing 6–11 years of lead time. The operating model transition is not urgent today. However, the commercial relationship-building with industrial CO2 buyers (qualifying Oxy as a supplier, understanding their specs and reliability requirements) should begin 2–3 years before the threshold to ensure contracts are ready to sign when economics arrive. That clock should start around 2029.

---
*Created: May 2026*
*Last updated: May 2026*
*Triggered by: Pre-emptive — DAC $200/tonne threshold not yet crossed*
