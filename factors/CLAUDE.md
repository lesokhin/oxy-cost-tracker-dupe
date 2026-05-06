# Factor file protocol

This file is loaded by Claude Code when working in the `factors/` directory.
It supplements `CLAUDE.md` at the project root — read that file first.

---

## Update protocol

When updating any factor file, follow these steps in order:

1. Read the factor file and note the date of the most recent entry in `## Data log`
2. Open `research/sources.md` and find the source list and search queries for this factor
3. Search for new data published after the most recent log date
4. For each new data point found: verify against the primary source before recording
5. Append to `## Data log` — never overwrite or edit existing entries
6. Recalculate `## Current trajectory` only if new data materially changes the trend;
   otherwise add a "no change" note with today's date

After updating, always:
- Reassess `## Threshold proximity` and update the emoji
- If proximity changed: update the status column in `framework/thresholds.md`
- If a threshold was crossed: write a dated entry in `updates/` and move the threshold
  row to the "Crossed thresholds" section in `framework/thresholds.md`

---

## Data entry format

Every entry in `## Data log` must have all three fields:

```
| YYYY-MM-DD | $XXX/unit | Source name (filing type / report title) | actual / estimate / projection |
```

No bare numbers. No entries without a source. No entries without a date.

**Projection entries** must also name the source's methodology in the notes column:
e.g., "Wood Mackenzie LCOE forecast, bottom-up build model" — not just "Wood Mackenzie".

---

## Critical distinctions — never conflate these

**DAC technology types (separate cost series):**
- Oxy / Carbon Engineering / Holocene: **liquid solvent** (amine-based), ~$450/tonne current
- Climeworks: **solid sorbent** (DAC2), different chemistry, different learning curve
- They are on different cost trajectories. Never average them or use one as a proxy for the other.
- `dac-capture-cost.md` tracks the Oxy liquid-solvent series. Climeworks data is reference only.

**Permian cost metrics (different files, different units):**
- LOE (`permian-loe.md`): operating cost, $/BOE — what it costs to lift a barrel already producing
- D&C cost (`permian-well-costs.md`): capital cost, $/well or $/lateral foot — what it costs to drill
- Never mix these. A LOE reduction does not imply a D&C cost change and vice versa.

**Data type labels (use exactly these terms):**
- `actual` — reported by the company in an SEC filing, earnings call, or press release
- `estimate` — analyst estimate or third-party assessment, not from the primary source
- `projection` — forward-looking, model-based; always name the model and methodology

**Carbon credit pricing (three separate components):**
- 45Q government credit: tracked in `45q-policy.md`, not here
- Voluntary carbon market (VCM) bilateral contract price: tracked in `carbon-credit-pricing.md`
- Spot market / registry listed price: separate from bilateral contract price; usually lower
- Do not conflate 45Q with VCM price. Do not conflate bilateral contract price with spot price.

**Oil price types:**
- Spot / day price: one day's settlement, high noise
- Strip price: futures curve average over 12 months — what Oxy uses for capital planning
- Oxy realized price: what Oxy actually received after hedges and differentials
- Track all three in `oil-price.md` but keep them labeled separately in the data log.
