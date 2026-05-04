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

Oxy Cost Factor Tracker | Confidential

---

## Three of seven thresholds require decisions before Q3 2026

Three of seven Oxy cost thresholds are near their values today.

Each requires an operating model transition that takes longer to build than the time to crossing.

Two are gated by IT architectural decisions — not capital commitments.

All three need an owner and a start date assigned before Q3 2026.

---

## Seven cost bets sit inside Oxy's dual-engine model

| Engine | Cost bet | Current value | Threshold | Proximity |
|---|---|---|---|---|
| Permian upstream | LOE falls to automation floor | $7.77/BOE | $7.00/BOE | 🔴 Near |
| Permian upstream | WTI stays above all-in breakeven | $71.93/bbl Q1 avg | $50/bbl | 🟢 Far |
| LCV / DAC | 45Q credit survives at sequestration value | $180/tonne | $130/tonne | 🟡 Appr. |
| LCV / DAC | Carbon credit buyers stay above floor | ~$300/tonne | $200/tonne | 🟡 Appr. |
| LCV / DAC | DAC cost falls via learning curve | ~$450/tonne | $200/tonne | 🟢 Far |
| LCV / DAC | Solar removes DAC energy cost floor | $60/MWh | $30/MWh | 🟡 Appr. |
| LCV / DAC | Plant 2 confirms learning rate | Pending FID | <$900M capex | ⚫ No data |

---

## Cost bets have thresholds; thresholds unlock configurations

```
[Cost bet embedded in business model]
             ↓
[Threshold: specific value where economics change]
             ↓
[New configuration: asset / labor / capital assembly]
             ↓
[Operating model delta: what Oxy must build before crossing]
```

`LOE $7.00/BOE`     → Nexus licensing        18–24 months to launch
`45Q <$130/tonne`   → CO2-EOR pivot           60-day contract review
`Credits <$200/t`   → Compliance pivot        12–18 months to CORSIA

---

## Threshold status today — three require action now

| Factor | Current | Threshold | Proximity | Consequence if crossed |
|---|---|---|---|---|
| Permian LOE | $7.77/BOE | $7.00/BOE | 🔴 Near | Automation floor; Nexus licensing viable |
| 45Q credit | $180/tonne | $130/tonne | 🟡 Appr. | VCM must carry the full revenue gap |
| 45Q credit | $180/tonne | $85/tonne | 🟡 Appr. | STRATOS structurally loss-making |
| Carbon credits | ~$300/tonne | $200/tonne | 🟡 Appr. | VCM bilateral model uneconomic |
| Solar LCOE | $60/MWh | $30/MWh | 🟡 Appr. | Datacenter bundle viable (2032–2035+) |
| WTI price | $71.93/bbl | $50/bbl | 🟢 Far | Upstream FCF cannot fund LCV |
| WTI price | $71.93/bbl | $40/bbl | 🟢 Far | Permian operations stressed |
| DAC cost | ~$450/tonne | $200/tonne | 🟢 Far | Industrial CO2 supply viable |
| DAC cost | ~$450/tonne | $150/tonne | 🟢 Far | Self-financing on 45Q alone |
| DAC energy | 2,650 kWh/t | 1,800 kWh/t | 🟢 Far | Holocene target; energy floor lifted |
| Plant 2 capex | Pending FID | <$900M | ⚫ No data | >30% learning rate confirmed |

---

## ⚠ Three operating model transitions that must start now

<div class="cols">
<div>

**LOE → $7.00/BOE (floor ~Q3 2026)**
Nexus must become a multi-tenant product.
Lead time: 18–24 months. Threshold: ~2 quarters.
IT architecture decision is the critical path.

**Carbon credits → $200/tonne**
Microsoft pause is live — no resumption announced.
CORSIA Phase 3 mandatory aviation starts 2027.
Lead time: 12–18 months to CORSIA eligibility.

</div>
<div>

**45Q credit → $130/tonne**
Senate proposals at $36–130/tonne circulating.
60-day contract review must precede any vote.
Lead time: 60 days. No capital required.

**Two configurations can wait:**
Solar/datacenter (threshold revised: 2032–2035+).
Plant 2 licensor model (wait for FID data).

</div>
</div>

---

## ⚠ LOE floor: Nexus becomes an external licensing product

At $7.00/BOE Oxy LOE vs. $10–14/BOE Permian average, the gap is $3–7/BOE. For a 100,000 BOE/day operator, that is $110–255M/year in potential savings.

**Revenue model:** $0.20–0.50/BOE managed service fee or 20% gain-share on LOE reduction. At 10 mid-sized Permian clients: $70–220M/year at 60–70% margins.

**Why durable:** Nexus predictive models train on real failure data from 27,000 Oxy wells. Competitors cannot replicate that dataset without operating at comparable scale for years.

**Why OFS incumbents cannot respond quickly:** SLB and Halliburton have generic oilfield software — not a Permian-trained system at Oxy's density. Their response takes 2–3 years to build.

---

## ⚠ IT decision: Nexus must go multi-tenant to generate external revenue

Nexus generates $0 or $70–220M/year in external revenue based on one IT architectural decision.

| Capability | Lead time | Critical path? | Status |
|---|---|---|---|
| Multi-tenant architecture + customer data isolation | 18–24 months | Yes — all other work blocks on this | Not started |
| External API design + documentation | 12 months | No | Not started |
| SaaS security architecture + penetration testing | 12 months | No | Not started |
| Customer success + support function | 12 months | No | Not started |
| Commercial licensing framework | 6 months | No | Not started |

---

## ⚠ Carbon credits: pivot from voluntary buyers to mandated buyers

When VCM pricing falls below $200/tonne, Oxy pivots 1PointFive from ESG corporate buyers to legally obligated compliance buyers. CORSIA Phase 3 mandatory aviation compliance begins 2027 — airlines cannot opt out.

**Why durable against pure-play DAC:** Climeworks and Heirloom have no EOR backstop — CORSIA pricing ($100–200/tonne) is existential for them. Oxy bridges the transition with Permian FCF; they cannot.

**Leading indicator:** Microsoft — estimated 80–90% of high-durability CDR volume — paused all new carbon removal purchases in April 2026. No resumption as of May 2026.

**Revenue floor:** CORSIA cannot replace full VCM volume in early years. It maintains operations while VCM recovers or capture costs fall toward $200/tonne.

---

## ⚠ IT decision: extending STRATOS MRV to CORSIA costs 12 months — start now

Extending STRATOS's 45Q MRV system for CORSIA is incremental — not a greenfield build.

| Capability | Lead time | Critical path? | Status |
|---|---|---|---|
| CORSIA registry accreditation + ICAO eligibility review | 12–18 months | Yes — confirms whether STRATOS credits qualify | Not started |
| Government procurement BD (sovereign buyer cultivation) | 12–18 months | Yes | Not started |
| CORSIA-compatible MRV documentation (IT extension) | 12 months | No | Not started |
| Article 6.4 Paris mechanism registration | 18–24 months | No | Not started |
| Fixed-price compliance contract legal framework | 6–9 months | No | Not started |

---

## ⚠ 45Q EOR pivot: a defensive floor, not a growth strategy

If 45Q drops below $130/tonne, captured CO2 redirects from geological sequestration to EOR. Combined revenue: $85/tonne 45Q-EOR + $60–80/tonne oil uplift at $60/bbl = $145–165/tonne.

This is a defensive reconfiguration — it preserves STRATOS operations through a policy shock. It does not create new competitive advantage; it prevents a policy cut from being fatal to LCV operations.

**The asymmetry:** A 45Q cut to $85/tonne is existential for Climeworks and Heirloom. For Oxy, it is a revenue model adjustment. The Permian upstream is the hedge that pure-play DAC operators do not have.

**Legislative status:** Proposals at $36–130/tonne circulating; OBBBA preserved $180/tonne July 2025. No Senate floor vote scheduled as of May 2026.

---

## ⚠ The 60-day contract review must precede any 45Q vote

The EOR pivot takes 3–6 months to execute once triggered. The physical infrastructure is ready — 1,600 miles of CO2 pipeline connects STRATOS to EOR fields today.

Six offtake contracts — Microsoft, Amazon, Airbus, AT&T, JPMorgan, Bain — contain modification rights and penalty structures governing CO2 redirection. A full review takes ~60 days.

This review must exist before a 45Q vote — not after. Once a cut is enacted, every counterparty's legal team activates simultaneously.

Oxy's position is strongest before the cut — counterparties cannot predict whether it will occur. **Current status:** Physical infrastructure ready. Contract review: not yet initiated.

---

## Two configurations that can wait — but their clocks are running

<div class="cols">
<div>

**Plant 2 → >30% learning rate**
Threshold: <$900M capex vs. STRATOS $1.3B
Proximity: ⚫ No data — FID pending
DOE $500M grant restored April 18.
Jackson (LCV head) becomes CEO June 1.

If LR >30%: Oxy licenses tech + runs EPC.
Revenue: $50–100M license fee per plant.
**Wait for FID. Start OM 1–2 months after.**

</div>
<div>

**DAC cost → <$200/tonne**
Threshold: ~$450/tonne today → $200/tonne
Proximity: 🟢 Far (~2032–2037)

At $200/tonne, the CO2 pipeline becomes a merchant distribution asset. Oxy sells industrial CO2 at $150–250/tonne — no VCM required.

**Begin industrial CO2 buyer relationships ~2029.** Pipeline moat: no competitor can replicate.

</div>
</div>

---

## Solar + datacenter colocation: urgency revised to 2029–2030

**Configuration:** Oxy bundles DAC + solar for hyperscalers as a single infrastructure services contract. At $30/MWh solar, DAC energy cost drops to ~$80/tonne, making the bundle competitive.

**Timeline revised.** Projected $30/MWh by 2028; revised to 2032–2035+ after Q4 2025 cost reversal. Installed costs rose +11–14% YoY: Section 232 tariffs, AD/CVD at 375–652% on SE Asian cells.

With a 2032 threshold and 24–30 month lead time, OM transition starts 2029–2030. The original "start now" urgency no longer applies.

**Watch:** Class VI permitting in Virginia/Arizona — file in 2028. Hyperscaler BD — begin 2029. Monitor solar tariff quarterly for signs of reversal.

---

## For Oxy, the IT operating model is the business model

Oxy's competitive advantages are encoded in operational data and software. Two of the three urgent configurations are gated by IT architectural decisions, not capital commitments.

**Nexus:** The single-tenant → multi-tenant decision is the gate between $0 and $70–220M/year in external revenue. The LOE performance gap has no commercial expression without the IT architecture change.

**Compliance pivot:** The 45Q MRV system built for STRATOS is the foundation for CORSIA eligibility — extending it is an IT project. Not starting means no qualified buyer base when VCM reprices.

For both: the IT decision is the critical path item. The cost of making it is known. The cost of not making it is the full value of the configuration.

---

## Three decisions — nothing else is on this slide

None require capital — each requires an owner and a start date.

| Decision | Deadline | Consequence of deferral |
|---|---|---|
| Fund Nexus multi-tenant architecture | Now — LOE floor ~Q3 2026 | 18–24 months late; competitors see the gap before Oxy monetizes it |
| Begin CORSIA eligibility review + gov't BD | Now — Microsoft pause live | No qualified buyer base when VCM falls below $200/tonne |
| Complete 1PointFive offtake contract review | Before any 45Q Senate vote | EOR pivot delayed; Oxy negotiates from weakest position post-cut |

---

## What deferral costs, in specific terms

**Nexus:** The $3–7/BOE LOE gap closes as competitors improve. Entering market 18–24 months late means $70–220M/year of foregone revenue for each year of delay.

**CORSIA:** Airlines select suppliers before 2027 mandatory compliance begins. Starting eligibility mid-2026 qualifies Oxy; starting 2027 means missing the window when aviation demand is most legally certain.

**Contract review:** Six counterparties activate simultaneously post-cut; Oxy negotiates from a weakened position. The review is 60 days, costs nothing, and Oxy's leverage is highest pre-cut.

---

## This system surfaces decisions before thresholds cross — not after

**Eight cost factors are monitored continuously** from primary sources: Oxy earnings, EIA, Lazard, legislative filings. When proximity changes, the relevant configuration and OM readiness table in `thresholds.md` are updated.

**Decision handoff:** When lead time exceeds time to threshold, the system surfaces the required decision — owner, deadline, consequence of deferral — before the crossing, not after. Next update: Oxy Q1 2026 earnings (May 5–6) for LOE actual and Plant 2 FID guidance.

---
<!-- _class: invert -->

## Appendix: Full threshold registry — none crossed as of May 2026

| Factor | Current value | Threshold | Proximity | Notes |
|---|---|---|---|---|
| DAC capture cost | ~$450/tonne | $200/tonne | 🟢 Far | ~4–6 doublings at 15% LR; ~2032–2037 |
| DAC capture cost | ~$450/tonne | $150/tonne | 🟢 Far | Removes VCM dependency; ~2035–2040 |
| 45Q credit | $180/tonne | $130/tonne | 🟡 Appr. | Proposals at $36–130/tonne circulating |
| 45Q credit | $180/tonne | $85/tonne | 🟡 Appr. | Structural loss-making at STRATOS cost |
| Permian LOE | $7.77/BOE | $7.00/BOE | 🔴 Near | Q4 2025 actual; Q1 2026 pending May 5 |
| WTI crude | $71.93/bbl Q1 avg | $50/bbl | 🟢 Far | Hormuz supply shock; ~$100 spot |
| WTI crude | $71.93/bbl Q1 avg | $40/bbl | 🟢 Far | Permian operating breakeven |
| Solar LCOE | ~$60/MWh | $30/MWh | 🟡 Appr. | Revised to 2032–2035+ from 2028–2030 |
| Plant 2 capex | Pending FID | <$900M | ⚫ No data | DOE grant restored Apr 18; FID unannounced |
| Carbon credits | ~$300/tonne | $200/tonne | 🟡 Appr. | Microsoft pause Apr 2026; no resumption |
| DAC energy intensity | 2,650 kWh/t | 1,800 kWh/t | 🟢 Far | Holocene pilot; no public data confirmed |
