# Oxy Cost Factor Tracker

## Purpose
This project systematically tracks the cost curves that determine whether Occidental Petroleum's two-engine business model (Permian upstream + Low Carbon Ventures / DAC) holds together. The goal is to detect threshold crossings — specific moments when a cost or price level changes what business configurations are viable — before they become obvious.

The analytical method is in @framework/analytical-framework.md. Read it before making any analysis decisions.

## File map
```
framework/          Analytical method, Oxy business model, threshold registry
factors/            One file per tracked cost factor, updated with new data
configurations/     Candidate new business configurations, one per threshold trigger
simulations/        Python scripts + companion .md files for each quantitative simulation
operating-model/    Operating Model as Code — current state declarations and transition plans
  current/          Business capabilities, assets, IT capabilities, services, infrastructure
  schema/           YAML schema reference
  plans/            Generated transition plans (written by /plan-transition)
research/           Source list and standard search queries
updates/            Dated update logs written after each research session
.claude/commands/   Slash commands for recurring workflows
```

## Core conventions
- Every data point needs a source, a date, and a unit. No bare numbers.
- When a factor file is updated, append to its `## Data log` section — never overwrite history.
- When a threshold is crossed, write a dated entry in `updates/` and flag it in `framework/thresholds.md`.
- Distinguish clearly between reported actuals and projections. Label projections with the source's methodology.
- The 8 tracked factors are listed in @framework/thresholds.md. Do not add factors without updating that file.

## What "done" looks like for a research task
1. Factor file updated with new data point(s) including source and date
2. Trend direction and rate of change recalculated or noted as unchanged
3. Threshold proximity assessed: is any factor now within 20% of its threshold value?
4. If yes: dated entry written in `updates/` describing which threshold and what it means for Oxy's model
5. `framework/thresholds.md` status column updated
6. If a threshold has been crossed or proximity has changed: run `/explore-configurations [threshold]` to check whether existing configurations need updating or new ones should be created
7. If a configuration's `om_readiness` status should change given updated threshold proximity: run `/plan-transition [config]` to generate or refresh the transition plan

## What to avoid
- Do not summarize source articles; extract specific numbers, dates, and units only
- Do not conflate Climeworks (solid sorbent) cost data with Oxy/Carbon Engineering (liquid solvent) cost data — they are on different curves
- Do not use oil price forecasts as if they were actuals
- Do not treat 45Q credit value as stable; always note current legislative status
