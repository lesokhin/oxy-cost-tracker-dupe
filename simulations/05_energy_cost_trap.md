# Simulation 5: Energy Cost Trap

## What it tests
Whether the physical energy floor prevents the $200/t and $150/t cost targets
from being achievable, regardless of learning rate progress on non-energy costs.

At 2,650 kWh/tonne and $60/MWh, energy alone costs $159/tonne — leaving only
$41/t for all non-energy costs to hit $200/t. This makes $200/t geometrically
implausible without either cheaper solar or lower energy intensity (Holocene).

## Variables
- **x-axis**: Solar LCOE ($/MWh, unsubsidized US)
- **y-axis**: DAC energy intensity (kWh/tonne)
- **Left panel**: Energy cost component only
- **Right panel**: Total estimated DAC cost (energy + $291/t non-energy residual)

## Two contour lines (right panel)
The $150/t and $200/t contour lines show the (LCOE, intensity) combinations where
total DAC cost exactly equals the threshold. Points below-left of each contour
are achievable; points above-right are not.

## Key insight
At current values ($60/MWh, 2,650 kWh/t), total cost is ~$450/t. Reaching $200/t
requires moving both left (cheaper solar) AND down (lower intensity). The
$30/MWh solar threshold alone is insufficient without Holocene delivering
~1,800 kWh/t — both improvements are needed simultaneously.

## Updating
When Holocene performance data is first disclosed, update `CURRENT_INTENSITY`
and `HOLOCENE_TARGET` in `05_energy_cost_trap.py`. This is the highest-priority
parameter update for this simulation.

## Results

*Run: May 2026. NON_ENERGY_COST=$291/t (held fixed). Formula: total cost = (LCOE × intensity / 1,000) + $291/t.*

**Current state:**
- Energy cost: $60/MWh × 2,650 kWh/t ÷ 1,000 = **$159/t**
- Non-energy cost: **$291/t** (capital amortization, reagents, labor, overhead)
- Total: **$450/t** (consistent with STRATOS estimate)

**Energy cost at key scenario combinations:**

| Solar LCOE | Intensity | Energy cost | Total cost |
|---|---|---|---|
| $60/MWh (current) | 2,650 kWh/t (current) | $159/t | $450/t |
| $30/MWh (threshold) | 2,650 kWh/t (current) | $80/t | $371/t |
| $30/MWh (threshold) | 1,800 kWh/t (Holocene target) | $54/t | $345/t |
| $20/MWh (extreme) | 1,200 kWh/t (chart minimum) | $24/t | **$315/t** |

**Why the $200/t and $150/t contours do not appear in the chart:**
The $200/t total cost contour requires: energy cost ≤ $200 − $291 = **−$91/t** — a negative energy cost, which is physically impossible. The same is true for the $150/t target. With non-energy costs held fixed at $291/t, neither threshold is achievable through any combination of solar price and energy intensity improvement alone.

**Key finding:** The energy cost trap is real but the binding constraint is non-energy costs, not energy costs. Even eliminating energy cost entirely ($0/MWh) would leave total cost at $291/t — above $200/t. Reaching the $200/t threshold requires non-energy costs to fall through the learning curve (capital cost amortization, reagents, labor — all of which scale down with capacity doublings). Solar + Holocene are necessary but not sufficient; they must arrive simultaneously with sufficient plant buildout to compress non-energy costs.

## Run
```bash
python simulations/05_energy_cost_trap.py
```
