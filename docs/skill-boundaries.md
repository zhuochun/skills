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

## Which result do you need?

| Situation | Boundary |
| --- | --- |
| Inheriting a service | `software-system-mapping` inventories behavior. `code-review` evaluates risks, access, staffing and ownership readiness. Actual transfer stays with the people responsible. |
| Choosing a direction | `software-system-mapping` investigates the problem. `decision-facilitation` compares bets. `software-system-design` specifies the chosen behavior. |
| Testing an idea | `scoped-change-implementation` isolates a disposable prototype. Its result can inform a decision. Adoption needs separate authorization. |
| Assessing a draft | `code-review` challenges a fixed proposal. `software-system-design` owns revisions to its meaning. Keep the evaluator independent when required. |
| Fixing a symptom | `software-failure-diagnosis` establishes cause. `scoped-change-implementation` owns the repair once authorized. Known-cause repairs can start there. |
| Changing structure | `decision-facilitation` ranks opportunities. `software-system-design` designs the selected boundary. `scoped-change-implementation` preserves observable behavior during a refactor. |
| Demonstrating correctness | Ordinary checks stay with implementation. `code-review` owns independent challenge or a separate verification contract. Executing a check and judging its adequacy are distinct tasks. |
| Transition | `software-system-design` handles mixed client versions. `autonomous-delivery` handles migration, exposure and retirement. A plan grants no execution authority. |
| Outage | `incident-response-coordination` supports stabilization. `engineering-learning` reconstructs surprises after recovery and handles near misses. |
| Sharing knowledge | `software-system-mapping` synthesizes sources. `technical-writing` produces a reader artifact. `engineering-learning` develops the learner's own judgment. |

## Keep decisions and evidence attributable

A downstream workflow should identify the result it relies on, its owner, and
whether it is accepted or proposed. Reuse an existing contract instead of
writing a duplicate. For a shared evidence key, repeat its human-readable label
and point to the owning contract.

A plan or check does not grant authority to release, accept risk, transfer
ownership, or make a consequential product decision. Leave those decisions
with their accountable owners.
