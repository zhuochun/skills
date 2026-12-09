# Choose between neighboring skills

Choose by the question or output you need. See the [catalog](catalog.md) for
all skills and the [composition guide](composition-guide.md) for examples of
when to bring in another owner.

## Scope vocabulary

Name three things separately: **the subject** you are examining, **the question**
you need answered, and **the work** that must stay coherent. For example,
“checkout service” is the subject, “can the on-call team take it over?” is the
question, and “handover” is the work. The same service could instead be the
subject of a runtime map, capacity assessment, or code review.

A module is an in-process boundary; a codebase is a source and build boundary;
a service is an operated runtime boundary. A product is a customer-outcome
boundary; a platform is a shared enabling capability. These are not levels on
one size ladder. A migration transfers supported obligations from an old state;
a program coordinates concurrent or interdependent workstreams toward one outcome.

## Which skill owns the next decision?

| If you are choosing between... | Ask what is missing |
| --- | --- |
| Mapping, risk assessment, architecture improvement, and retrospective review | `software-system-mapping` explains what exists. `software-risk-assessment` judges a scenario or latent risk. `architecture-improvement-assessment` ranks structural opportunities before target selection. `retrospective-architecture-review` reopens one completed design in light of material later evidence. |
| Domain modeling, system design, service boundaries, and module design | `domain-modeling` settles meaning and rules. `software-system-design` connects responsibilities, state, and interfaces end to end. `service-boundary-design` examines deployment, data authority, and failure boundaries. `deep-module-design` concerns one interface or knowledge seam. |
| Discovery, prioritization, and prototyping | `product-opportunity-discovery` tests whether a problem and direction are worth pursuing. `product-opportunity-prioritization` allocates across framed bets. `disposable-prototyping` builds one runnable learning artifact, not production behavior. |
| Change specification, UX specification, implementation, and refactoring | `software-change-specification` makes accepted but ambiguous behavior testable. `experience-design-specification` settles the user experience. `scoped-change-implementation` delivers an authorized behavior change. `behavior-preserving-refactoring` improves structure without changing supported behavior. |
| Specification review, code review, and verification | `specification-review` challenges a decision-bearing draft. `code-review` challenges a diff against intent and risk. `software-verification` owns claims, oracles, and evidence. The author checking their own work is useful but isn't independent review. |
| Diagnosis, response, and learning | `software-failure-diagnosis` establishes the cause of an unexplained symptom. `incident-response-coordination` organizes an active response. `incident-learning` examines the restored incident for durable improvement. |
| Compatibility, rollout, and migration | `software-contract-evolution` governs independently changing consumers and producers. `controlled-release-design` governs exposure. `migration-planning` governs moving obligations and making the old state retireable. |
| Change execution, program coordination, and decision closure | `autonomous-delivery` integrates one authorized change; `technical-program-orchestration` coordinates truly interdependent workstreams; `decision-facilitation` helps an accountable owner close a decision. |
| Repository environment, platform, and operating ownership | `agentic-environment-engineering` owns how agents find, run, verify, and learn within a repository. `platform-capability-design` owns a shared service or enabling capability. `service-ownership-design` assesses whether a team can sustainably operate a service. |
| Research, writing, and coaching | `research-synthesis` reconciles source evidence. `technical-writing` turns accepted knowledge into a reader-ready artifact. `technical-growth-coaching` helps a learner develop and test judgment. |

## Keep decisions and evidence attributable

A downstream workflow should identify the result it relies on, its owner, and
whether it is accepted or proposed. Reuse an existing contract instead of
writing a duplicate. For a shared evidence key, repeat its human-readable label
and point to the owning contract.

A plan or check does not grant authority to release, accept risk, transfer
ownership, or make a consequential product decision. Leave those decisions
with their accountable owners.
