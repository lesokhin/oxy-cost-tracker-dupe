# Threshold Registry

This file is the single source of truth for which threshold values matter and whether any have been crossed. Update the Status column whenever a factor file receives new data that changes the proximity assessment.

**Proximity bands:**
- 🟢 Far — current value is >40% away from threshold (in the safe direction)
- 🟡 Approaching — current value is within 20–40% of threshold
- 🔴 Near — current value is within 20% of threshold
- ⚫ Crossed — threshold has been breached; record date and write update log

---

## Factor threshold table

| Factor | Current value | Threshold | Direction | Proximity | Last assessed | Notes |
|---|---|---|---|---|---|---|
| DAC capture cost (liquid solvent) | ~$450/tonne | $200/tonne (self-sustaining without large subsidies) | Falling | 🟢 Far | May 2026 | 4–6 capacity doublings at 15% LR |
| DAC capture cost (liquid solvent) | ~$450/tonne | $150/tonne (self-financing with credits alone) | Falling | 🟢 Far | May 2026 | Would remove policy dependency |
| 45Q DAC credit | $180/tonne | $130/tonne (forces full reliance on corporate offtake) | Politically variable | 🟡 Approaching | 2026-05-03 | No legislative change since Apr 2026; real value eroding (inflation indexing starts 2028) |
| 45Q DAC credit | $180/tonne | $85/tonne (model structurally loss-making at STRATOS cost) | Politically variable | 🟡 Approaching | 2026-05-03 | EPA subpart RR still pending final rule; Notice 2026-1 June 10 trigger date |
| Permian LOE | $7.77/BOE (Q4 2025); Q1 2026 lower per 8-K | $7.00/BOE (automation floor) | Falling | 🔴 Near | 2026-05-03 | 11% above floor; ~2 quarters to threshold at current rate |
| WTI crude price | $71.93/bbl (Q1 2026 avg); ~$100 spot (supply shock) | $50/bbl (upstream FCF insufficient to fund LCV) | Variable | 🟢 Far | 2026-05-03 | Supply shock from Iran conflict; Q1 avg is baseline; geopolitical spike may revert |
| WTI crude price | $71.93/bbl (Q1 2026 avg); ~$100 spot (supply shock) | $40/bbl (below Permian breakeven; operations stressed) | Variable | 🟢 Far | 2026-05-03 | Both thresholds well clear at Q1 average |
| Solar LCOE (utility-scale US) | ~$58–60/MWh | $30/MWh (DAC energy cost drops to ~$80/tonne — removes as binding constraint) | Flat/rising near-term | 🟡 Approaching | 2026-05-03 | Trend reversed: LBNL 2025 +13% YoY in 2024; tariffs +4% in 2025. Timeline extended to 2030–2033+. |
| DAC Plant 2 capex | Unknown | <$900M (implies >30% LR on capex — upside scenario) | Pending | ⚫ No data | Pending FID | Single most important near-term data point |
| Carbon credit pricing (DAC-quality) | ~$250–350/tonne (corporate offtake) | $200/tonne (minimum viable without full 45Q) | Variable | 🟡 Approaching | 2026-05-03 | Microsoft paused new purchases (Apr 2026); existing 1PointFive deal intact; new pipeline at risk |
| DAC energy intensity | ~2,650 kWh/tonne | ~1,800 kWh/tonne (Holocene target; removes physical floor) | Potentially step-change | 🟢 Far | May 2026 | No public data on Holocene performance yet |

---

## Crossed thresholds

*None as of May 2026.*

When a threshold is crossed, move the row here, add a crossing date, and create a dated entry in `updates/`.

---

## Configuration implications by threshold

### If DAC capture cost reaches $200/tonne
DAC becomes self-sustaining without large subsidies at scale. Oxy's LCV segment transitions from subsidy-dependent to commercially viable. Second and subsequent plants can be financed on corporate credit rather than requiring government support.

### If DAC capture cost reaches $150/tonne
With $180/tonne 45Q + $150/tonne capture cost, Oxy earns a margin without any corporate offtake. Pure sequestration becomes a profitable industrial operation. This unlocks gigascale deployment without needing to sell credits one corporate buyer at a time.

### If 45Q drops below $130/tonne
Oxy must rely entirely on corporate credit pricing for LCV economics. Corporate credits at $300–350/tonne still bridge the gap, but the model becomes sensitive to voluntary market demand fluctuations. Watch for offtake contract momentum.

### If 45Q drops below $85/tonne
The STRATOS unit economics are structurally loss-making at current capture costs. Oxy would have to either (a) accelerate cost reduction on Plant 2/3, (b) rely entirely on EOR CO2 value at prevailing oil prices, or (c) pause LCV expansion. This is the scenario where the DAC option does not mature.

### If LOE reaches $7.00/BOE
Automation floor reached. Further LOE reduction requires new technology (downhole robotics, next-generation predictive maintenance). The upstream cash machine is fully optimized under current methods. The analytical focus shifts to whether new technology can push the floor lower.

### If WTI drops below $50
Upstream FCF compresses to the point where LCV must be funded by asset sales or external capital, not operations. The Berkshire relationship and existing debt capacity become the binding constraints. Watch Oxy's LCV capex guidance in each earnings call.

### If Plant 2 capex comes in below $900M
Learning rate on liquid-solvent DAC capex is above 30% — significantly better than the 15% base case. The entire cost reduction timeline compresses. DAC economics reach viability several years earlier than the base scenario. Revise all DAC projections upward.

### If solar LCOE reaches $30/MWh
For plants built after this point, DAC energy cost drops to ~$80/tonne. Combined with even modest capture cost improvement, the $100/tonne DOE target becomes physically achievable. The energy floor ceases to be a binding constraint on the long-run economics.
