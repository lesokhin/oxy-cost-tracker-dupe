# Operating Model as Code

Declarative specifications of Oxy's current and target operating model states.
The purpose is to make the diff between current and target computable — so that
when a cost threshold is crossed, Claude Code can generate a precise transition
plan rather than a narrative description.

## The analogy to Infrastructure as Code

Infrastructure as Code (Terraform, Kubernetes) works because infrastructure
state can be declared, diffed, versioned, and executed against. This directory
applies the same logic to operating model state:

| IaC concept | OM as Code equivalent |
|---|---|
| Current infrastructure state | `current/` declarations |
| Desired state (target) | Configuration file frontmatter (`it_requires`, `requires_capabilities`) |
| `terraform plan` | `/plan-transition [config]` — generates the diff |
| `terraform apply` | The actual organizational transition |

## Directory structure

```
operating-model/
├── current/                  ← What exists today
│   ├── capabilities.yaml     ← Business capabilities with measurable attributes
│   ├── assets.yaml           ← Physical assets, IP, and infrastructure moats
│   ├── it-capabilities.yaml  ← IT capabilities linked to business capabilities
│   ├── services.yaml         ← Core IT services and their constraints
│   └── infrastructure.yaml   ← Thin layer; references IaC repos where they exist
├── schema/
│   └── it-capability.schema.yaml  ← Schema reference for all YAML files
└── plans/
    └── README.md             ← Convention for generated transition plan files
```

## Target state declarations

Target states are declared as YAML frontmatter in `configurations/*.md` files.
Each configuration file specifies `requires_capabilities` and `it_requires`
blocks that describe what must exist for that configuration to be executable.

## The traceability chain

For Oxy, the IT operating model is not a support layer — it is embedded in
the competitive moat itself. The chain from business bet to infrastructure is:

```
Business bet (e.g. "LOE stays ≤ $7/BOE")
    ↓
Business capability (e.g. "Exception-based surveillance at 80%+ coverage")
    ↓  [linked via supports_business_capability field]
IT capability (e.g. "Nexus serving 27,000 wells with <2s alert latency")
    ↓  [linked via depends_on_services field]
Service (e.g. "nexus-core-platform, ml-inference-engine")
    ↓  [linked via iac_repo field]
Infrastructure (e.g. "central-compute-azure")
```

Every layer is traceable to the layer above and below. Changes at any layer
propagate structurally through the plan generator.

## Update protocol

When Oxy's operating model changes — new capabilities deployed, services
upgraded, assets acquired or shed — update the relevant `current/` file:
- Append to the file; do not delete historical entries
- Add a `last_updated` field to changed records
- If a capability moves from `partial` to `operational`, note the date
- If a service constraint is removed (e.g. Nexus becomes multi-tenant),
  update the relevant field and note why — this may unblock a configuration

## Generated transition plans

| Plan | Configuration | Generated | Urgency |
|---|---|---|---|
| [2026-05-loe-7-autonomous-operator.md](2026-05-loe-7-autonomous-operator.md) | LOE $7/BOE → Autonomous ops licensing | 2026-05-06 | ⚠ CRITICAL GAP — decision needed by June 2026 |
| [2026-05-45q-cut-eor-pivot.md](2026-05-45q-cut-eor-pivot.md) | 45Q <$130 → EOR pivot | 2026-05-06 | ⚠ SHOULD START NOW — contract review immediate |
| [2026-05-carbon-200-compliance-market-pivot.md](2026-05-carbon-200-compliance-market-pivot.md) | Carbon credit <$200 → Compliance market | 2026-05-06 | ⚠ SHOULD START NOW — CORSIA BD regardless of threshold |
| [2026-05-45q-85-lcv-triage-and-option-preservation.md](2026-05-45q-85-lcv-triage-and-option-preservation.md) | 45Q <$85 → LCV triage | 2026-05-06 | ⚠ SHOULD START NOW — write playbook now |
| [2026-05-solar-30-datacenter-colocation.md](2026-05-solar-30-datacenter-colocation.md) | Solar <$30/MWh → Datacenter colocation | 2026-05-06 | ADEQUATE LEAD TIME — Class VI permitting begins 2028–2029 |
| [2026-05-plant2-30lr-gigascale-buildout.md](2026-05-plant2-30lr-gigascale-buildout.md) | Plant 2 >30% LR → Gigascale buildout | 2026-05-06 | WAIT — pending Plant 2 FID |
| [2026-05-portfolio-summary.md](2026-05-portfolio-summary.md) | Portfolio-level summary | 2026-05-06 | Single most important decision: Nexus productization by June 2026 |

## Key constraint to track

`operating-model/current/services.yaml` contains the single most important
constraint in the entire project for near-term configurations:

```yaml
- id: nexus-core-platform
  tenancy: single
  external_api: false
```

These two fields are what block the `loe-7-autonomous-operator` configuration.
When either changes, update this file and re-run `/plan-transition loe-7`.
