# /explore-configurations [threshold]

Explore new configurations of labor, assets, and capital that become viable when a specific threshold is crossed — or review all existing configurations and identify gaps.

## Arguments
`threshold` — optional. One of:
- `dac-200` — DAC capture cost below $200/tonne
- `dac-150` — DAC capture cost below $150/tonne
- `solar-30` — Solar LCOE below $30/MWh
- `45q-130` — 45Q credit drops below $130/tonne
- `45q-85` — 45Q credit drops below $85/tonne
- `loe-7` — Permian LOE reaches $7/BOE
- `plant2-30lr` — Plant 2 capex implies >30% learning rate
- `all` — review all configurations and identify any missing threshold/configuration pairs

If no argument is given, defaults to `all`.

## Steps

### If a specific threshold is given:
1. Open `framework/thresholds.md` and read the configuration implications and operating model readiness summary for this threshold
2. Open `configurations/README.md` and find all existing configurations linked to this threshold
3. For each existing configuration file: read it, assess whether the analysis is still current given the latest data in the relevant factor files, note any updates needed — including whether the operating model readiness status has changed
4. Ask: **are there configurations for this threshold that don't exist yet?** Apply the test: what combination of Oxy's assets, labor, and capital becomes viable that was not viable before? Consider:
   - Which of Oxy's existing assets gain new value at this threshold?
   - Which new asset combinations become economically rational?
   - Which competitors are newly disadvantaged at this cost level?
   - What does a new entrant *without* Oxy's asset base fail to replicate?
5. For any new configuration identified: create a new file in `configurations/` using `configurations/_template.md`. Name it `[threshold-code]-[short-name].md`. **The operating model delta section is required — do not leave it blank.**
6. For each configuration (new or existing), assess the operating model readiness question: **given current threshold proximity, should Oxy already be building the required operating model?** Use this test:
   - If minimum lead time ≥ time to threshold crossing: the transition should already be underway
   - If minimum lead time < time to threshold crossing: note when the transition should start
   - Flag any configuration where the threshold is 🟡 Approaching or 🔴 Near but operating model readiness is "Not started"
7. Update `configurations/README.md` index with any new files
8. Update the operating model readiness summary table in `framework/thresholds.md`

### If `all` is given:
1. Run through each tracked threshold in `framework/thresholds.md`
2. For each threshold: check whether at least one configuration exists in `configurations/`
3. For any threshold with no configuration: create one using `configurations/_template.md`
4. Review all existing configurations for staleness (factor data has changed since the configuration was written)
5. Produce a summary: which configurations are well-developed, which are thin, which thresholds have no configuration yet

## The key question for every configuration

> Could a competitor with access to the same tools and equal intelligence about their own business replicate this configuration within 3 years?

If yes: this is an efficiency gain, not a configuration. Describe it as such and do not classify it as a source of durable competitive advantage.

If no: identify specifically *what* prevents replication — asset, data, time, relationships, regulatory position, or incumbent cost structure inertia.

## What a good configuration output contains
- A specific threshold (not a vague "when costs fall")
- A precise description of the new asset/labor/capital assembly
- A named incumbent blindspot with a specific reason for the blindspot
- A stress test that could break the configuration even after the threshold is crossed
- A judgment call on whether this is durable or temporary

## What to avoid
- Configurations that are just "do more of the same thing cheaper" — that is optimization, not configuration change
- Configurations that depend on Oxy having "better data" or "better analytics" — these are not durable advantages
- Vague competitive advantages ("Oxy is well-positioned") without a specific mechanism
- Configurations that ignore the incumbent response
