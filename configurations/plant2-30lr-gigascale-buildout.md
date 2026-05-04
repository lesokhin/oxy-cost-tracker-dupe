---
id: plant2-30lr-gigascale-buildout
trigger:
  factor: plant-2-capex
  threshold: 900
  unit: $M (implies >30% learning rate)
  proximity: no-data

requires_capabilities:
  - id: dac-technology-licensing
    status: not-started
    lead_time_months: "12-18"
    critical_path: true
    build_or_acquire: build
  - id: epc-contractor-management
    status: not-started
    lead_time_months: "12-18"
    critical_path: false
    build_or_acquire: build

it_requires:
  - id: ip-licensing-platform
    name: Technology licensing management and royalty tracking system
    current_state: none
    required_state: licensing-management-system
    critical_path: false
    lead_time_months: "6-9"
    changes:
      - License agreement tracking and royalty calculation
      - Third-party operator performance monitoring (SLA against license terms)
      - IP access controls and audit logging
  - id: multi-tenant-o-and-m-platform
    name: O&M operations platform for third-party licensed plants
    current_state: oxy-internal-only
    required_state: multi-operator-saas
    critical_path: false
    lead_time_months: "12"
    changes:
      - Separate operational dashboards per licensed plant
      - Performance benchmarking against Oxy reference plants
      - Remote monitoring access for licensed operators

om_readiness: not-started
decision_gate: strategic
start_transition_by: "post-plant2-FID"
notes: >
  Correct posture is to wait for Plant 2 FID data before starting this
  transition. If Plant 2 capex confirms >30% learning rate, start immediately.
  Start_transition_by will be updated when FID is announced.
---

# Accelerated DAC plant rollout as infrastructure business

## Trigger threshold
**Factor:** DAC Plant 2 capex (vs. STRATOS)
**Threshold value:** Plant 2 capex implies >30% learning rate on capex per doubling
**Current proximity:** ⚫ No data — FID pending

## The cost assumption that breaks
At a 15% learning rate (base case), DAC plant construction costs fall slowly enough that each new plant still requires significant subsidy to justify. At a 30%+ learning rate, the cost reduction per plant is steep enough that the 5th or 6th plant is being built at a cost where private capital — not government grants — is the primary funding source. The assumption that breaks is "each DAC plant requires the same subsidy structure as the last one."

## The new configuration
Oxy restructures 1PointFive as a standalone infrastructure developer that licenses the DAC technology, develops plants on a project-finance basis, and sells construction and operations expertise to third-party capital (infrastructure funds, sovereign wealth funds, energy majors). Rather than Oxy owning 100% of every DAC plant, it becomes the technology licensor and EPC contractor, similar to how SLB licenses oilfield technology or how nuclear reactor vendors structure projects.

### Assets deployed
- Carbon Engineering / Holocene IP (licensed, not owned outright per plant)
- STRATOS and Plant 2 operational track record (the reference plant portfolio)
- Project development team (siting, permitting, Class VI, EPC management)
- Oxy balance sheet as equity anchor in early plants; later plants are off-balance-sheet

### Labor model
Adds a technology licensing and project development function. Reduces Oxy's direct capital exposure per plant as the model scales. Operational staff (running the plants) can be structured as an O&M contract rather than direct employees, further reducing balance sheet commitment.

### Capital structure
Technology license fee (upfront per plant) + EPC margin + long-term O&M contract. Oxy's equity per plant drops from 100% to 20–30% anchor position. Infrastructure funds provide the majority of project equity; project debt is backed by offtake contracts. This model can scale to 50–100 plants without proportional growth in Oxy's balance sheet.

### Revenue model
Three streams: (1) technology license fee per plant (~$50–100M per 500,000 t/yr plant), (2) EPC construction margin (~10–15% of project capex), (3) O&M contract (~$20–30M/yr per plant). At 20 plants, this generates $400–600M/yr in recurring O&M revenue before any carbon credit or CO2 commodity revenue.

## Why this wasn't viable before
No one will license or finance a technology with one reference plant. STRATOS is the proof-of-concept; Plant 2 confirms the learning curve. The infrastructure licensing model requires a demonstrated construction cost reduction — that Plant 2 provides if the learning rate is above 20%. Below that, the cost curve is too flat for infrastructure capital to project a viable IRR without government support.

## Incumbent blindspot
Climeworks has no liquid-solvent technology to license. Heirloom (solid limestone) has no commercial plant at scale. No other liquid-solvent DAC developer has built at 500,000 t/yr. The track record is the moat, and it takes 5–7 years to build a reference plant. Any competitor starting today cannot have a comparable track record before 2030 at the earliest.

## What it requires to be true

| Dependency | Solid / Fragile | Reason |
|---|---|---|
| Plant 2 capex implies >30% LR | Fragile | The entire premise; won't know until FID announced |
| Infrastructure capital willing to finance DAC at project level | Mixed | Precedents exist (offshore wind, solar); DAC is earlier stage |
| 45Q credit survives long enough for project IRR | Fragile | 12-year credit window from commencement; early plants fine, later plants at risk |
| Holocene chemistry integration reduces cost further | Fragile | No public data; would improve licensable IP value |

## Judgment call
This is highly conditional on Plant 2 data. If the learning rate is 30%+, this is a genuine configuration that transforms Oxy from an operator into a platform — fundamentally different economics. If the learning rate is 10–15%, the licensing model is premature and Oxy should continue owning plants directly while costs fall further before licensing.

The Plant 2 capex number is therefore not just a financial data point — it is the decision gate for whether this configuration is worth developing.

## Operating model delta

### Capabilities to build or acquire

| Capability | Build / Acquire / Partner | Lead time | Status |
|---|---|---|---|
| Technology licensing legal and commercial framework | Build (IP counsel + licensing team) | 6–9 months | Not started |
| EPC contractor management (external projects) | Build (project controls, owner's engineer function) | 12–18 months | Not started |
| Multi-tenant O&M operations model | Build (separate from Oxy's internal ops) | 12 months | Not started |
| Project finance advisory and structuring | Partner (investment bank / infrastructure advisor) | 6 months | Not started |
| Third-party operator training and certification | Build (knowledge transfer program) | 12 months | Not started |
| IP protection and trade secret management | Build (legal + security protocols) | 6 months | Not started |

### Capabilities to unwind or redeploy
The current model has Oxy bearing 100% of project equity and operating risk for every plant. The licensing model requires Oxy to be comfortable with external operators running its technology — a significant cultural shift for an organization where operational control is deeply embedded. Some of the internal project development team transitions to managing external developers rather than developing directly. The distinction between "Oxy's plant" and "a plant using Oxy's technology" needs to become organizationally real.

### Transition timeline
**Minimum lead time before threshold:** 12–18 months after Plant 2 FID. The licensing framework and EPC management capability can be built in parallel with Plant 2 construction — if Plant 2 FID confirms a high learning rate, Oxy has roughly 2–3 years before Plant 3 is needed to have the platform model ready. That is sufficient time if the decision is made promptly after Plant 2 FID.
**Operating model readiness:** Not started — correctly so, since the trigger data (Plant 2 learning rate) does not yet exist
**Critical path item:** The decision by Oxy leadership to position 1PointFive as a technology platform rather than a wholly-owned operator. This is a strategic identity decision that precedes any organizational build. It determines whether the licensing framework is built at all.

### The readiness gap
This is the one configuration where waiting for the trigger data before starting the operating model build is the right posture — unlike the datacenter colocation configuration where lead time is tight. Plant 2 FID will provide the learning rate data; if it confirms >30% LR, Oxy has 2–3 years to build the platform model before the licensing opportunity closes. Start the operating model transition immediately after a favorable Plant 2 FID announcement, not before.

---
*Created: May 2026*
*Last updated: May 2026*
*Triggered by: Pre-emptive — Plant 2 FID not yet announced*
