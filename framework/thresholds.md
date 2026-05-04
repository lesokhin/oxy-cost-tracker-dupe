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
| 45Q DAC credit | $180/tonne | $130/tonne (forces full reliance on corporate offtake) | Politically variable | 🟡 Approaching | May 2026 | Legislative proposals circulating at $36–130 range |
| 45Q DAC credit | $180/tonne | $85/tonne (model structurally loss-making at STRATOS cost) | Politically variable | 🟡 Approaching | May 2026 | Below this, EOR revenue alone cannot bridge gap |
| Permian LOE | $7.77/BOE | $7.00/BOE (automation floor) | Falling | 🔴 Near | May 2026 | Q4 2025 actual; 11% above floor; Q1 2026 pending May 5 earnings |
| WTI crude price | ~$100/bbl spot (supply shock); $71.93/bbl Q1 avg | $50/bbl (upstream FCF insufficient to fund LCV) | Variable | 🟢 Far | May 2026 | Hormuz disruption; forward strip ~$79–101/bbl through 2026; Q1 avg more representative baseline |
| WTI crude price | ~$100/bbl spot (supply shock); $71.93/bbl Q1 avg | $40/bbl (below Permian breakeven; operations stressed) | Variable | 🟢 Far | May 2026 | Strip pricing and OPEC+ signals; UAE exited OPEC May 1 |
| Solar LCOE (utility-scale US) | ~$60/MWh | $30/MWh (DAC energy cost drops to ~$80/tonne — removes as binding constraint) | Falling | 🟡 Approaching | May 2026 | ~2028–2030 projected; key for Plant 3+ economics |
| DAC Plant 2 capex | Unknown | <$900M (implies >30% LR on capex — upside scenario) | Pending | ⚫ No data | Pending FID | Single most important near-term data point |
| Carbon credit pricing (DAC-quality) | ~$250–350/tonne (corporate offtake) | $200/tonne (minimum viable without full 45Q) | Variable | 🟡 Approaching | May 2026 | VCM depth and corporate demand signals |
| DAC energy intensity | ~2,650 kWh/tonne | ~1,800 kWh/tonne (Holocene target; removes physical floor) | Potentially step-change | 🟢 Far | May 2026 | No public data on Holocene performance yet |

## Operating model readiness summary

For thresholds with associated configurations, current readiness of the required operating model transition:

| Threshold | Configuration | OM Readiness | Lead time needed | Start now? |
|---|---|---|---|---|
| DAC <$200/tonne | Industrial CO2 supplier | Not started | 18–24 months | No — threshold ~2032–2037; begin commercial relationship-building ~2029 |
| Solar <$30/MWh | Datacenter colocation | Not started | 24–30 months | **Revised — threshold now ~2032–2035+; start OM transition ~2029–2030; begin CORSIA-adjacent Class VI permitting ~2028** |
| Plant 2 >30% LR | Technology licensor | Not started | 12–18 months post-FID | Wait for FID data; start immediately after if LR confirmed. DOE grant restored Apr 2026; Jackson (LCV) becoming CEO June 2026 |
| 45Q <$130/tonne | EOR pivot | Partially in place | 3–6 months | **Yes — contract review should be underway now** |
| LOE $7/BOE | Autonomous ops licensing | Not started | 18–24 months | **Yes — threshold imminent (~Q3 2026); productization must start now** |
| Carbon credit <$200/tonne | Compliance market pivot | Not started | 12–18 months | **Yes — Microsoft pause is leading indicator; CORSIA eligibility review and gov't BD should begin now** |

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
