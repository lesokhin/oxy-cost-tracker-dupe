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

## Run
```bash
python simulations/04_demand_squeeze.py
```
