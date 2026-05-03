# Simulation 1: Dual Failure

## What it tests
The correlated downside: Oxy's upstream FCF compresses at the same time 45Q credit
is cut. The model currently treats these as independent factors; they are not —
a hostile legislative environment often coincides with low energy prices.

## Variables
- **WTI price**: $30–$90/bbl (x-axis)
- **45Q geologic credit**: $0–$180/tonne (y-axis)
- **Output**: Combined annual P&L ($B) — upstream FCF plus LCV net

## Key parameters (in `01_dual_failure.py`)
| Constant | Value | Source |
|---|---|---|
| `STRATOS_COST` | $450/t | `factors/dac-capture-cost.md` |
| `STRATOS_CAPACITY` | 500,000 t/yr | `factors/plant-2-capex.md` |
| `CARBON_CREDIT_PRICE` | $300/t | `factors/carbon-credit-pricing.md` |
| `EOR_CREDIT` | $85/t | `factors/45q-policy.md` (OBBBA) |
| `EOR_SLOPE` | $1.17/t per $/bbl | `factors/45q-cut-eor-pivot.md` |
| `FCF_BREAKEVEN` | $52/bbl | `factors/oil-price.md` |
| `FCF_SCALE` | $230M per $/bbl | Calibrated to Oxy guidance |

## How to interpret
The heatmap shows the combined Oxy P&L in green (positive) through red (negative).
The white contour line is the breakeven boundary. The four quadrants defined by
the two threshold lines (45Q = $130, WTI = $50) represent the four strategic
positions described in `configurations/45q-cut-eor-pivot.md` and
`configurations/45q-85-lcv-triage-and-option-preservation.md`.

## Run
```bash
python simulations/01_dual_failure.py
```
