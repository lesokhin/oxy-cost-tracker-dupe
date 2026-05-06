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

## Results

*Run: May 2026. Constants: STRATOS_COST=$450/t, capacity=500K t/yr, carbon credit=$300/t, FCF breakeven=$52/bbl, FCF scale=$230M/$/bbl.*

**Current position (WTI=$70, 45Q=$180):**
- Upstream FCF: (70 − 52) × $230M = **+$4,140M**
- LCV net: ($180 + $300 − $450) × 500,000 t = **+$15M**
- Combined P&L: **+$4.155B**

**Breakeven contour:**
At 45Q=$180, breakeven WTI ≈ $51.93/bbl. At 45Q=$0, breakeven WTI ≈ $52.33/bbl. Across the full 45Q range, the breakeven shifts by **$0.4/bbl** — the contour is nearly vertical. Upstream FCF dominates; 45Q policy has negligible effect on the overall breakeven.

**Stress scenarios:**

| WTI | 45Q | Upstream FCF | LCV net | Combined P&L |
|---|---|---|---|---|
| $70 | $180 | +$4,140M | +$15M | **+$4.2B** (current) |
| $70 | $130 | +$4,140M | −$10M | +$4.1B |
| $70 | $0 | +$4,140M | −$75M | +$4.1B |
| $52 | $180 | $0 | +$15M | +$15M |
| $50 | $180 | −$460M | +$15M | −$445M |
| $45 | $180 | −$1,610M | +$15M | −$1.6B |
| $40 | $0 | −$2,760M | −$75M | **−$2.8B** |

**Key finding:** The dual failure scenario (low WTI + low 45Q) is almost entirely a WTI story. Cutting 45Q from $180 to $0 costs ~$90M/yr — the equivalent of a $0.4/bbl WTI move. The model is not structurally sensitive to 45Q in isolation; it is highly sensitive to WTI crossing the $52/bbl FCF breakeven.

## Run
```bash
python simulations/01_dual_failure.py
```
