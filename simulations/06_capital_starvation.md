# Simulation 6: Capital Starvation

## What it tests
The oil price at which Oxy runs out of discretionary FCF to fund LCV growth.
The upstream is not just an independent business — it is the capital source
for the DAC buildout. If oil falls, LCV capex gets cut first.

## Variables
- **x-axis**: WTI price scenarios ($35–$85/bbl)
- **Bars**: Discretionary FCF after sustaining capex and dividend
- **Reference lines**: Four LCV capex options ($100M through $1,500M/yr)

## Key thresholds
Formula: Discretionary FCF = (WTI − $52) × $230M − $830M dividend

| WTI | Discretionary FCF | LCV funding status |
|---|---|---|
| $85/bbl | +$6,760M | All four LCV options sustainable |
| $75/bbl | +$4,460M | All four LCV options sustainable |
| $70/bbl | +$3,310M | All four LCV options sustainable (Q1 2026 average) |
| $65/bbl | +$2,160M | All four LCV options sustainable |
| $62/bbl | +$1,530M | Growth ($1,500M) barely fundable |
| $60/bbl | +$1,010M | Minimum, base, and aggressive fundable |
| $55/bbl | −$140M | Deficit — no LCV option fundable without external capital |
| $52/bbl | −$830M | Dividend-only deficit; no FCF before dividend |
| $45/bbl | −$2,440M | Deep deficit; upstream itself stressed |

## Interpretation
The bar chart shows whether the green bar clears each horizontal reference line.
When the bar falls below a capex line, that level of LCV investment requires
either debt, asset sales, or DOE grant funding — not operational cash flow.

## Limitations
Does not model Oxy's ~$10B in debt capacity (Berkshire backstop), DOE grants
($650M for South Texas Hub), or the possibility of selling a stake in 1PointFive.
These are additional funding sources that extend the runway beyond what this
FCF-only model shows.

## Results

*Run: May 2026. Formula: Discretionary FCF = (WTI − $52) × $230M − $830M dividend.*

**WTI thresholds for each LCV funding level:**

| LCV capex option | Min WTI to fund from operations |
|---|---|
| Minimum ($100M) — STRATOS ops only | **$55.6/bbl** |
| Base ($400M) — STRATOS + Plant 2 early work | **$57.4/bbl** |
| Aggressive ($800M) — Plant 2 full buildout | **$59.1/bbl** |
| Growth ($1,500M) — Plant 2 + Plant 3 start | **$62.1/bbl** |

Threshold calculation: WTI = $52 + (DIVIDEND + LCV_option) / $230M per $/bbl

**Current position (Q1 2026 average ~$70-72/bbl):**
Discretionary FCF at $70: (70 − 52) × 230 − 830 = **+$3,310M/yr** — all four LCV options are fundable from operations with significant margin. The Q1 2026 band ($65–75/bbl, shown as green band in chart) fully covers Growth-level LCV investment.

**Supply shock context (May 6 close: $95/bbl):**
At $95: (95 − 52) × 230 − 830 = **+$9,060M** — exceptional discretionary capacity. If sustained, this would accelerate Plant 2 funding. Iran deal framework suggests supply shock is transitory; planning should use Q1 average, not May close.

**Key finding:** Oxy's LCV program is not capital-starved at current oil prices. The constraint is not FCF — it is operating model readiness and FID decision-making. Oil would need to fall below ~$59/bbl (sustained) before Plant 2 buildout requires non-operational funding sources. The Berkshire relationship and $10B+ debt capacity extend the threshold further.

## Run
```bash
python simulations/06_capital_starvation.py
```
