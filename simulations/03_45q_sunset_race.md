# Simulation 3: 45Q Sunset Race

## What it tests
Whether DAC's cost curve wins a race against the 45Q credit's 12-year expiry
clock. STRATOS commenced commissioning Q2 2026; the credit window closes ~2038.
The question is whether any learning rate scenario produces policy-independent
economics before that window closes.

## Variables
- **x-axis**: Calendar year (2026–2052)
- **Lines**: Same four learning rate scenarios as Simulation 2
- **Key markers**: 45Q expiry line (2038); threshold crossing dots; green shaded window

## Key insight
At the 15% base-case learning rate, DAC cost does not reach $150/t (the
self-financing threshold) until approximately 2040 — two years after 45Q expires.
Only the 30%+ learning rate scenario crosses $150/t inside the policy window.

This is the central tension in Oxy's LCV business model. If Plant 2 capex
confirms a 15% or lower learning rate, the model requires either:
(a) 45Q credit extension legislation, or
(b) a cost breakthrough not captured by the learning rate model (e.g., Holocene).

## Assumptions
Deployment schedule in `DOUBLING_SCHEDULE`: Plant 2 online ~2030, subsequent
plants every 3 years. Adjust these constants in `03_45q_sunset_race.py` to
test faster or slower buildout scenarios.

## Run
```bash
python simulations/03_45q_sunset_race.py
```
