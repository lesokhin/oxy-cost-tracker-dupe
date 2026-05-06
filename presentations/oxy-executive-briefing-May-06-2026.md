---
marp: true
theme: gaia
class: invert
paginate: true
style: |
  section {
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 20px;
  }
  h1 { color: #E8A020; font-size: 36px; }
  h2 { color: #E8A020; font-size: 28px;
       border-bottom: 2px solid #E8A020;
       padding-bottom: 6px; }
  table { font-size: 16px; width: 100%; }
  th { background: #E8A020; color: #000; padding: 4px 10px; }
  td { padding: 4px 10px; }
  .cols { display: grid;
          grid-template-columns: 1fr 1fr;
          gap: 2rem;
          margin-top: 1rem; }
  .urgent::before { content: "⚠ "; color: #FF4444; }
  code { background: rgba(255,255,255,0.15);
         padding: 2px 6px; border-radius: 4px; }
---

# Oxy Cost Thresholds and Configuration Strategy

**Executive Briefing — May 2026**

Oxy Cost Factor Tracker | Confidential — Internal Use Only

*Nine simulations. Six transition plans. Three decisions.*

---

## Three thresholds are active — two require IT decisions to resolve

Three of Oxy's eight tracked cost thresholds are 🔴 Near or 🟡 Approaching today. The Nexus productization window closes October 2027 — every month of delay costs $7M NPV (Sim 08).

The IT operating model is where two of six configurations either become executable or are forfeited by inaction. The 45Q contract review must begin before the next Senate vote; IRS Notice 2026-1 safe harbor expires June 10, 2026.

---

## Two engines, eight cost bets — and the consequence of each crossing

| Engine | Factor | Current value | Threshold | Proximity | Consequence if crossed |
|---|---|---|---|---|---|
| Permian | LOE | $7.85/BOE Q1 2026 | $7.00/BOE | 🔴 Near | Nexus window opens; closes Oct 2027 (Sim 08) |
| Permian | WTI price | $71.93/bbl Q1 avg | $52/bbl | 🟢 Far | LCV funding exhausted; debt required (Sim 06) |
| LCV / DAC | 45Q credit | $180/tonne | $130/tonne | 🟡 Appr. | VCM must carry full revenue gap (Sim 09) |
| LCV / DAC | 45Q floor | $180/tonne | $85/tonne | 🟡 Appr. | STRATOS loss-making; triage activates (Sim 09) |
| LCV / DAC | Carbon credit | ~$300/tonne | $200/tonne | 🟡 Appr. | Pivot to CORSIA compliance buyers (Sim 07) |
| LCV / DAC | DAC cost | ~$450/tonne | $200/tonne | 🟢 Far | Industrial CO2 supplier viable at scale (Sim 02) |
| LCV / DAC | Solar LCOE | ~$60/MWh | $30/MWh | 🟡 Appr. | DAC energy ~$80/t; datacenter bundle viable (Sim 05) |
| LCV / DAC | Plant 2 capex | Pending FID | <$900M | ⚫ No data | >30% LR confirmed; $200/t in 2034 not 2042 (Sim 02) |

---

## From cost bet to action: the chain connecting data to decisions

```
Factor (current value)
  → Threshold (specific number)
    → Simulation (quantifies value at risk)
      → Configuration (new operating model)
        → OM Transition Plan (critical path, months)
          → Decision (owner, deadline)
```

**Example:** LOE $7.85/BOE → $7.00 floor → Sim 08 ($118M NPV, $7M/mo) → loe-7 (Nexus SaaS) → 18-month critical path → CEO Jackson / June 2026

The IT operating model is the rate-limiter: two configurations win or are forfeited by one architectural decision.

---

## Threshold status today — four factors require action now

| Factor | Current | Threshold | Proximity | Consequence if crossed | OM Plan |
|---|---|---|---|---|---|
| Permian LOE | $7.85/BOE | $7.00/BOE | 🔴 Near | Nexus window opens; closes Oct 2027 | ⚠ CRITICAL GAP |
| 45Q credit | $180/t | $130/t | 🟡 Appr. | VCM must carry full revenue gap | ⚠ SHOULD START NOW |
| 45Q floor | $180/t | $85/t | 🟡 Appr. | STRATOS loss-making; triage activates | ⚠ SHOULD START NOW |
| Carbon credits | ~$300/t | $200/t | 🟡 Appr. | VCM bilateral fails; pivot to CORSIA | ⚠ SHOULD START NOW |
| Solar LCOE | ~$60/MWh | $30/MWh | 🟡 Appr. | DAC energy ~$80/t; datacenter viable | ADEQUATE LEAD TIME |
| WTI | $71.93/bbl | $52/bbl | 🟢 Far | LCV needs debt; no FCF for buildout | N/A |
| DAC cost | ~$450/t | $200/t | 🟢 Far | Industrial CO2 supplier viable at scale | WAIT |
| Plant 2 | Pending FID | <$900M | ⚫ No data | >30% LR; $200/t in 2034 not 2042 | WAIT |

---

## Nine simulations — key quantified findings

| Sim | Key finding | Decision it informs |
|---|---|---|
| 01 | WTI is 99.6% of risk; 45Q shifts breakeven $0.4/bbl | Protect against WTI, not 45Q |
| 02 | 15% LR: $200/t by 2042; 30% LR: 2034 — 8-year gap | Plant 2 FID resolves LR uncertainty |
| 03 | Only 30% LR beats the 2038 45Q expiry clock | Accelerate Plant 2 to beat the clock |
| 04 | 45Q cut to $130 makes sequestration loss-making | 45Q protection is structural, not optional |
| 05 | Non-energy costs $291/t — solar alone cannot reach $200/t | Learning curve on capex is the lever |
| 06 | LCV capex floor: $57.4/bbl WTI covers base $400M | WTI is the LCV funding backstop |
| 07 | 3,000× CORSIA gap; STRATOS = 1 of 2 eligible projects | Enter compliance market now |
| 08 | $118M NPV; $7M/mo decay; closes Oct 2027 | Nexus decision: June 2026 |
| 09 | $1.05B peak risk; 8.3yr gap (15% LR, 2030 cut to $0) | Contract review before any Senate vote |

---

## ⚠ Three transitions that must start now — and the cost of delay

<div class="cols">
<div>

**loe-7: Nexus licensing**
LOE 🔴 Near — Q3–Q4 2026
⚠ CRITICAL GAP (18-mo path)

**45q-cut: EOR pivot**
45Q 🟡 — any legislative vote
⚠ SHOULD START NOW

**carbon-200: CORSIA pivot**
Credits 🟡 — ongoing VCM risk
⚠ SHOULD START NOW

</div>
<div>

Delay costs $7M/month NPV.
Competitors see the gap before
Oxy productizes. (Sim 08)

Contract review pre-vote is the
only leverage moment. Safe harbor
expires June 10. (Sim 09)

CORSIA Phase 3 mandatory 2027.
Late accreditation = no buyers
when VCM reprices. (Sim 07)

</div>
</div>

---

## ⚠ LOE $7.85/BOE → Nexus licensing: durable if decided now

Nexus licensing converts Oxy's LOE advantage into a managed-service product for Permian operators paying $10–14/BOE — a $3–7/BOE gap on a 100K BOE/day client.

The advantage is durable: predictive models train on 27,000-well Permian failure data that no competitor acquires without operating at comparable scale for years.

Sim 08: $118M NPV (base: 10 clients, $0.35/BOE fee); $7M NPV/month of delay; exclusive window closes October 2027.

OFS incumbents sell to operators, not for them. SLB/HAL have no incentive to share in operator economics — their model is software licenses, not gain-share. Replication takes 2–3 years minimum.

---

## ⚠ IT: The $118M NPV depends on one architectural decision

The $118M NPV (Sim 08) requires nexus-core-platform to move from single-tenant to multi-tenant SaaS — no capital allocation changes this without that decision first.

<div class="cols">
<div>

**Current state (blocking)**
`tenancy: single`
`external_api: false`
External revenue: $0
27,000-well edge inaccessible

</div>
<div>

**Required state**
`tenancy: multi-tenant-saas`
`external_api: versioned-stable`
External revenue: $118M NPV
Contractual SLOs per tenant

</div>
</div>

Critical path: Strategic decision (Month 0) → nexus-multi-tenant-architecture (18 months) = 18 months total

CEO Jackson must authorize by June 2026. $7M NPV/month erodes after October 2027. (Sim 08)

---

## ⚠ Carbon credit risk → CORSIA compliance pivot

When VCM pricing falls below $200/tonne, 1PointFive pivots from voluntary corporate buyers to CORSIA-mandated aviation compliance — airlines cannot opt out of Phase 3 from 2027.

Sim 07: 46,000 DAC credits today vs. 146–236M tonnes Phase 1 CORSIA demand — a 3,000× supply gap. STRATOS is one of two CORSIA-eligible DAC projects globally, covering 1.8–2.8% of annual mandatory demand.

Airlines face legal compliance obligations; corporate buyers (Microsoft paused April 2026) can walk away. CORSIA demand is legally certain through 2035+.

OM: ⚠ SHOULD START NOW — 12-month critical path. Month 0–1: submit ICAO accreditation application and appoint CORSIA BD lead.

---

## ⚠ 45Q at $180 → value at risk if cut

Sim 09: $1.05B peak value at risk — a 2030 cut to $0 destroys more value than any other scenario, when STRATOS is at full capacity with meaningful credit life remaining.

**Gap period — years until learning curve self-heals (cut to $0):**

| | 15% LR (base) | 30% LR (upside) |
|---|---|---|
| 2026 cut | 8.3yr gap | 4.3yr gap |
| 2030 cut | 4.3yr gap | 0.3yr gap |

Time reduces 45Q risk only if Plant 2 deploys and confirms >30% LR — at 15% base case, the 4.3-year gap persists even if the cut is delayed to 2030.

Month 0–1: offtake contract review (60 days, due now). Safe harbor expires June 10, 2026.

---

## 45Q contingency: the triage playbook must be shelf-ready

If 45Q drops below $85/tonne, STRATOS is structurally loss-making: reduce to 20–30% capacity, redirect all CO2 to EOR, halt growth capex, and offer a 1PointFive minority stake to share losses.

Sim 09 gap at $85/t: 3.8yr (2026 cut, 15% LR) → 0yr (2030 cut, 30% LR). Playbook is survivable if deployed before the 2028–2030 capacity peak.

OM: ⚠ SHOULD START NOW — write playbook now; do not execute. Decision threshold: invoke when any 45Q cut proposal reaches a Senate floor vote.

Sim 01: Permian FCF is the backstop — 45Q at $0 costs only $90M/yr, equivalent to a $0.4/bbl WTI move. At $70/bbl WTI, the upstream covers LCV losses through any gap period.

---

## Capital backstop: the WTI floor for LCV funding

Sim 06: Discretionary FCF = (WTI − $52) × $230M − $830M dividend.

| WTI | Discretionary FCF | LCV funding status |
|---|---|---|
| $52/bbl | $0 | Break-even pre-dividend |
| ~$55.6/bbl | ~$828M | Covers $830M annual dividend |
| $57.4/bbl | ~$1.24B | Dividend + base LCV capex ($400M) |
| $62.1/bbl | ~$2.32B | Dividend + growth LCV capex ($1,500M) |
| ~$70/bbl (Q1 2026) | ~$3.31B | All LCV options funded from operations |

Sim 01: 45Q variation shifts the breakeven by only $0.4/bbl — WTI is 99.6% of combined risk.

OxyChem sale Q4 2025 applied $3.1B to debt reduction; net debt now ~$12B, down from ~$15B.

---

## Plant 2 FID: the learning rate pivot that determines DAC timing

| LR scenario | $200/t crossing | $150/t crossing |
|---|---|---|
| 0% (no learning) | Never | Never |
| 7.7% (historical) | Beyond 2051 | Never |
| 15% LR (base case) | ~2042 | ~2047 |
| 30% LR (upside) | ~2034 | ~2036 |

Plant 2 capex vs. STRATOS $1.3B is the first real data point on the liquid-solvent learning curve — the difference between 15% and 30% LR is 8 years to $200/tonne (Sim 02).

Sim 05: non-energy costs are $291/tonne fixed — even at $0/MWh solar, total cost = $291/t. Solar + Holocene are necessary but not sufficient; the learning curve on capex must also compress.

OM: WAIT — but activate immediately on FID. Jackson (CEO June 1) is the signal.

---

## Configurations with adequate lead time: monitor, don't build yet

<div class="cols">
<div>

**solar-30: Datacenter colocation**
Threshold: solar LCOE $30/MWh
Proximity: 🟡 (2032–2035+)
ADEQUATE LEAD TIME
Start Class VI permit: 2028–2029
Critical path: 24–36 months
Miss window: no permit when
$30/MWh crosses; locked out.
Watch: Section 232 — late June 2026

</div>
<div>

**plant2-30lr: Gigascale buildout**
Threshold: Plant 2 <$900M capex
Proximity: ⚫ No data (FID pending)
WAIT — do not start
Activate: Day 1 after FID
Critical path: LR calculation
(Day 1) → tech licensing
program (12–18 months)
Miss window: licensing program
not ready for first buyers.
Watch: Jackson (CEO June 1)

</div>
</div>

---

## Business model ↔ IT operating model: not separate concerns for Oxy

For Oxy, the IT operating model is the rate-limiter — not the strategy.

`nexus-core-platform` has `tenancy: single` and `external_api: false`. Those two constraint fields block the entire $118M NPV Nexus licensing opportunity (Sim 08) — no capital allocation changes this without an architectural decision first.

STRATOS's 45Q MRV system is the foundation for CORSIA eligibility — extending it is a 9–12 month IT project. Not starting means no verified buyer base when VCM reprices below $200/tonne.

In both cases, the IT decision is the critical path item. The cost of making it is known; the cost of not making it is the full configuration value.

---

## Three decisions — nothing else matters this quarter

None require new capital. Each requires an owner and a start date.

| Decision | Deadline | Owner | Consequence of deferral |
|---|---|---|---|
| Nexus productization gate | June 2026 | CEO Jackson | Window closes Oct 2027; $118M foregone (Sim 08) |
| 45Q offtake contract review | Now — before any vote | LCV General Counsel | $1.05B exposed at any vote; safe harbor Jun 10 (Sim 09) |
| CORSIA BD function investment | Q3 2026 | LCV Commercial | Misses 2028 first compliance buyers (Sim 07) |

---

## Cost of inaction — specific, quantified, by decision

**Nexus (Sim 08):** $7M NPV per month of delay. If the decision is deferred to October 2027, $118M is foregone — the entire exclusive window gone before the product ships.

**45Q contracts (Sim 09):** $1.05B peak value at risk exposed on unprotected contracts during a gap after a 2030 cut to $0. The contract review takes 60 days and costs nothing.

**CORSIA BD (Sim 07):** STRATOS covers 1.8–2.8% of CORSIA annual mandatory demand but is one of two eligible projects globally. Late entry means competing for contracted capacity rather than establishing first-mover pricing terms.

---

## How this project tracks these bets going forward

Eight cost factors are monitored continuously from primary sources (Oxy earnings, EIA, Lazard, legislative filings, ICAO); each new data point triggers threshold proximity reassessment, configuration review, and OM plan refresh if proximity changes.

Three watch events in the next 90 days: IRS June 10 safe harbor expiration (45Q contract review trigger), Section 232 solar tariff decision (late June 2026), Q2 2026 earnings (LOE trajectory and Plant 2 FID signal).

Re-run this briefing when any of the following occurs: a threshold is crossed, Plant 2 FID is announced, or 45Q legislation advances to a Senate floor vote.

---

## Appendix A: Full threshold registry — none crossed as of May 2026

| Factor | Current value | Threshold | Proximity | Last assessed | Notes |
|---|---|---|---|---|---|
| Permian LOE | $7.85/BOE | $7.00/BOE | 🔴 Near | May 2026 | Q1 2026 actual; floor Q3–Q4 2026 |
| 45Q credit | $180/t | $130/t | 🟡 Appr. | May 2026 | Legislative proposals $36–130 circulating |
| 45Q floor | $180/t | $85/t | 🟡 Appr. | May 2026 | STRATOS structurally loss-making below this |
| Carbon credits | ~$300/t | $200/t | 🟡 Appr. | May 2026 | Microsoft pause Apr 2026; no resumption |
| Solar LCOE | ~$60/MWh | $30/MWh | 🟡 Appr. | May 2026 | Revised 2032–2035+; Section 232 tariffs |
| WTI crude | $71.93/bbl Q1 | $52/bbl | 🟢 Far | May 2026 | Q1 avg; May 6 spike to $95/bbl transitory |
| DAC cost | ~$450/t | $200/t | 🟢 Far | May 2026 | 15% LR → ~2042; 30% LR → ~2034 |
| Plant 2 capex | Pending FID | <$900M | ⚫ No data | Pending FID | First real LR data point |
| DAC energy | 2,650 kWh/t | 1,800 kWh/t | 🟢 Far | May 2026 | Holocene target; no public data yet |

---

## Appendix B: Simulation index

| Sim | Title | Key finding | Script |
|---|---|---|---|
| 01 | Dual failure | 45Q shifts breakeven $0.4/bbl; WTI 99.6% | 01_dual_failure.py |
| 02 | Learning rate | 15% LR: $200/t 2042; 30% LR: 2034 | 02_learning_rate.py |
| 03 | 45Q sunset race | Only 30% LR beats 2038 45Q clock | 03_45q_sunset_race.py |
| 04 | Demand squeeze | 45Q cut to $130 makes STRATOS loss-making | 04_demand_squeeze.py |
| 05 | Energy cost trap | Non-energy floor $291/t; solar insufficient | 05_energy_cost_trap.py |
| 06 | Capital starvation | LCV base capex floor: $57.4/bbl WTI | 06_capital_starvation.py |
| 07 | CORSIA supply gap | 3,000× gap; STRATOS = 1 of 2 eligible | 07_corsia_supply_gap.py |
| 08 | LOE competitive window | $118M NPV; $7M/mo; closes Oct 2027 | 08_loe_competitive_window.py |
| 09 | 45Q cut timing | $1.05B peak; 8.3yr gap (15% LR, 2030 cut) | 09_45q_cut_timing.py |
