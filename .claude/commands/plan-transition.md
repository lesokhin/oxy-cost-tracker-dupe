# /plan-transition [configuration-id]

Read current operating model state and configuration target state, compute
the structural diff, and write a dated transition plan to
`operating-model/plans/`.

## Arguments

`configuration-id` — one of:
- `loe-7` or `loe-7-autonomous-operator`
- `solar-30` or `solar-30-datacenter-colocation`
- `plant2-30lr` or `plant2-30lr-gigascale-buildout`
- `45q-cut` or `45q-cut-eor-pivot`
- `dac-200` or `dac-200-industrial-co2-supplier`
- `all` — generate plans for all configurations with proximity 🟡 or closer

## Steps

### 1. Read current state
Open all files in `operating-model/current/`:
- `capabilities.yaml` — current business capabilities and their status
- `assets.yaml` — physical assets and IP
- `it-capabilities.yaml` — current IT capabilities, SLOs, constraints
- `services.yaml` — services and their key constraints (especially `tenancy` and `external_api`)
- `infrastructure.yaml` — infrastructure and its constraints

Note any fields with `status: not-started` — these are gaps.
Note any services with `tenancy: single` or `external_api: false` — these are blockers.

### 2. Read target state
Open `configurations/[config].md` and parse the YAML frontmatter:
- `trigger` block: factor, threshold, current proximity
- `requires_capabilities` block: list of capability changes needed
- `it_requires` block: list of IT changes needed
- `om_readiness`, `decision_gate`, `start_transition_by`

If no YAML frontmatter exists in the configuration file, read the
`## Operating model delta` section and infer the structured equivalent.

### 3. Compute business capability diff
For each entry in `requires_capabilities`:
- Check if a matching id exists in `capabilities.yaml`
- If exists and `status: operational`: mark **UNCHANGED**
- If exists and `status: partial`: mark **NEEDS COMPLETION**, note gap
- If `status: not-started` or absent: mark **MUST BUILD**, record lead time and critical_path flag
- Check `decision_gate` — if `strategic`, flag as prerequisite decision before any build

### 4. Compute IT diff
For each entry in `it_requires`:
- Check if a matching id exists in `it-capabilities.yaml` or `services.yaml`
- If exists and operational: mark **UNCHANGED**
- If `status: not-started`: mark **MUST BUILD**, record lead time and critical_path flag
- Check `services.yaml` for blocking constraints (`tenancy: single`, `external_api: false`)
  that must be resolved before the IT capability can be built
- Note any changes that affect the `pi-historian-data` asset — flag data governance risk

### 5. Identify critical path
The critical path is the chain of sequential dependencies with the longest
total lead time. It determines the minimum transition duration.

State it explicitly:
`Critical path: [item A] (N months) → [item B] (N months) = N months total`

### 6. Compute readiness verdict
- Estimate time to threshold crossing from `framework/thresholds.md`
- Compare to critical path duration
- If critical_path_duration >= time_to_threshold: write **⚠ CRITICAL GAP**
- If critical_path_duration < time_to_threshold and `start_transition_by` is in the past
  or current quarter: write **⚠ SHOULD START NOW**
- If time is comfortable: write **ADEQUATE LEAD TIME**

### 7. Check for decision gates
If any capability has `decision_gate: strategic`, the plan must open with:
"This transition cannot begin until the following leadership decision is made: [X]"
This is not an execution step — it is a prerequisite that must appear first.

### 8. Generate sequenced action plan
Produce a timeline in monthly buckets:
- Month 0-1: Prerequisites and decisions
- Month 1-N: Build activities in dependency order (parallel tracks where possible)
- Final month: GA / configuration executable

### 9. Write plan file
Write to: `operating-model/plans/YYYY-MM-[configuration-id].md`

Use this structure:
```markdown
# Transition plan: [configuration-id]
Generated: [date]
Threshold proximity: [emoji + current value + threshold]
Estimated threshold crossing: [N months / date estimate]

## Decision gate (if applicable)
[What leadership must decide before execution begins]

## Business capability diff
[MUST BUILD / NEEDS COMPLETION / UNCHANGED table]

## IT diff
[MUST BUILD / UNCHANGED table with lead times and critical path flags]

## Blocking service constraints
[Any tenancy: single or external_api: false that must change, with what changes]

## Data governance considerations
[Any risks from exposing PI historian data or ML model outputs]

## Critical path
[Named chain of dependencies with cumulative duration]

## Readiness verdict
[⚠ CRITICAL GAP / ⚠ SHOULD START NOW / ADEQUATE LEAD TIME + explanation]

## Sequenced action plan
[Monthly buckets]

## Dependencies on other configuration transitions
[Does this share resource requirements with another transition?]

## Risk: what breaks this configuration even after threshold is crossed
[From the stress test section of the configuration file]
```

### 10. Update files
- Update `om_readiness` field in `configurations/[config].md` frontmatter if status has changed
- Update the operating model readiness summary table in `framework/thresholds.md`
- Add a row to the index in `operating-model/plans/README.md`

## Special case: `all`
When argument is `all`:
1. Run steps 1-10 for each configuration with proximity 🟡 Approaching or closer
2. After generating individual plans, produce a **portfolio summary**:
   - Which transitions share resource requirements (e.g. same team needed for two configs)
   - Which transitions can run in parallel vs. must be sequential
   - The single most important decision to make in the next 30 days across all configs
3. Write portfolio summary to `operating-model/plans/YYYY-MM-portfolio-summary.md`
