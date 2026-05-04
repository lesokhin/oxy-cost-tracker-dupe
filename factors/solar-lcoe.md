# Solar LCOE (Utility-Scale US)

## Why this matters for Oxy
Solar is the primary energy source for STRATOS (145MW dedicated installation) and will be for subsequent DAC plants. At 2,650 kWh/tonne energy intensity, the solar LCOE directly sets the energy cost floor for DAC. At $60/MWh, energy costs ~$159/tonne. If solar reaches $30/MWh, energy drops to ~$80/tonne — below this level the energy input is no longer the binding constraint on DAC economics.

## Threshold
**Value:** $30/MWh (utility-scale, unsubsidized US)
**Meaning:** DAC energy cost falls to ~$80/tonne; combined with even modest capture cost improvement, the $100/tonne DOE target becomes physically achievable
**Direction:** Falling (long-run 24% learning rate historically)

## Current trajectory
**Latest value:** ~$58–60/MWh unsubsidized (2025; Lazard 18th Edition range $38–78/MWh, avg ~$58; LBNL 2025 report avg $60/MWh)
**With ITC/PTC:** ~$41/MWh (LBNL 2025); $20–45/MWh range (Lazard)
**3-year trend:** Rose from ~$45/MWh (2021 post-IRA low) to ~$80/MWh (2022), fell to ~$53/MWh (2023), then rose again to ~$60/MWh (2024). **Trend has reversed**: LBNL 2025 reports LCOE rose +13% YoY in 2024 driven by higher financing costs and capex. Q2 2025 installed costs up another +4% YoY due to April 2025 tariffs on Chinese modules.
**Long-run learning rate:** 24% per doubling of cumulative capacity (PMC/NREL 2022) — not currently manifesting in LCOE; macro factors dominating
**Estimated time to $30/MWh:** Previously 2028–2030; revised to 2030–2033+ after trend reversal in 2024. May need further revision to 2032–2035+ given Q4 2025 acceleration: installed costs up +11–14% YoY driven by Section 232 metal tariffs and AD/CVD on SE Asian cells. Module prices rose another +12% in Q1 2026. Section 201 safeguards expired Feb 7, 2026, but remaining tariff stack (301, AD/CVD, potential 232) keeps cost pressure elevated. Rate normalization and tariff removal remain the key variables for resuming the decline.

## Threshold proximity
🟡 Approaching — current ~$60/MWh is 2x the $30/MWh threshold. **Caution:** the trend has reversed; cost rose in 2024 and early 2025 due to financing costs and tariffs. The previously assumed 2028–2030 timeline for $30/MWh now looks optimistic. Progress requires either rate normalization, tariff removal, or a resumption of supply-curve learning rate effects.

## Data log

| Date | Value | Source | Reference | Type |
|---|---|---|---|---|
| 2010-01-01 | ~$230/MWh | NREL historical | PMC 2022 study | actual |
| 2020-01-01 | ~$34/MWh | NREL | PMC 2022 study | actual |
| 2022-01-01 | ~$80/MWh | Lawrence Berkeley Lab | LBNL Utility Solar 2025 slides | actual |
| 2024-01-01 | ~$60/MWh (unsubsidized) | Lazard | Lazard LCOE 2025 | actual |
| 2024-01-01 | ~$41/MWh (with ITC) | Lazard | Lazard LCOE 2025 | actual |
| 2024-01-01 | ~$60/MWh (unsubsidized); ~$41/MWh (with ITC or PTC) | LBNL Utility-Scale Solar 2025 Edition | emp.lbl.gov/utility-scale-solar (pub. Oct 2025) | actual — +13% YoY from 2023 $53/MWh; driven by financing costs |
| 2025-06-01 | ~$38–78/MWh unsubsidized (avg ~$58/MWh); ~$20–45/MWh with PTC | Lazard LCOE+ 18th Edition | lazard.com/media/eijnqja3/lazards-lcoeplus-june-2025.pdf (pub. Jun 2025) | actual |
| 2025-06-01 | $1.11/Wdc fixed-tilt; $1.25/Wdc single-axis tracking (Q2 2025 installed cost, +4% YoY) | SEIA / Wood Mackenzie Solar Market Insight Q3 2025 | seia.org/research-resources/solar-market-insight-report-q3-2025/ | actual — YoY increase driven by April 2025 10% baseline tariff on Chinese modules |
| 2025-Q4 | $1.18/Wdc fixed-tilt (+11% YoY); $1.35/Wdc single-axis (+14% YoY) — installed cost. Cost reversal accelerated in H2 2025. Drivers: Section 232 tariffs raised domestic metal costs +35% (steel, copper, aluminum); electrical/structural equipment +60% YoY; EPC overhead +40% YoY; labor +15% YoY. Full-year 2025 US utility-scale installations: 34.7 GWdc, down 16% YoY. | SEIA / Wood Mackenzie Solar Market Insight 2025 Year in Review | seia.org/research-resources/solar-market-insight-report-2025-year-in-review/ (pub. Mar 11, 2026) | actual |
| 2026-Q1 | Median US module price $0.28/W (+12% from early 2025; new elevated baseline). Mono PERC: $0.275/W. TOPCon: $0.285/W. US-assembled with imported cells: $0.36/W. FEOC-compliant premium: +4.9%. Section 201 safeguard tariffs expired Feb 7, 2026. AD/CVD on SE Asian cells: Cambodia 652%, Thailand 375%, Vietnam 396%, Malaysia 34%. Section 232 on polysilicon/derivatives still under investigation (not yet enacted). | Anza Quarterly / pv magazine USA | pv-magazine-usa.com/2026/04/03/u-s-solar-module-prices-face-upward-pressure-as-trade-risks-and-feoc-rules-dominate-q1-2026/ (pub. Apr 3, 2026) | actual |

## Notes and caveats
- STRATOS's 145MW solar installation locks STRATOS's energy cost at 2025 solar economics. Future plants benefit from cheaper solar; STRATOS does not unless its PPA is renegotiated.
- Track US utility-scale specifically; China solar (now ~$391/kW installed) is not directly applicable to US economics.
- Energy intensity reduction (Holocene target: ~1,800 kWh/tonne) matters as much as LCOE reduction. Both factors together determine the energy cost per tonne at future plants.

## Related factors
- `dac-capture-cost.md` — solar LCOE directly determines the energy cost component of DAC
