# DAC Plant 2 Capital Cost (vs. STRATOS)

## Why this matters for Oxy
Plant 2's capital cost relative to STRATOS ($1.3B for 500,000 t/yr) is the first real-world data point on the liquid-solvent DAC learning curve. Every cost projection in this project currently depends on an assumed 10–15% learning rate per capacity doubling — a figure derived from academic estimates and Climeworks' solid-sorbent experience, not from Oxy's own technology lineage. Plant 2 capex will reveal whether the actual liquid-solvent learning rate is above or below that range, changing every cost trajectory projection in `dac-capture-cost.md`.

## Threshold
**Value:** <$900M for 500,000 t/yr
**Meaning:** Implies >30% learning rate on capex per capacity doubling — significantly above base case; timeline to viability compresses materially
**Comparison:** STRATOS was $1.3B; Plant 2 at $900M = 31% reduction = ~30% learning rate per doubling
**Direction:** Pending — no FID yet as of May 2026

## Current status
**FID status:** Slipped — Q4 2025 earnings (Feb 18, 2026): "timing is not yet set"; previously guided for mid-2026 completion
**Candidate site:** South Texas DAC Hub at King Ranch, Kleberg County (pre-FEED stage; ADNOC/XRG evaluating up to $500M JV investment; DOE grant up to $650M; ~165 sq miles, up to 3B tonne CO2 storage capacity)
**Scale:** 500,000 t/yr (same nameplate as STRATOS Phase 2)
**Technology note:** Oxy acquired Holocene (April 2025, ~$100/tonne Google deal pre-purchase). First hybrid Holocene/CE DAC systems targeted Q3 2026. If incorporated into Plant 2, this is not a pure like-for-like comparison with STRATOS.

## Threshold proximity
⚫ No data — FID and capex not yet announced

## Data log

| Date | Data point | Source | Reference | Type |
|---|---|---|---|---|
| 2023-08-01 | Carbon Engineering acquired for $1.1B (IP + engineering) | Oxy press release | oxy.com | actual |
| 2023-08-01 | STRATOS total capex: ~$1.3B | Multiple sources | interestingengineering.com | actual |
| 2025-05-16 | South Texas DAC Hub: XRG evaluating up to $500M JV investment; DOE grant up to $650M | Oxy press release | oxy.com | actual |
| 2025-Q3 | Plant 2 target: FID planned, completion by mid-2026 | Oxy Q3 2025 earnings | Yahoo Finance | actual |
| 2026-04-02 | South Texas Hub in pre-FEED; STRATOS in final commissioning | FinancialContent | finterra article | actual |
| 2026-04-25 | Holocene Carbon acquired (liquid sorbent alternative chemistry) | EnkiAI | enkiai.com | actual |
| 2026-04-18 | DOE $500M grant for South Texas DAC Hub formally restored after "business-viability review." Energy Secretary Chris Wright confirmed funding retained; Hydrocarbons Geothermal and Energy Office to guide fund disbursement and project execution milestones. ~$450M of $500M total remains undisbursed. (Context: DOE internal list in Oct 2025 had flagged funding for "terminate" status.) | Carbon Credits / Carbon Herald | carboncredits.com/u-s-doe-restores-carbon-capture-hub-funding-texas-and-louisiana-projects-approved/ | actual (grant status) |
| 2026-05-01 | Oxy CEO Vicki Hollub to retire June 1, 2026; COO Richard Jackson named President and CEO. Jackson previously led Oxy's Low Carbon Ventures division — signals direct LCV strategy continuity at the CEO level. | Oxy press release / CNBC | oxy.com/news/news-releases/occidental-announces-ceo-succession/ | actual (leadership) |
| 2026-05-05 | No Plant 2 FID in Q1 2026 earnings. Management language: "plan to lower LCV spend as STRATOS ramps with Phase 1/Phase 2 commissioning in Q2." No Plant 2 FID timeline given on call. Status: still pre-FEED. Focus is on resolving Phase 1 non-tech facility issue and ramping Phase 2. FID timing remains unset ("timing not yet set" — first stated Q4 2025 earnings, Feb 18, 2026). | Oxy Q1 2026 earnings call, May 5, 2026 | fool.com/earnings/call-transcripts/2026/05/06/occidental-oxy-q1-2026-earnings-transcript/ | actual |

## What to watch for
When Plant 2 FID is announced, record:
1. Total capital cost ($M)
2. Nameplate capacity (t/yr CO2)
3. Cost per tonne of annual capacity ($M / t/yr) — this is the comparable metric to STRATOS
4. Implied learning rate: `LR = 1 - (Plant2_cost_per_tonne / STRATOS_cost_per_tonne)^(1/doublings)`
   - If same capacity (500K t/yr): doublings = 1; LR = 1 - (P2/P1)
   - STRATOS: $1,300M / 500,000 t/yr = $2,600/annual tonne
   - If Plant 2 = $900M / 500K = $1,800/annual tonne → LR = 1 - (1,800/2,600) = 30.8%
   - If Plant 2 = $1,100M / 500K = $2,200/annual tonne → LR = 1 - (2,200/2,600) = 15.4%
   - If Plant 2 = $1,200M / 500K = $2,400/annual tonne → LR = 1 - (2,400/2,600) = 7.7%

5. **Update `dac-capture-cost.md` and recalculate all cost projections immediately.**

## Notes and caveats
- The JV structure with ADNOC/XRG may affect what "Oxy's capex" means — need to record gross project cost AND Oxy's net equity share.
- DOE grant reduces Oxy's net cost but does not affect the engineering learning rate. Record gross capex for the learning curve calculation; record net to Oxy separately for financial analysis.
- Holocene technology (acquired 2025) may be incorporated into Plant 2 design — if so, this is not a pure like-for-like comparison with STRATOS. Note any technology changes in the Plant 2 design when FID documentation is available.

## Related factors
- `dac-capture-cost.md` — Plant 2 capex is the primary input to the learning rate update
