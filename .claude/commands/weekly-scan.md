# /weekly-scan

Run a full sweep of all eight tracked cost factors. For each factor:

1. Check `research/sources.md` for the primary sources relevant to that factor
2. Search for new data published since the date of the last entry in the factor's data log
3. If new data found: update the factor file following the protocol in `factors/CLAUDE.md`
4. If no new data: note "no update" with today's date in the factor file's notes
5. After all factors checked: update `framework/thresholds.md` proximity column for any changed factors
6. Write a dated summary in `updates/YYYY-MM-DD-weekly.md` listing: what changed, what didn't, and whether any threshold proximity changed

## Factor checklist
- [ ] `factors/dac-capture-cost.md` — priority: any STRATOS operational data, Plant 2 news
- [ ] `factors/solar-lcoe.md` — priority: Lazard update (annual, usually Q2), LBNL annual
- [ ] `factors/45q-policy.md` — priority: any legislative vote, Treasury/IRS notices, EPA MRV decisions
- [ ] `factors/permian-loe.md` — priority: Oxy quarterly earnings (LOE line)
- [ ] `factors/permian-well-costs.md` — priority: Oxy earnings D&C cost guidance vs. actual
- [ ] `factors/carbon-credit-pricing.md` — priority: any new Oxy offtake announcements, VCM price data
- [ ] `factors/oil-price.md` — priority: WTI average for the period, Oxy FCF guidance
- [ ] `factors/plant-2-capex.md` — priority: any FID announcement or engineering milestone

## When Plant 2 FID is announced
This is the highest-priority event in the entire tracking project. When it happens:
1. Record gross project capital cost, Oxy net equity share, and nameplate capacity
2. Calculate the implied learning rate using the formula in `factors/plant-2-capex.md`
3. Update `factors/dac-capture-cost.md` — replace the assumed 10–15% LR range with the actual calculated rate
4. Recalculate the time-to-threshold projections in `factors/dac-capture-cost.md`
5. Update `framework/thresholds.md` timing estimates for the $200/tonne and $150/tonne thresholds
6. Write a full dated analysis in `updates/` — this is a Step 3 threshold event

## Output format for weekly update log

```markdown
# Weekly scan — YYYY-MM-DD

## Changes
- [factor]: [what changed, new value, source]

## No change
- [factor]: last checked YYYY-MM-DD, no new data

## Threshold proximity changes
- [factor]: [old status] → [new status], reason

## Priority watch for next scan
- [any upcoming events, earnings dates, legislative votes]
```
