# Simulation 4: Demand Squeeze

## What it tests
The combined revenue floor: what happens when voluntary carbon credit prices
fall at the same time 45Q is cut. These are partially correlated — a hostile
legislative environment also tends to reduce corporate ESG urgency.

Microsoft's April 2026 purchase pause is a live signal that voluntary demand
is not guaranteed at current volumes.

## Variables
- **x-axis**: Carbon credit market price ($/tonne, DAC-quality)
- **y-axis**: 45Q geologic credit ($/tonne)
- **Output**: Net LCV economics per tonne (revenue minus STRATOS cost)

## Key interpretation
The breakeven contour shows the minimum (45Q + carbon credit) combination
that covers $450/t STRATOS cost. Any point below-left of that line is
loss-making. The current position (45Q $180, credit $300) is well into positive
territory; movement toward the bottom-left corner is the stress direction.

Note: This simulation shows sequestration-mode economics only. EOR pivot
provides a partial revenue floor not shown here — see Simulation 1 for the
combined picture including EOR backstop.

## Results

*Run: May 2026. STRATOS_COST=$450/t. Net = 45Q + carbon credit − $450/t.*

**Current position (45Q=$180, credit=$300):**
- Net per tonne: $180 + $300 − $450 = **+$30/t**
- At 500,000 t/yr nameplate: **+$15M/yr**
- Current position is narrow positive territory — $30/t margin on $450/t cost base (6.7% margin)

**Breakeven line:** 45Q + credit = $450/t (diagonal from top-left to bottom-right of chart)

**Key coordinates on the breakeven line:**

| 45Q | Min credit price to break even |
|---|---|
| $180 (current) | $270/t |
| $130 (corporate offtake dependency threshold) | $320/t |
| $85 (structural loss threshold) | $365/t |
| $0 | $450/t |

**Stress scenarios at current credit ($300/t):**

| 45Q cut to | Net per tonne | Annual impact at 500K t/yr |
|---|---|---|
| $180 (current) | +$30/t | +$15M/yr |
| $130 | **−$20/t** | −$10M/yr |
| $85 | −$65/t | −$32.5M/yr |
| $0 | −$150/t | −$75M/yr |

**Key finding:** At current credit pricing ($300/t), a 45Q cut to $130 already makes sequestration mode loss-making. The margin is thin enough that even a modest credit price decline (credit falls to $270/t with 45Q intact) crosses the breakeven line. This simulation shows sequestration-only economics; the EOR backstop (Simulation 1) provides a partial floor not captured here.

## Run
```bash
python simulations/04_demand_squeeze.py
```
