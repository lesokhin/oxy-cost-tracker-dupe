# Transition plan: loe-7-autonomous-operator
Generated: 2026-05-06
Threshold proximity: 🔴 Near — $7.85/BOE actual Q1 2026; floor at $7.00/BOE; 12% away
Estimated threshold crossing: Q3–Q4 2026 (~2–5 months)

## Decision gate
**This transition cannot begin until the following leadership decision is made:**

> Should Oxy invest in productizing Nexus as an external SaaS offering to other Permian operators?

This is a strategic decision, not an execution step. The required capital allocation (~$40–60M estimated), the organizational build-out (separate P&L, customer-facing engineering team, support model), and the multi-tenant re-architecture of a safety-critical production system cannot begin under normal operating authority. The Nexus team should not begin productization work until this decision is made and scoped.

**Urgency note:** `start_transition_by` was Q2 2026, which has passed. The competitive window closes at approximately October 2027 (17 months of delay from May 2026). This decision must be made before July 2026 or the exclusive window compresses to under 12 months.

---

## Business capability diff

| Capability | Current status | Action required | Lead time | Critical path? |
|---|---|---|---|---|
| nexus-external-product | Not started | **MUST BUILD** — separate product P&L, customer engineering, support model, go-to-market for SaaS licensing | 18–24 months | **Yes** — strategic gate + longest business track |
| autonomous-artificial-lift | Operational | UNCHANGED — already operational for internal use | — | — |
| predictive-maintenance | Operational | UNCHANGED | — | — |
| automated-drilling | Operational | UNCHANGED | — | — |

**Note:** The nexus-external-product capability requires a prior **strategic decision**. Until the decision is made, no organizational build can begin. The 18–24 month lead time clock starts at month 0 of decision, not today.

---

## IT diff

| IT capability | Current status | Action required | Lead time | Critical path? |
|---|---|---|---|---|
| nexus-multi-tenant-architecture | Not started | **MUST BUILD** — re-architect core platform from single-tenant to multi-tenant SaaS; requires tenant isolation, separate compute environments, audit logging per tenant | 18 months | **Yes — longest IT track** |
| security-architecture-external | Not started | **MUST BUILD** — external access controls, SOC 2 Type II readiness, pen testing program, customer-facing security documentation | 12 months | No (parallel with multi-tenant build) |
| federated-learning-pipeline | Not started | **MUST BUILD** — enables model improvement from customer data without exposing raw historian data to Oxy or across tenants | 12–15 months | No (parallel) |
| nexus-external-api | Not started | **MUST BUILD** — versioned, documented, stable API for customer integration; contract SLOs; SDK documentation | 9 months | No (starts after multi-tenant foundation) |

---

## Blocking service constraints

| Service | Blocking constraint | Required change |
|---|---|---|
| nexus-core-platform | `tenancy: single` — all data and compute is in a single shared namespace | Must become `tenancy: multi-tenant-saas` — full tenant isolation at data, compute, and model layer |
| nexus-core-platform | `external_api: false` — no external-facing API exists | Must become `external_api: versioned-documented-stable` — contractual SLO, authentication, versioning |

These are the two hardest blockers. The multi-tenant re-architecture touches the safety-critical production layer of a system managing 27,000 wells. The refactor must be done without degrading internal availability SLOs. This is the primary risk of the entire transition — not commercial or legal, but platform stability during re-architecture.

---

## Data governance considerations

The `pi-historian-data` asset (50B+ records, decade+) is the source of model training data for autonomous-lift-optimization and predictive-maintenance-engine. If external customers' operational data flows into the same historian, two risks arise:

1. **Cross-tenant data leakage:** A model trained on combined data may reveal patterns specific to a competitor's operations. The federated-learning-pipeline (above) is the mitigation — train locally, share only gradient updates.
2. **Oxy competitive advantage erosion:** Oxy's decade of proprietary operational data is the moat. Customer data flowing in could contaminate or dilute it, or create legal disputes over model ownership and improvement attribution. Requires explicit contractual IP assignment language before any customer data touches Oxy's historian.

Governance action: legal review of data ownership and model IP terms must complete before any external customer data is ingested.

---

## Critical path

**Strategic decision (Month 0) → nexus-multi-tenant-architecture (18 months) = 18 months minimum**

The multi-tenant re-architecture is both the longest item and a hard dependency for nexus-external-api (which cannot be built until the underlying tenancy model is established). All other IT capabilities (security architecture, federated learning) can begin in parallel with the multi-tenant build.

The business capability build (separate product P&L, go-to-market, support model) runs in parallel with the IT build and is not on the critical path — it can be done in 12–15 months — but it requires the same strategic decision to start.

---

## Readiness verdict

**⚠ CRITICAL GAP**

The LOE floor arrives Q3–Q4 2026 (~2–4 months). Productization takes 18–24 months from decision. Even if the decision were made today, the product would not be ready until late 2027 or mid-2028.

The competitive window (before SLB/Halliburton/Baker Hughes deploy comparable products) closes at approximately October 2027. That window is already 17 months from today. The critical path (18 months) already exceeds the window.

**The exclusive window is effectively lost unless the strategic decision is made within the next 60 days and the productization timeline compresses to the low end (18 months).** At 18 months from decision in May 2026, launch = November 2027 — 2 months past the October 2027 cliff. The window is marginal, not comfortable.

The more realistic framing: the question is no longer "capture the exclusive window" but "minimize the time advantage competitors have when Oxy's product arrives." Every month of additional delay deepens the competitive deficit.

---

## Sequenced action plan

**Month 0 (May–June 2026): Decision gate**
- Leadership decision: proceed with Nexus productization
- Authorize capital allocation (~$40–60M estimate; requires board/CEO approval)
- Assign executive sponsor (LCV CEO candidate; Jackson taking CEO role June 2026 — this is his first major product decision)
- Begin security architecture scoping (can start pre-decision as preparatory work)

**Months 1–3 (Jun–Aug 2026): Foundation**
- Hire VP of Product, Nexus External (key hire; sets product philosophy)
- Begin multi-tenant architecture design phase (not implementation — design review required first)
- Security architecture: engage SOC 2 auditor, begin gap assessment
- Legal: draft data ownership and model IP terms for customer contracts
- Begin federated learning pipeline design

**Months 3–9 (Aug 2026 – Feb 2027): Core build**
- Multi-tenant architecture implementation (primary build phase — 6 of 18 months)
- External API specification (can draft before implementation is complete)
- Federated learning pipeline implementation
- Security architecture implementation (12-month track in parallel)
- First lighthouse customer conversations (pre-sales; do not commit to delivery date yet)

**Months 9–15 (Feb – Aug 2027): Integration and hardening**
- Multi-tenant architecture: testing and staging deployment
- External API: beta with one internal "customer" (simulate external use)
- SOC 2 Type II audit begins (12-month clock from audit start)
- Lighthouse customer: sign LOI, begin technical integration planning

**Months 15–20 (Aug 2027 – Jan 2028): GA readiness**
- Multi-tenant architecture GA (full deployment)
- External API GA (versioned, documented, contractual SLO)
- Security: SOC 2 report received
- First customer onboarded (target: before competitor product ships ~Q3 2029)

**Month 20+ (Jan 2028+): Revenue**
- Full commercial launch
- Add customers; exclusive window benefit (if any remains) concentrated here

---

## Dependencies on other configuration transitions

- **45q-cut-eor-pivot:** Shares no resource requirements; runs independently.
- **carbon-200-compliance-market-pivot:** No shared resources; both address LCV differently.
- **plant2-30lr-gigascale-buildout:** No direct dependency, but if Plant 2 FID triggers rapid LR confirmation and learning rate proves >30%, the Nexus external product's value proposition to future Plant 2+ operators strengthens considerably.

---

## Risk: what breaks this configuration even after threshold is crossed

From the configuration stress test:

1. **SLB/Halliburton counter-move:** If a major oilfield services firm acquires an AI/ML well operations startup in 2026–2027 and accelerates its own productization timeline, Oxy's competitive window compresses further. The 24-month competitor lead assumption is optimistic if a well-capitalized competitor makes a bolt-on acquisition.

2. **Internal cannibalization concern:** Permian Operations may resist externalizing Nexus if it fears that licensed access to competing operators could indirectly reduce Oxy's relative operational advantage. The internal P&L structure must ensure Nexus External revenue is clearly additive, not a transfer of competitive advantage.

3. **Safety liability:** A multi-tenant SaaS platform managing production optimization at customer wells creates product liability exposure if an optimization recommendation contributes to a safety incident at a non-Oxy site. Insurance, indemnification terms, and SLO limitations must be designed before first customer onboarding.

4. **Platform stability during re-architecture:** The multi-tenant refactor of a safety-critical 27,000-well system is the highest-risk single item. A major production disruption during re-architecture could cause Oxy to pause or roll back the project, losing months of timeline.
