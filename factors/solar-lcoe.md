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
**Estimated time to $30/MWh:** Previously 2028–2030; now likely 2030–2033+ given trend reversal. Rate environment and tariff removal are the key variables.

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

## Notes and caveats
- STRATOS's 145MW solar installation locks STRATOS's energy cost at 2025 solar economics. Future plants benefit from cheaper solar; STRATOS does not unless its PPA is renegotiated.
- Track US utility-scale specifically; China solar (now ~$391/kW installed) is not directly applicable to US economics.
- Energy intensity reduction (Holocene target: ~1,800 kWh/tonne) matters as much as LCOE reduction. Both factors together determine the energy cost per tonne at future plants.

## Related factors
- `dac-capture-cost.md` — solar LCOE directly determines the energy cost component of DAC
