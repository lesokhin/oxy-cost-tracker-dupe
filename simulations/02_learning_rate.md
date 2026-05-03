# Simulation 2: Learning Rate Range

## What it tests
The range of possible DAC cost trajectories depending on Plant 2's capital cost
relative to STRATOS. Plant 2 is the only real data point on the liquid-solvent
DAC learning curve — all projections depend on it.

## Variables
- **x-axis**: Capacity doublings from STRATOS (0 = 500,000 t/yr baseline)
- **Lines**: Four Plant 2 capex scenarios → four implied learning rates
- **Output**: DAC capture cost per tonne with $200/t and $150/t threshold lines

## Scenario table
| Learning rate | Implied Plant 2 capex | STRATOS comparison |
|---|---|---|
| 0% | ~$1.3B (no improvement) | Same cost as STRATOS |
| 7.7% | ~$1.2B | $200M cheaper |
| 15% | ~$1.1B (base case) | $400M cheaper |
| 30% | ~$900M (upside threshold) | $400M cheaper — crosses project threshold |

## How to interpret
The × marks on each curve show where that scenario crosses the $200/t and $150/t
thresholds. Read across to the approximate year labels at the bottom to estimate
timing. The 30% LR scenario reaches $200/t in approximately 3 doublings (~2036);
the 0% scenario never does.

## Run
```bash
python simulations/02_learning_rate.py
```
