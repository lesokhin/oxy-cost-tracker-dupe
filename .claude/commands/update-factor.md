# /update-factor [factor-name]

Update a single factor file with the latest available data.

## Arguments
`factor-name` — one of: `dac-capture-cost`, `solar-lcoe`, `45q-policy`, `permian-loe`, `permian-well-costs`, `carbon-credit-pricing`, `oil-price`, `plant-2-capex`

## Steps
1. Open `factors/[factor-name].md` and note the date of the most recent entry in the data log
2. Open `research/sources.md` and find the source list for this factor
3. Search for new data published after the most recent log date using the listed search queries
4. For each new data point found:
   - Verify it against its primary source
   - Append to the data log in the correct format (see `factors/CLAUDE.md`)
   - Note whether it is actual, estimate, or projection
5. Recalculate `## Current trajectory` if the new data materially changes the trend
6. Reassess `## Threshold proximity` and update the emoji status
7. If proximity changed, update `framework/thresholds.md` status column for this factor
8. If a threshold has been **crossed**: write a dated entry in `updates/` and move the threshold row in `framework/thresholds.md` to the "Crossed thresholds" section

## Special case: Plant 2 FID
If running `/update-factor plant-2-capex` and an FID announcement is found, this triggers a cascade update:
- Calculate learning rate (see formula in `factors/plant-2-capex.md`)
- Run `/update-factor dac-capture-cost` to incorporate the new learning rate
- Write a full analysis entry in `updates/`
