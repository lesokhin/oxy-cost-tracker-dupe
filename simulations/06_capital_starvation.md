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
| WTI | Discretionary FCF | LCV funding status |
|---|---|---|
| $85/bbl | ~$4.4B | All LCV options sustainable |
| $70/bbl | ~$1.1B | Base and minimum sustainable |
| $60/bbl | ~$-1.7B... | Wait — at $52 breakeven: (60-52)×230-830 = 1840-830 = $1,010M | Minimum and base sustainable |
| $55/bbl | ~$185M | Minimum ($100M) only |
| $52/bbl | ~$-830M | No discretionary FCF before dividend |
| $45/bbl | ~$-2.4B | Upstream itself is stressed |

## Interpretation
The bar chart shows whether the green bar clears each horizontal reference line.
When the bar falls below a capex line, that level of LCV investment requires
either debt, asset sales, or DOE grant funding — not operational cash flow.

## Limitations
Does not model Oxy's ~$10B in debt capacity (Berkshire backstop), DOE grants
($650M for South Texas Hub), or the possibility of selling a stake in 1PointFive.
These are additional funding sources that extend the runway beyond what this
FCF-only model shows.

## Run
```bash
python simulations/06_capital_starvation.py
```
