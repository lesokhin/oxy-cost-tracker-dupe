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

## Run
```bash
python simulations/05_energy_cost_trap.py
```
