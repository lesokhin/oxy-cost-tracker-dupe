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

## Results

*Run: May 2026. Same costs and doubling schedule as Simulation 2. 45Q credit window expires ~2038 (12-year clock from ~2026 commissioning).*

**Race outcome — which scenarios cross which thresholds before 2038:**

| Scenario | $200/t year | Inside window? | $150/t year | Inside window? |
|---|---|---|---|---|
| 0% LR | Never | No | Never | No |
| 7.7% LR | Beyond 2051 | No | Never | No |
| 15% LR (base) | ≈ 2042 | **No — 4 years late** | ≈ 2047 | **No — 9 years late** |
| 30% LR (upside) | ≈ 2034 | **Yes — 4 years margin** | ≈ 2036 | **Yes — 2 years margin** |

**Key finding:** At the base-case 15% learning rate, DAC costs do not reach self-sustaining ($200/t) before the 45Q credit expires. The policy window closes before cost-competitiveness arrives. The 30% learning rate is the only scenario where economics become policy-independent within the credit window — and even then, $150/t clears by only ~2 years.

**Implication for the base case:** If Plant 2 confirms ≤15% LR, Oxy requires either (a) 45Q extension legislation, (b) a cost breakthrough outside the learning rate model (e.g., Holocene energy intensity improvement), or (c) sustained corporate offtake at $300+/t through the 2040s. The base case has no margin.

## Run
```bash
python simulations/03_45q_sunset_race.py
```
