# Simulation 9: 45Q Cut Timing Risk

## What it tests
Two separate dimensions of the 45Q legislative risk — how much value a cut destroys
(left panel) and how long the model stays impaired before the learning curve rescues
it (right panel).

The existing simulations treat 45Q as a binary: current ($180) or cut to a threshold
level. This simulation adds the timing dimension: a cut in 2027 (before Plant 2 comes
online) is structurally different from a cut in 2033 (when costs may have fallen enough
to absorb it). The right panel shows that the learning curve is a meaningful hedge
against legislative risk — but only if deployment continues.

## Variables
- **Left panel x-axis**: Year 45Q is cut (2026–2037)
- **Left panel y-axis**: Severity of cut (four levels: $130, $85, $36, $0)
- **Left panel color**: Discounted value of 45Q credits destroyed from cut year to 2038 ($M)
- **Right panel x-axis**: Year 45Q is cut (2026–2037)
- **Right panel y-axis**: Gap period in years — time from cut until learning curve makes model viable again
- **Right panel lines**: 15% LR (base case) and 30% LR (upside), four cut levels each

## Key parameters (in `09_45q_cut_timing.py`)
| Constant | Value | Source |
|---|---|---|
| `Q45_CURRENT` | $180/t | OBBBA; `factors/45q-policy.md` |
| `Q45_EXPIRY_YEAR` | 2038 | 12-year clock from ~2026 commissioning |
| `CARBON_CREDIT` | $300/t | Held fixed; `factors/carbon-credit-pricing.md` |
| `INITIAL_COST` | $450/t | STRATOS; `factors/dac-capture-cost.md` |
| `CUT_LEVELS` | $130, $85, $36, $0 | Legislative proposal range |
| `CAPACITY` | 150K→1M t/yr | STRATOS ramp + Plant 2 (2030) |
| `DISCOUNT_RATE` | 10% | Internal hurdle rate |

## How to interpret
**Left panel (value at risk):** The heatmap shows how much 45Q credit value is
destroyed in present-value terms depending on when and how severely the credit is cut.
Peak values appear around 2030–2033 because capacity is at maximum (1M t/yr) but there
are still 5–8 years of credit life remaining. Early cuts (2026–2027) have lower capacity
but longer remaining windows; late cuts (2035+) have high capacity but minimal remaining
life.

**Right panel (self-healing gap):** Each line shows how many years the model operates
below breakeven before the learning curve reduces capture costs enough to be viable
again. "Viable again" means capture cost ≤ (new 45Q level + $300/t carbon credit). A
gap of 0 means the model is still viable the day the cut happens — costs have already
fallen far enough. Carbon credit is held at $300/t; for the correlated scenario where
both 45Q and carbon credits fall simultaneously, see Simulation 4.

## Results

*Run: May 2026 (corrected). Capacity schedule: 150K (2026) → 1M t/yr (2032+). CARBON_CREDIT fixed at $300/t.*

**Value at risk — representative cells ($M, discounted at 10% from cut year):**

| Cut to | Cut in 2026 | Cut in 2030 | Cut in 2033 |
|---|---|---|---|
| $130/t | $263M | $293M | $185M |
| $85/t | $500M | $556M | $352M |
| $36/t | $757M | $842M | $533M |
| $0/t | $946M | $1,054M | $666M |

Value at risk peaks around 2029–2031 (high capacity, meaningful remaining window).

**Gap period — years until model self-heals:**

| Cut to | Cut in 2026 (15% LR) | Cut in 2026 (30% LR) | Cut in 2030 (15% LR) | Cut in 2030 (30% LR) |
|---|---|---|---|---|
| $130/t | 1.1 yr | 0.5 yr | **0** (viable at cut) | **0** |
| $85/t | 3.8 yr | 1.8 yr | **~0** (barely viable) | **0** |
| $36/t | 6.4 yr | 3.1 yr | 2.4 yr | 0.3 yr |
| $0/t | 8.3 yr | 4.3 yr | 4.3 yr | 0.3 yr |

By 2033 (two doublings at base case), even a complete $0/t 45Q elimination leaves only
a 1.3-year gap at 15% LR before capture costs fall to the point where carbon credit
alone covers operations.

**Key finding:** The 45Q cut risk has two distinct components. The value-at-risk is
largest for mid-period cuts (2030–2033) when capacity is high and window is non-trivial.
The operational impairment (gap period) is worst for early cuts (2026–2027) when costs
have not yet moved down the learning curve. A 2027 cut to $85/t creates a 3–4 year gap
at base LR; a 2033 cut to $85/t creates essentially no gap.

This is the central asymmetry: **time reduces legislative risk, but only if deployment
continues.** If Plant 2 is delayed and doublings don't accrue, the learning curve
doesn't reduce costs and the gap period stays long regardless of when the cut happens.
Deployment pace and 45Q risk are not independent.

The model does not reflect the gap-period cashflow impact. During the gap, Oxy absorbs
losses on the LCV segment. Simulation 1 (dual failure) shows upstream FCF is the
backstop that makes the gap survivable — EOR revenue and Permian FCF cover the LCV
losses until costs fall far enough.

## Updating
When Plant 2 FID is announced: update `LR_SCENARIOS` to remove the 0% and 7.7% curves
and replace with the confirmed learning rate. Update `CAPACITY` if Plant 2 nameplate
differs from STRATOS. Recalculate gap periods and value-at-risk cells.

When 45Q legislation moves: update `Q45_EXPIRY_YEAR` if extended, or add a "cut in
place" scenario with the specific proposal value as a new cut level.

## Run
```bash
python simulations/09_45q_cut_timing.py
```
