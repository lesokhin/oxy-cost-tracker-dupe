---
id: loe-7-autonomous-operator
trigger:
  factor: permian-loe
  threshold: 7.00
  unit: $/BOE
  proximity: near

requires_capabilities:
  - id: nexus-external-product
    status: not-started
    lead_time_months: "18-24"
    critical_path: true
    build_or_acquire: build
  - id: external-customer-success
    status: not-started
    lead_time_months: "12"
    critical_path: false
    build_or_acquire: build
  - id: saas-commercial-framework
    status: not-started
    lead_time_months: "6"
    critical_path: false
    build_or_acquire: build

it_requires:
  - id: nexus-multi-tenant-architecture
    name: Nexus refactored for multi-tenancy
    current_state: single-tenant-internal
    required_state: multi-tenant-saas
    blocks: nexus-external-product
    critical_path: true
    lead_time_months: "18"
    changes:
      - data-isolation-per-tenant (row-level or schema)
      - external-REST-API with auth and rate limiting
      - tenant-specific model training pipelines
      - usage-metering-for-billing
  - id: security-architecture-external
    name: SOC 2 Type II security posture
    current_state: internal-confidential
    required_state: soc2-compliant-saas
    critical_path: false
    lead_time_months: "12"
    changes:
      - soc2-type2-certification
      - pen-testing-program
      - customer-data-isolation-audit
  - id: historian-data-portability
    name: Customer data onboarding toolkit
    current_state: oxy-internal-pi-only
    required_state: multi-source-ingestion
    critical_path: false
    lead_time_months: "9"
    changes:
      - OPC-UA-onboarding-toolkit
      - PI-connector-for-external-systems
  - id: federated-learning-pipeline
    name: Federated learning to protect PI historian training data
    current_state: none
    required_state: on-premise-inference-option
    critical_path: false
    lead_time_months: "12-15"
    notes: >
      Architectural decision (federated vs isolated vs separate instances)
      must be made in month 0-2 before refactor is committed to.

om_readiness: plan-generated
decision_gate: strategic
start_transition_by: "2026-Q2"
plan: operating-model/plans/2026-05-loe-7-autonomous-operator.md
---

# License "ruthless operations" stack to other Permian operators

## Trigger threshold
**Factor:** Permian LOE
**Threshold value:** Oxy LOE reaches $7.00/BOE (automation floor)
**Current proximity:** 🔴 Near ($7.85/BOE Q1 2026; 12% above floor)

## The cost assumption that breaks
Oxy's automation program (Nexus, route-less operations, autonomous artificial lift, predictive maintenance) was built as internal infrastructure to reduce its own LOE. The assumption that it is *only* valuable internally breaks when: (a) the system is mature enough that it requires minimal ongoing engineering to operate, (b) the LOE floor is reached internally (so marginal return from further internal deployment is low), and (c) the gap between Oxy's LOE and the Permian Basin average is large enough that other operators have significant willingness to pay for access to the same capability.

The Permian Basin average LOE for independent operators is $10–14/BOE. At $7/BOE Oxy LOE (targeted Q3–Q4 2026 at current trajectory), the gap is $3–7/BOE. At 100,000 BOE/day of production for a mid-sized operator, that represents $110–255M/year in potential savings — substantial willingness to pay for a technology license or managed service.

## The new configuration
Oxy commercializes the Nexus platform and the operational methodology ("ruthless operations") as a software-plus-services product offered to other Permian Basin operators. This is a technology licensing and managed services business built on top of an operational capability Oxy already owns. The marginal cost of serving an additional operator is low (software licensing + implementation support); the revenue per operator is meaningful.

This is structurally similar to what oilfield services companies (SLB, Halliburton, Baker Hughes) do with proprietary technology — but with an important difference: Oxy developed this for its own operations, not for sale, which means it reflects real-world performance in the Permian at scale rather than vendor-optimized demos.

### Assets deployed
- Nexus platform (850 daily users, 27,000 wells — the proven system)
- AI surveillance system (Microsoft Power Platform / Teams integration)
- Predictive maintenance models (trained on Oxy's historical failure data)
- Operational methodology documentation ("ruthless operations" playbook)
- Implementation and training team

Assets not needed: Permian acreage, CO2 pipelines, DAC plants — this configuration is entirely software and services.

### Labor model
Requires a product and commercial team to sell and implement the technology externally. The core engineering team that built and maintains Nexus continues their existing work; a new customer success function serves external operators. This is a small incremental headcount relative to the revenue potential.

### Capital structure
Near-zero incremental capex — the platform is built. Revenue is high-margin (software licensing + services). The investment is in go-to-market, not in new infrastructure. This configuration generates cash rather than consuming it, improving Oxy's overall capital position.

### Revenue model
Two structures are possible:
1. **SaaS licensing:** Annual fee per well or per BOE of managed production. At $0.20–0.50/BOE for a managed service, a 100,000 BOE/day operator pays $7–18M/year.
2. **Gain-share:** Oxy takes a percentage of the LOE reduction it delivers. If Oxy delivers $3/BOE reduction on 100,000 BOE/day, a 20% gain-share generates $22M/year with zero operator risk.

At 10 mid-sized operator clients, this is a $70–220M/year revenue stream with 60–70% margins.

## Why this wasn't viable before
Two reasons. First, Nexus was not mature enough — it was still being built and deployed internally. A software product sold to external customers requires stability, documentation, and support infrastructure that an internal tool doesn't need. Second, the performance gap between Oxy and peers was not large enough to create compelling willingness to pay. As Oxy reaches $7/BOE and the Permian average remains at $10–14/BOE, the gap becomes commercially compelling.

## Incumbent blindspot
- **SLB, Halliburton, Baker Hughes:** Have generic oilfield software (Petrel, OSDU, etc.) but not a system specifically designed for high-density Permian unconventional operations at the scale Oxy operates. Their systems are built for sale; Nexus was built for performance.
- **Pure software vendors (SparkCognition, C3.ai, Cognite):** Have AI platforms but no proprietary training data from operating 27,000 wells. Oxy's historical failure data, production data, and operational outcomes are the training set that makes the predictive models accurate — competitors cannot replicate this dataset without operating at scale first.
- **Other large E&Ps (ExxonMobil, Pioneer/ExxonMobil, ConocoPhillips):** Have built internal systems but have not commercialized them; would face the same make-vs-buy decision as mid-sized operators.

## What it requires to be true

| Dependency | Solid / Fragile | Reason |
|---|---|---|
| Oxy LOE reaches $7/BOE (validating the system's ceiling) | Solid | Q3–Q4 2026 at current trajectory (~2 quarters); Q1 2026 seasonal uptick ($7.85) does not change underlying trend |
| Mid-sized Permian operators have persistent LOE problem | Solid | Service cost inflation, labor availability, and well density make this structural |
| Nexus is productizable (multi-tenant, external API, documented) | Fragile | Internal tools require significant engineering to productize for external sale |
| Oxy management willing to commercialize internal IP | Fragile | Cultural and strategic question; some operators view operational IP as a competitive asset not to share |
| Operators willing to give Oxy access to their production data | Fragile | Data sovereignty concern; operators may resist sharing data with a competitor |

## Incumbent response
SLB and the oilfield services majors would likely respond by accelerating their own AI/ML offerings or acquiring one of the pure-play software vendors. This is a threat to the configuration — but the response takes 2–3 years to develop and deploy, providing a window.

## Stress test
Configuration breaks if Oxy's competitive position in the Permian Basin makes operators unwilling to share data with a direct competitor. A mid-sized independent in the Delaware Basin may be reluctant to give Oxy visibility into their well performance. The product might work better sold to operators in non-competing basins (DJ Basin, Bakken, Eagle Ford) where Oxy has smaller positions and the competitive conflict is lower.

## Judgment call
This is a genuine configuration but a culturally difficult one for an E&P company to execute. The oil and gas industry has strong norms around keeping operational IP proprietary. Oxy would need to make a deliberate choice to become a technology company in addition to an operator — a shift in identity that requires management commitment and organizational change, not just a business development hire.

The financial case is strong. The organizational case is the real constraint. Worth flagging as a configuration that requires a strategic decision, not just threshold conditions.

## Operating model delta

### Capabilities to build or acquire

| Capability | Build / Acquire / Partner | Lead time | Status |
|---|---|---|---|
| Nexus productization (multi-tenant, external API, documentation) | Build (software engineering) | 18–24 months | Not started |
| External customer support and success function | Build | 12 months | Not started |
| SaaS or gain-share commercial and legal framework | Build (legal + product commercial) | 6 months | Not started |
| Data isolation and security architecture | Build (security engineering) | 12 months | Not started |
| Sales and marketing for Permian operator segment | Build (industry BD hires) | 12 months | Not started |
| Implementation and onboarding team | Build | 6–9 months | Not started |

### Capabilities to unwind or redeploy
Nothing is unwound — this configuration adds a revenue line without replacing any existing capability. The internal Nexus engineering team takes on a dual mandate: continue improving the internal product while productizing it for external sale. This creates resource tension that must be managed explicitly — product velocity for external customers and internal operational requirements will sometimes conflict. An organizational separation between "internal operations technology" and "commercial product" becomes necessary once external customers are live.

### Transition timeline
**Minimum lead time before threshold:** 18–24 months. Productizing an internal tool for external sale is a known hard problem in software: the multi-tenant architecture, security isolation, external API design, documentation, and support infrastructure represent roughly the same engineering effort as the original build. This is not a matter of flipping a switch on Nexus — it is a parallel software project.
**Operating model readiness:** Not started
**Critical path item:** The strategic decision by Oxy leadership to invest in productization. Without an explicit budget allocation and an engineering team assigned to the external product, this configuration cannot start regardless of where LOE lands. The LOE threshold and the productization investment decision are independent — Oxy could reach $7/BOE and still be years away from a launchable product if productization never starts.

### The readiness gap
LOE is at $7.85/BOE (Q1 2026 actual; seasonal uptick from Q4 2025's $7.77). The $7.00/BOE floor is now approximately 2 quarters away (Q3–Q4 2026). The productization lead time is 18–24 months. **The clocks have converged: the floor will be reached before the product can be ready if the investment decision is not made immediately.** If Oxy waits until LOE hits $7 to start productization, the product will not exist until 2028–2029 — 18–24 months after the floor is demonstrated publicly. The window between "floor reached" and "competitors notice and respond" will close well before a launchable product exists. This is the most time-critical operating model decision in the portfolio. The `start_transition_by` date of Q2 2026 has arrived.

---
*Created: May 2026*
*Last updated: 2026-05-06*
*Triggered by: Pre-emptive — LOE $7/BOE threshold not yet crossed*
