# Simulations

Six stress tests for the Oxy cost factors model. Each simulation identifies a
multi-factor risk that single-threshold tracking misses.

## Dependencies

```
pip install numpy matplotlib
```

## Simulations

| # | File | Variables | Key question |
|---|---|---|---|
| 1 | `01_dual_failure.py` | WTI × 45Q | Where does upstream FCF fail to cover LCV losses simultaneously? |
| 2 | `02_learning_rate.py` | Plant 2 capex → learning rate | When does DAC cost cross $200/t and $150/t under each scenario? |
| 3 | `03_45q_sunset_race.py` | Learning rate × calendar year | Does DAC cost reach $150/t before the 45Q 12-year credit expires (~2038)? |
| 4 | `04_demand_squeeze.py` | Carbon credit price × 45Q | At what combined revenue collapse does STRATOS become structurally loss-making? |
| 5 | `05_energy_cost_trap.py` | Solar LCOE × energy intensity | Does the energy floor alone prevent reaching the $200/t and $150/t cost targets? |
| 6 | `06_capital_starvation.py` | WTI → discretionary FCF | At what oil price can Oxy no longer fund LCV growth from operations? |

## Run all

```bash
cd simulations
for f in 0*.py; do python "$f"; done
```

Output PNGs are written to `simulations/output/`.

## Shared utilities

`utils.py` — figure setup, color palette, save helper. All simulation files
import from it via `sys.path` insert; no installation required.

## Updating assumptions

Key model parameters are defined as named constants at the top of each file.
When factor files are updated with new data, update the matching constants:

| Constant | File | Source factor |
|---|---|---|
| `STRATOS_COST` | 01, 04 | `factors/dac-capture-cost.md` |
| `FCF_BREAKEVEN` | 01, 06 | `factors/oil-price.md` |
| `CARBON_CREDIT_PRICE` | 01, 04 | `factors/carbon-credit-pricing.md` |
| `CURRENT_LCOE` | 05 | `factors/solar-lcoe.md` |
| `CURRENT_INTENSITY` | 05 | `factors/dac-capture-cost.md` (energy intensity) |
| `INITIAL_COST` | 02, 03 | `factors/dac-capture-cost.md` |
| `FCF_SCALE`, `DIVIDEND` | 06 | `factors/oil-price.md`, Oxy earnings |
