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

## Results

*Run: May 2026. INITIAL_COST=$450/t. Doubling schedule: 2026, 2030, 2033, 2036, 2039, 2042, 2045, 2048, 2051.*

**Threshold crossings by scenario:**

| Scenario | $200/t crossing | Approx. year | $150/t crossing | Approx. year |
|---|---|---|---|---|
| 0% LR | Never | — | Never | — |
| 7.7% LR | 10.2 doublings | Beyond 2051 | Never | — |
| 15% LR (base) | 5.0 doublings | **≈ 2042** | 6.7 doublings | **≈ 2047** |
| 30% LR (upside) | 2.3 doublings | **≈ 2034** | 3.1 doublings | **≈ 2036** |

Crossing doubling calculated as: n = log(threshold / 450) / log(1 − LR). Year interpolated linearly from the doubling schedule.

**Costs after 8 doublings (≈ 2051):**

| Scenario | Cost at doubling 8 |
|---|---|
| 0% LR | $450/t |
| 7.7% LR | $236/t |
| 15% LR (base) | $116/t |
| 30% LR (upside) | $15/t |

**Key finding:** The 15% base-case learning rate does not cross $200/t until ~2042 — 16 years from now and ~4 years after the 45Q window closes (~2038). Only the 30% upside scenario crosses both thresholds on a commercially relevant timeline. Plant 2 FID capex is the only data point that will distinguish these trajectories.

## Run
```bash
python simulations/02_learning_rate.py
```
