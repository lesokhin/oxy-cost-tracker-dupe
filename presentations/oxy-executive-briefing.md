---
marp: true
theme: gaia
class: invert
paginate: true
style: |
  section {
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 28px;
  }
  h1 { color: #E8A020; font-size: 42px; }
  h2 { color: #E8A020; font-size: 34px;
       border-bottom: 2px solid #E8A020;
       padding-bottom: 8px; }
  table { font-size: 22px; width: 100%; }
  th { background: #E8A020; color: #000; padding: 6px 12px; }
  td { padding: 6px 12px; }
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

Oxy Cost Factor Tracker | Confidential

---

## Three decisions cannot wait; three can

Seven cost thresholds determine which business configurations are viable for Oxy. Three are within striking distance today.

Each of those three requires an operating model transition with a lead time longer than the time remaining to the threshold.

Deferring these decisions does not avoid them — it ensures Oxy is building the operating model after the threshold has crossed, not before.

The LOE automation floor ($7.00/BOE) is now 11% away. The 45Q legislative risk is live. The carbon credit market lost its largest buyer in April 2026.

---

## Seven cost bets sit inside Oxy's dual-engine model

| Engine | Cost bet | Current value | Threshold | Proximity |
|---|---|---|---|---|
| Permian upstream | LOE falls to automation floor | $7.77/BOE | $7.00/BOE | 🔴 Near |
| Permian upstream | WTI stays above all-in breakeven | $71.93/bbl Q1 avg | $50.00/bbl | 🟢 Far |
| LCV / DAC | 45Q credit survives at $180/tonne | $180/tonne | $130/tonne | 🟡 Appr. |
| LCV / DAC | Carbon credit buyers stay above floor | ~$300/tonne | $200/tonne | 🟡 Appr. |
| LCV / DAC | DAC cost falls via learning curve | ~$450/tonne | $200/tonne | 🟢 Far |
| LCV / DAC | Solar removes DAC energy cost floor | $60/MWh | $30/MWh | 🟡 Appr. |
| LCV / DAC | Plant 2 confirms learning rate | Pending FID | <$900M capex | ⚫ No data |

---

## Cost bets have specific thresholds; thresholds unlock specific configurations

```
[Cost bet embedded in business model]
             ↓
[Threshold: the specific value where economics change]
             ↓
[New configuration: asset / labor / capital assembly that becomes viable]
             ↓
[Operating model delta: what Oxy must build before the threshold crosses]
```

`LOE → $7.00/BOE`       Nexus external licensing      18–24 months to launchable product
`45Q → <$130/tonne`     CO2-EOR pivot                  60-day contract review (must precede cut)
`Credits → <$200/tonne` Compliance market pivot         12–18 months to CORSIA eligibility

---

## Threshold status today — three require action now

| Factor | Current | Threshold | Proximity | Business consequence if crossed |
|---|---|---|---|---|
| Permian LOE | $7.77/BOE | $7.00/BOE | 🔴 Near | Automation floor; Nexus licensing viable |
| 45Q credit | $180/tonne | $130/tonne | 🟡 Appr. | VCM must carry the entire revenue gap |
| 45Q credit | $180/tonne | $85/tonne | 🟡 Appr. | STRATOS structurally loss-making |
| Carbon credits | ~$300/tonne | $200/tonne | 🟡 Appr. | VCM bilateral model uneconomic |
| Solar LCOE | $60/MWh | $30/MWh | 🟡 Appr. | Energy floor lifted; datacenter bundle viable |
| WTI price | $71.93/bbl | $50/bbl | 🟢 Far | Upstream FCF cannot fund LCV buildout |
| WTI price | $71.93/bbl | $40/bbl | 🟢 Far | Permian operations stressed |
| DAC capture cost | ~$450/tonne | $200/tonne | 🟢 Far | DAC self-sustaining without large subsidies |
| DAC capture cost | ~$450/tonne | $150/tonne | 🟢 Far | DAC self-financing with 45Q credit alone |
| DAC energy intensity | 2,650 kWh/t | 1,800 kWh/t | 🟢 Far | Holocene target; energy floor removed |
| Plant 2 capex | Pending FID | <$900M | ⚫ No data | >30% learning rate confirmed |

---

## ⚠ Three operating model transitions that must start now

<div class="cols">
<div>

**LOE → $7.00/BOE floor (~Q3 2026)**
Nexus is Oxy's operations platform — it becomes a licensable product when LOE hits the floor and the gap vs. Permian peers is large enough to monetize.
Lead time to launchable external product: 18–24 months. Floor arrives in ~2 quarters.

**Carbon credits → $200/tonne**
Microsoft paused all new carbon removal purchases in April 2026. CORSIA Phase 3 mandatory aviation compliance begins 2027 — the replacement buyer base.
Lead time to CORSIA eligibility: 12–18 months.

</div>
<div>

**45Q credit → $130/tonne**
Senate proposals at $36–130/tonne actively circulating. OBBBA preserved $180 in July 2025, but by a narrow Finance Committee margin.
The EOR pivot takes 3–6 months to execute once triggered — but the contract review must happen before a cut, not after.

**Two configurations can wait:**
Solar/datacenter colocation (threshold revised to 2032–2035+) and Plant 2 infrastructure licensing (wait for FID data).

</div>
</div>

---

## ⚠ LOE floor: Nexus becomes an external licensing product

At $7.00/BOE Oxy LOE vs. $10–14/BOE Permian industry average, the performance gap is $3–7/BOE — representing $110–255M/year in savings for a 100,000 BOE/day operator.

**Revenue model:** $0.20–0.50/BOE managed service fee or 20% gain-share on LOE reduction delivered. At 10 mid-sized operator clients: $70–220M/year at 60–70% margins.

**Why this is durable:** Nexus was built for Oxy's own operations. Its predictive maintenance models are trained on actual failure data from 27,000 wells. A competitor cannot replicate this dataset without operating at scale for years — and has no reason to share it externally once they have it.

**Why OFS incumbents cannot respond quickly:** SLB, Halliburton, and Baker Hughes have generic oilfield software — not a system trained on high-density Permian unconventional production at Oxy's scale. Building a comparable training dataset takes longer than the monetization window.

---

## ⚠ IT decision: Nexus is single-tenant — that must change to monetize it

**The business consequence this IT decision determines:** whether Nexus generates $0 or $70–220M/year in external licensing revenue.

Nexus (850 daily users, 27,000 wells) is built as internal single-tenant infrastructure. External commercialization requires one architectural decision: **single-tenant → multi-tenant**, with full data isolation between customers.

| Capability | Lead time | Critical path? | Status |
|---|---|---|---|
| Multi-tenant architecture + customer data isolation | 18–24 months | **Yes — all other work blocks on this** | Not started |
| External API design + documentation | 12 months | No | Not started |
| SaaS security architecture + penetration testing | 12 months | No | Not started |
| External customer success + support function | 12 months | No | Not started |
| Commercial/legal licensing framework | 6 months | No | Not started |

**Decision deadline:** The productization investment must be funded now. If deferred until LOE hits $7.00, Oxy will have demonstrated the capability to competitors before being able to monetize it.

---

## ⚠ Carbon credits: pivot from voluntary buyers to mandated buyers

When VCM bilateral pricing falls below $200/tonne, Oxy pivots 1PointFive's commercial model from ESG-motivated corporate buyers to legally obligated compliance buyers — CORSIA aviation compliance and Article 6.4 sovereign purchasing programs.

CORSIA Phase 3 begins mandatory compliance in 2027 for international aviation. Airlines cannot opt out; they select suppliers before the mandate begins.

**Why this configuration is durable:** Pure-play DAC operators (Climeworks, Heirloom) cannot survive the transition at CORSIA pricing ($100–200/tonne) — they have no EOR revenue backstop. Oxy can sustain operations through the VCM collapse because Permian FCF covers the gap. The competitive advantage is the ability to bridge the transition, not the compliance market access itself.

**Leading indicator now:** Microsoft — estimated 80–90% of high-durability CDR market by volume — paused all new carbon removal purchases in April 2026. No resumption announced as of May 2026.

---

## ⚠ IT decision: 45Q MRV is not CORSIA-compatible — close that gap now

**The business consequence this IT decision enables:** revenue continuity when the voluntary carbon market reprices below $200/tonne.

STRATOS's existing 45Q MRV infrastructure is the foundation — but CORSIA and Article 6.4 require different documentation formats, registries, and audit chains. Extending the existing system is not a greenfield build, but it requires a decision to start.

| Capability | Lead time | Critical path? | Status |
|---|---|---|---|
| CORSIA registry accreditation + ICAO eligibility review | 12–18 months | **Yes — confirms whether STRATOS credits qualify** | Not started |
| Government procurement BD (sovereign buyer cultivation) | 12–18 months | Yes | Not started |
| CORSIA-compatible MRV documentation (IT extension of 45Q system) | 12 months | No | Not started |
| Article 6.4 Paris mechanism registration | 18–24 months | No | Not started |
| Fixed-price compliance contract legal framework | 6–9 months | No | Not started |

**First action:** Confirm CORSIA eligibility for STRATOS-specific credits (West Texas geography, geological storage, specific MRV protocol). This is a legal question, not a capital commitment — but it gates every subsequent step.

---

## ⚠ 45Q contingency: the EOR pivot is a floor, not a strategy

If 45Q drops below $130/tonne, captured CO2 redirects from geological sequestration to Enhanced Oil Recovery. Combined revenue: $85/tonne 45Q-EOR credit + $60–80/tonne incremental oil uplift at $60/bbl WTI = $145–165/tonne — below STRATOS's ~$450/tonne capture cost, but survivable with Permian FCF covering the operating loss.

This is a defensive reconfiguration. It preserves Oxy's ability to keep STRATOS operating through a policy shock that would force pure-play DAC operators to shut down. It does not create new competitive advantage.

**The asymmetry that matters:** A 45Q cut to $85/tonne is existential for Climeworks and Heirloom — they have no EOR backstop. For Oxy, it is a revenue model adjustment. The dual-engine model exists precisely to create this asymmetry.

**Legislative status:** Proposals at $36–130/tonne circulating; no Senate floor vote scheduled; OBBBA preserved $180/tonne in July 2025.

---

## ⚠ The 60-day legal review that must precede any 45Q vote

The EOR pivot takes 3–6 months to execute once triggered. The physical infrastructure is already in place — the 1,600-mile CO2 pipeline connects STRATOS to EOR fields today.

The blocking item is not operational. It is contract renegotiation: existing offtake agreements with Microsoft, Amazon, Airbus, AT&T, JPMorgan, and Bain & Company each contain modification rights, termination clauses, force majeure provisions, and penalty structures.

These must be understood before CO2 volumes can be redirected. A full legal review of all 1PointFive offtake contracts takes approximately 60 days.

This review must exist before a 45Q vote — not after. Once a cut is enacted, every counterparty's legal team activates simultaneously. Oxy's negotiating position is strongest before the cut, when counterparties cannot predict whether it will occur.

**Current status:** Physical infrastructure in place. Offtake contract review: not yet initiated.

---

## Two configurations that can wait — but their clocks are running

<div class="cols">
<div>

**Plant 2 capex → >30% learning rate**
Threshold: Plant 2 capex <$900M vs. STRATOS $1.3B
Proximity: ⚫ No data — FID not yet announced
Positive context: DOE $500M grant restored April 18, 2026; Jackson (former LCV head) becoming CEO June 1

If learning rate exceeds 30%, Oxy restructures 1PointFive as a technology licensor and EPC contractor. Revenue: $50–100M license fee + 10–15% EPC margin + $20–30M/year O&M per plant at scale.

**Wait for FID. Start operating model transition immediately after if LR ≥30% confirmed.** Lead time: 12–18 months post-FID.

</div>
<div>

**DAC cost → <$200/tonne**
Threshold: ~$450/tonne today → $200/tonne
Proximity: 🟢 Far (~4–6 capacity doublings; ~2032–2037)

When capture cost reaches $200/tonne, the 1,600-mile Permian CO2 pipeline becomes a merchant distribution asset. Oxy sells DAC CO2 as a commodity to industrial buyers at $150–250/tonne — no voluntary carbon market required.

**Do not start the operating model transition yet.** Begin commercial relationship-building with industrial CO2 buyers in ~2029. The pipeline network is the moat — no competitor can replicate it, so first-mover urgency is lower than for time-sensitive configurations.

</div>
</div>

---

## Solar + datacenter colocation: urgency revised from 2026 to 2029

**Configuration:** Oxy co-locates DAC plants with hyperscaler data centers — selling bundled power + carbon removal as a single infrastructure services contract. At $30/MWh solar, energy cost falls to ~$80/tonne, making the bundle competitive against separate power and carbon purchases.

**Timeline revised.** Solar was projected to reach $30/MWh in 2028. The revised projection is 2032–2035+ following the 2024–2025 cost reversal: Q4 2025 US utility-scale installed costs rose 11–14% YoY (Section 232 metal tariffs; AD/CVD on SE Asian cells at 375–652%; Q1 2026 module prices up 12%).

With a 2032 threshold and a 24–30 month lead time, operating model transition should start in **2029–2030**, not 2026. The original "start now" urgency no longer applies.

**Watch list:** Class VI permitting in Virginia/Arizona (36-month lead time) — file in 2028. Hyperscaler BD — begin in 2029. Monitor solar tariff trajectory quarterly for signs of resumption.

---

## For Oxy, IT and business model are not separate concerns

Oxy's competitive advantages are encoded in software and operational data. Two of the three urgent configurations require IT architectural decisions — not capital commitments — that determine whether the advantage is monetizable.

**Nexus:** The IT decision (single-tenant → multi-tenant architecture) is the gate between "internal cost reduction tool" and "$70–220M/year external revenue stream." This is not an operations decision or a finance decision — it is an IT architectural commitment with a quantified business consequence.

**Compliance pivot:** The existing 45Q MRV infrastructure is the foundation for CORSIA eligibility. Extending it to CORSIA-compatible documentation is an IT extension, not a greenfield build. But it requires a decision to start — one that is not currently underway.

For both configurations, the IT decision is the critical path item. The cost of the decision is known. The cost of not making it is the full value of the configuration.

---

## Three decisions — nothing else is on this slide

| Decision | Deadline | Consequence of deferral |
|---|---|---|
| Fund Nexus productization (multi-tenant architecture decision) | Now — LOE floor arrives ~Q3 2026 | 18–24 months late to market; Oxy demonstrates the capability to competitors before being able to monetize it |
| Begin CORSIA eligibility review and government BD | Now — Microsoft pause is live | Oxy reaches the $200/tonne credit threshold without a qualified alternative buyer base; VCM becomes the only channel at the moment it has failed |
| Complete offtake contract legal review (60 days) | Before any 45Q Senate vote | 45Q cut enacted; EOR pivot blocked by unknown contract terms; Oxy negotiates from a weakened position under time pressure |

None of these decisions require capital. Each requires an owner and a start date.

---

## What deferral costs, in specific terms

**Nexus productization:** The data moat (27,000 wells of failure data) is most valuable when Oxy's LOE gap vs. peers is largest. That gap is $3–7/BOE today. It closes as competitors also improve. Starting productization after the floor is reached means entering the market 18–24 months late into a window that closes as the gap closes. The revenue lost is $70–220M/year for each year of delay.

**Compliance pivot:** CORSIA airlines select suppliers before 2027. The CORSIA eligibility review takes 12–18 months. Starting mid-2026 gives a narrow window to be ready. Starting in 2027 means Oxy is not a qualified supplier at the moment aviation compliance demand becomes legally mandated — the exact moment demand is most certain.

**Contract review:** After a 45Q vote, every counterparty's legal team activates simultaneously. Oxy's negotiating position is stronger before a cut — post-cut, counterparties know Oxy's economics are stressed and will extract concessions on modification terms and penalties. The 60-day review costs nothing to initiate and removes this exposure.

---

## How this project tracks these bets going forward

**Eight cost factors are monitored continuously.** Each has a data log, a threshold registry, and a proximity assessment updated from primary sources (Oxy earnings, EIA, Lazard, legislative filings). When proximity changes, the relevant configuration file is reviewed and the operating model readiness table in `thresholds.md` is updated.

**The decision handoff works like this:** The tracking system detects when lead time has been exceeded by time remaining to threshold. It surfaces the specific decision required — owner, deadline, consequence of deferral — before the threshold crosses, not after. The three decisions on the prior slide were surfaced by this system. The next earnings cycle (Oxy Q1 2026, May 5–6) will update the LOE and Plant 2 FID data.

---
<!-- _class: invert -->

## Appendix: Full threshold registry — May 2026

| Factor | Current value | Threshold | Proximity | Notes |
|---|---|---|---|---|
| DAC capture cost | ~$450/tonne | $200/tonne | 🟢 Far | 4–6 doublings at 15% LR; ~2032–2037 |
| DAC capture cost | ~$450/tonne | $150/tonne | 🟢 Far | Removes VCM dependency; ~2035–2040 |
| 45Q credit | $180/tonne | $130/tonne | 🟡 Appr. | Proposals at $36–130/tonne circulating |
| 45Q credit | $180/tonne | $85/tonne | 🟡 Appr. | Structural loss-making at STRATOS cost |
| Permian LOE | $7.77/BOE | $7.00/BOE | 🔴 Near | Q4 2025 actual; Q1 2026 pending May 5 |
| WTI crude price | $71.93/bbl Q1 avg | $50/bbl | 🟢 Far | Hormuz supply shock at ~$100 spot |
| WTI crude price | $71.93/bbl Q1 avg | $40/bbl | 🟢 Far | Permian operating breakeven |
| Solar LCOE | ~$60/MWh | $30/MWh | 🟡 Appr. | 2032–2035+ revised; cost reversal in 2024–25 |
| Plant 2 capex | Pending FID | <$900M | ⚫ No data | DOE grant restored Apr 18; FID unannounced |
| Carbon credits | ~$300/tonne | $200/tonne | 🟡 Appr. | Microsoft pause Apr 2026; no resumption |
| DAC energy intensity | 2,650 kWh/t | 1,800 kWh/t | 🟢 Far | Holocene pilot 10 t/yr; no public data |

*Crossed thresholds: None as of May 2026*
