# Simulation 8: LOE Competitive Window

## What it tests
The NPV cost of delaying the Nexus productization decision, given that the
competitive window for licensing Oxy's "ruthless operations" stack to other
Permian operators is time-bounded.

The LOE floor (~$7/BOE) is expected Q3–Q4 2026. Once publicly demonstrated on
two consecutive earnings calls, competitors (SLB, Halliburton, Baker Hughes)
will begin building comparable products. Their lead time to a deployable product
is 24 months. Oxy's productization lead time is 18–24 months. The window during
which Oxy can operate without serious competition from established oilfield
services players is therefore a function of when the decision is made — and it
is shorter than it appears.

## Variables
- **Left panel**: Gantt chart — productization period + exclusive revenue window
  for six decision-delay scenarios (0 to +30 months from May 2026)
- **Right panel**: NPV of exclusive-window revenue vs. months of decision delay,
  for three revenue scenarios

## Key parameters (in `08_loe_competitive_window.py`)
| Constant | Value | Source |
|---|---|---|
| `LOE_FLOOR_YEAR` | Q3 2026 (2026.75) | `factors/permian-loe.md` |
| `PRODUCTIZATION_MONTHS` | 20 | Mid-point of 18–24 month range; `configurations/loe-7-autonomous-operator.md` |
| `COMPETITOR_NOTICE_LAG_MONTHS` | 9 | Time for competitor to assess, budget, staff |
| `COMPETITOR_LEAD_MONTHS` | 24 | Competitor productization lead time |
| `CLIENT_BOE_DAY` | 100,000 BOE/day | Representative mid-sized Permian operator |
| `DISCOUNT_RATE` | 10% | Internal hurdle rate |

## How to interpret
The Gantt chart (left) shows for each decision scenario: how long productization
takes (gray bar), whether any exclusive revenue window remains (green bar), and
when the competitor product arrives (red dashed line). The window is the gap
between Oxy's product launch and the competitor's arrival.

The NPV chart (right) shows how quickly the opportunity degrades as the decision
is delayed. The vertical red dashed line marks the cliff — the delay past which
the window closes entirely. Note that NPV = 0 does not mean the product is
worthless; it means the exclusive window is gone and Oxy would enter a market
with established competition.

The three revenue scenarios bound the uncertainty:
- **Conservative** (5 clients × $0.20/BOE SaaS): ~$36M/yr revenue pool
- **Base** (10 clients × $0.35/BOE SaaS): ~$128M/yr revenue pool
- **Aggressive** (20 clients × $0.50/BOE SaaS): ~$365M/yr revenue pool

## Results

*Run: May 2026. Competitor ready: Q3 2026 + 9 + 24 months = late 2029 (2029.5).*
*Product launch at start now: May 2026 + 20 months = January 2028.*

**Exclusive window by decision delay:**

| Decision timing | Product launch | Window length | Window closes? |
|---|---|---|---|
| Start now (May 2026) | Jan 2028 | **17 months** | No |
| +6 months (Nov 2026) | Jul 2028 | **11 months** | No |
| +12 months (May 2027) | Jan 2029 | **5 months** | No |
| +17 months (Oct 2027) | Jun 2029 | **0 months** | Cliff |
| +18 months (Nov 2027) | Jul 2029 | 0 | **Yes — window closed** |
| +30 months (Nov 2028) | Sep 2030 | 0 | **Yes — 15 months into competition** |

**NPV of exclusive-window revenue:**

| Scenario | Start now NPV | +6 mo NPV | +12 mo NPV | +17 mo NPV |
|---|---|---|---|---|
| Conservative (5 clients × $0.20/BOE) | ~$34M | ~$22M | ~$10M | $0 |
| Base (10 clients × $0.35/BOE) | ~$118M | ~$77M | ~$35M | $0 |
| Aggressive (20 clients × $0.50/BOE) | ~$337M | ~$219M | ~$99M | $0 |

**Key finding:** The decision window closes at approximately **17 months from May 2026
(October 2027)**. Every month of delay reduces the exclusive revenue window by one month
and reduces NPV by roughly 6–7% of the start-now value. The base case value at risk per
month of delay is ~$7M NPV. After October 2027, the decision still makes financial sense
(the product would be profitable in a competitive market) but the specific advantage of
entering before established competition is gone.

This is a conservative model. Gain-share pricing ($22M+/yr per client at 20% of
$3/BOE LOE reduction) and non-Permian operators would each extend the addressable
market. The `start_transition_by: Q2 2026` date in the configuration has already passed.

## Updating
When Oxy announces any decision to externalize Nexus or invest in productization,
update `PRODUCTIZATION_MONTHS`, the scenario parameters, and this section. The
competitor response timing should also be revisited if SLB or Halliburton announces
AI/ML acquisitions in the Permian operations space.

## Run
```bash
python simulations/08_loe_competitive_window.py
```
