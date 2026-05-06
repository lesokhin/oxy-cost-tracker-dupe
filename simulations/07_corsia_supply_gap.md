# Simulation 7: CORSIA Supply-Demand Gap

## What it tests
The structural supply-demand imbalance between DAC capacity and CORSIA Phase 1
compliance demand. STRATOS is one of only two CORSIA-eligible DAC projects globally
(Verra registry, May 2026). The question is how much of the compliance market Oxy can
serve — and what the resulting scarcity implies for credit pricing and commercial strategy.

This simulation was motivated by the May 2026 finding that ~46,000 DAC credits are
currently registered on Isometric, against total Phase 1 CORSIA demand of 146–236
million tonnes. That 3,000× gap is not an accident of timing — it reflects structural
undersupply that persists even with STRATOS and Plant 2 running at nameplate.

## Variables
- **Left panel x-axis**: Calendar year (2024–2035)
- **Left panel left y-axis**: DAC supply capacity (kt/yr) — STRATOS ramp + Plant 2
- **Left panel right y-axis**: CORSIA annual offset demand (Mt/yr) — range band
- **Right panel**: Log-scale bar comparison of current supply stock, annual capacity
  scenarios, and annual CORSIA demand

## Key parameters (in `07_corsia_supply_gap.py`)
| Constant | Value | Source |
|---|---|---|
| `STRATOS_CAPACITY` | 500,000 t/yr | `factors/dac-capture-cost.md` |
| `PLANT2_CAPACITY` | 500,000 t/yr | `factors/plant-2-capex.md` (FID pending) |
| `PLANT2_YEAR` | 2030 | Base case; no FID announced |
| `CORSIA_PHASE1_LOW` | 146M tonnes | Fastmarkets / Sylvera |
| `CORSIA_PHASE1_HIGH` | 236M tonnes | Fastmarkets / Sylvera |
| `DAC_CREDITS_TODAY` | 46,000 t | Isometric + Verra, May 2026 |
| `CORSIA_MANDATORY_START` | 2027 | ICAO Phase 3 |
| `CORSIA_COMPLIANCE_DL` | 2028 | First mandatory compliance deadline |

## How to interpret
The dual y-axes on the left panel use deliberately different scales to show both
DAC supply (hundreds of kt) and CORSIA demand (tens of Mt) on a single timeline.
The scale mismatch is the point — the two axes cannot share a scale because the
quantities differ by 30–50×.

The right panel log scale allows all five quantities to appear on the same chart.
Each bar spanning one order of magnitude represents 10× more supply or demand.

The annotation box shows the key ratio: STRATOS alone covers 1.8–2.8% of annual
CORSIA mandatory-phase demand even at full nameplate. With Plant 2, coverage rises
to 3.9–6.3%.

## Results

*Run: May 2026. CORSIA demand model: 2% voluntary phase (2021–2026), 98% mandatory phase (2027–2035).*

**Annual CORSIA mandatory-phase demand (2027–2035):**
- Low: 98% × 146M t ÷ 9 years = **15.9M t/yr**
- High: 98% × 236M t ÷ 9 years = **25.7M t/yr**

**DAC supply vs. CORSIA demand:**

| Supply scenario | Annual capacity | % of demand (low) | % of demand (high) |
|---|---|---|---|
| DAC credits today | 46,000 t (stock) | 0.3% | 0.2% |
| STRATOS at 2028 | 450,000 t/yr | 2.8% | 1.8% |
| STRATOS + Plant 2 at 2032 | 1,000,000 t/yr | 6.3% | 3.9% |

**Key finding:** Even with both STRATOS and Plant 2 running at nameplate by 2032, DAC
covers only 4–6% of total CORSIA annual compliance demand. DAC cannot fill CORSIA's
compliance gap on its own — but because STRATOS is one of only two CORSIA-eligible DAC
projects, it is the effective monopoly supplier within the DAC segment. Airlines
specifically seeking permanent geological storage credits have nowhere else to go at
scale. This creates upward pricing pressure on DAC credits within CORSIA that is
independent of the VCM market dynamic.

The 2028 first mandatory compliance deadline arrives before STRATOS is at full
nameplate (~90% by 2028). Any airlines that committed to DAC-quality removal
face a supply constraint this decade, not a demand problem.

## Run
```bash
python simulations/07_corsia_supply_gap.py
```
