# Skill composition guide

Combine skills when a request needs decisions or artifacts from several
owners. These examples are optional routes through the catalog. Reuse accepted
results, keep uncertainty visible, and stop when the request is answered.

Before composing, name the subject of interest, the missing decision lens, and
the work or coordination unit separately. Terms such as service, platform,
product, architecture, change, and program can cross those axes; see the
[scope vocabulary](skill-boundaries.md#scope-vocabulary). Choose skills by the
decisions needed, regardless of how large the subject sounds.

## Choose the actual work unit

Use the lifecycle to locate work, then choose the skill by the decision or action
still needed. These rows are entry points, not stages that every change must visit.
Learning, design, verification, and operational feedback can recur within one slice.

| Work in progress | Start with | Add another lens only when |
| --- | --- | --- |
| Decide whether a customer problem merits investment | `product-opportunity-discovery` | Competing opportunities need allocation: `product-opportunity-prioritization` |
| Understand what existing software does and how it works | `software-system-mapping` | A failure scenario needs risk judgment with `software-risk-assessment` |
| Find latent risks or assess a consequential architecture scenario | `software-risk-assessment` | A consequential claim needs `software-verification` |
| Find and rank structural improvements | `architecture-improvement-assessment` | A selected capability needs end-to-end design with `software-system-design` |
| Reconsider one completed design after material new learning | `retrospective-architecture-review` | A replacement option has consequential scenarios for `software-risk-assessment` |
| Diagnose an unexplained failure or regression | `software-failure-diagnosis` | A supported cause defines an authorized repair: `scoped-change-implementation` |
| Resolve an accepted change's intended behavior | `software-change-specification` | Meaning or invariants are disputed: `domain-modeling`; consequential user interaction is unsettled: `experience-design-specification` |
| Choose a technical arrangement | `software-system-design` for interacting responsibilities, state, and execution; `deep-module-design` for one interface or knowledge boundary | A separate deployment, data-authority, or failure-enforcement choice needs `service-boundary-design` |
| Answer one question by running a disposable artifact | `disposable-prototyping` | Observations expose a missing product, semantic, experience, or technical decision |
| Deliver a ready behavior change | `scoped-change-implementation` | A missing specialist decision blocks the affected slice; routine code choices stay with the executor |
| Take an authorized change through completion | `autonomous-delivery` | Check actual specialist triggers before dependent work; apply or reuse sufficient judgments and integrate their results through verification |
| Improve structure while preserving supported behavior | `behavior-preserving-refactoring` | An unresolved interface decision needs `deep-module-design`; changed meaning or support needs a separate behavior-change decision |
| Challenge a fixed candidate or establish evidence | `specification-review` for artifact integrity; `code-review` for a software diff; `software-verification` for claims and evidence | Consequential architecture assumptions need independent `software-risk-assessment` |
| Control exposure or transfer existing authority | `controlled-release-design` for exposure; `migration-planning` for movement and retirement | Independently evolving contracts need `software-contract-evolution`; concurrent workstreams need `technical-program-orchestration` |
| Observe, restore, or learn from operation | `observability-design` for signals and their use; `incident-response-coordination` during a live incident; `incident-learning` after it | Cause is uncertain: `software-failure-diagnosis`; later learning changes one completed design's premises: `retrospective-architecture-review` |

For an agent-assisted delivery slice, keep one primary executor responsible for
integration, checks, cleanup, and the completion report. Bring specialist advice
and evidence planning into the work while decisions are still cheap to change,
without creating a serial handoff chain. This execution role keeps the slice
coherent; it does not prescribe a one-person team or replace specialist judgment.
Preserve required review independence and accountable release authority.

Security, capacity, compatibility, operating ownership, and platform concerns can
arise throughout the lifecycle. Apply their specialist lenses where the question
arises; the lifecycle position alone does not require them. A small clear change
can start with its executor and repository checks.

## Choose an interaction mode

Start with the lightest mode that can answer the request:

- **Direct specialist:** Use one skill as an independent starting point when it
  owns the decision, artifact, or action. It inspects available evidence and
  returns a result without requiring a prior skill invocation.
- **Peer lenses:** Apply two or more skills as distinct judgments on the same
  subject when their findings should coexist or disagree. Compare the findings
  without making one skill the producer or authority for another. A shared
  context does not create independent certification.
- **Dependent handoff:** Let a downstream skill consume another owner's result
  only when its work depends on that decision, evidence, or artifact.
  Preserve whether the result is proposed, accepted, or unresolved, who has
  authority, and the remaining uncertainty.
- **Reflective application:** Apply a skill's lens to the current session, the
  skill collection, a plan, a workflow, or an output to improve how the work
  proceeds. Treat the result as self-challenge, not independent review or
  certification.

A skill can route work or return a partial or not-ready result when required
evidence, authority, or subject state is missing. Mix
modes as needed, but do not turn optional peer or reflective use into a required
sequence.

## Common compositions

### Accepted behavior to coherent technical design

Use `software-system-design` when a capability's responsibility, state, interface,
or execution decisions must be resolved together. It can inspect available evidence
and propose a design directly; a prior specification is not mandatory. When behavior
is ambiguous, `software-change-specification` resolves that contract and keeps
unaccepted technical choices conditional.

System design traces the complete operation, compares a consequential alternative,
and identifies missing evidence. Compose focused domain, module, service, security,
or compatibility judgment only where needed, then integrate the result into the
same design. Use `software-risk-assessment` to independently challenge
consequential quality claims and `software-verification` to define evidence
methods and evaluate results. Keep ready changes with their executor; a feature
does not require a new architecture artifact just because it spans several files
or a complete operation.

### Intended outcome to experience design

Use `experience-design-specification` directly when the missing decision is how
users understand and complete a task. It can start from available evidence and
return a labeled proposal without requiring a prior discovery invocation.
Frame relevant target environments before selecting flows, preserve shared
concepts, and explain consequential platform differences in the same design.
Route unresolved value or usability hypotheses to `product-opportunity-discovery`,
and authorized runnable probes to `disposable-prototyping`. Feed observations back
into the proposal. When a change involves UX, `software-change-specification`
first checks whether accepted experience decisions cover the affected behavior.
It reuses sufficient decisions directly and reads and applies
`experience-design-specification` for consequential gaps or contradictions.
It resumes with accepted decisions and unresolved UX dependencies.
Keep one canonical record instead of copying the design. Backend-only changes
skip this composition; settled small edits need no full design artifact.
A fixed consequential proposal may receive
`specification-review`, which does not establish user success or accessibility.

### Research evidence into specialist judgment

```text
research-synthesis for the bounded cross-source question
  + software-system-mapping when applicability depends on how a current software subject actually works
  -> product-opportunity-discovery for customer opportunity and product-value learning
  -> domain-modeling, software-risk-assessment, or another specialist for subject-matter judgment
  -> decision-facilitation when accountable weighting and closure are still needed
```

A request to compare papers, reports, standards, official guidance, or competing
evidence can stop after `research-synthesis`, even if the brief may inform a later
decision. When that decision depends on current-system traces, direct customer
evidence, local domain authority, regulated applicability, causal diagnosis, or
verification design and execution, obtain those inputs from their owners.
External literature cannot substitute for them.

### Evidence into learner understanding

```text
supplied, inspected, or research-synthesized subject evidence
  -> technical-growth-coaching for engineering understanding, judgment, practice, and transfer
  -> technical-writing when the requested durable reader artifact is technical
```

`technical-growth-coaching` adapts explanation, inquiry, practice, and support to
the observed learning gap. A compact explanation can complete the request;
detailed exercises or delegation guidance load only when needed. It preserves
learner reasoning without claiming expertise from one exchange. Resolve factual
disputes through supplied evidence, `research-synthesis`, or the accountable
subject owner before teaching the disputed claim as fact.

### Technical evidence into a reader artifact

```text
research-synthesis, specialist decision artifact, implementation evidence, or operational knowledge
  -> technical-writing when an explicit reader needs a tutorial, how-to guide, explanation, reference, procedure, runbook, or technical article
  -> source or domain owner challenge for consequential claims
  -> representative reader walk-through or proportionate execution check for functional quality
```

Let the upstream owner decide the product, domain, architecture, operational, support, or evidence claim. `technical-writing` selects the reader function, preserves provenance and uncertainty, shapes the reading path, and verifies commands, examples, links, and task success. Route `SKILL.md` authoring to `skill-creator` rather than composing technical writing as a second authoring contract.

### Specification before downstream use

```text
product, domain, architecture, contract, decision, or software-change producer
  -> fixed specification, RFC, requirements set, behavioral contract, or decision-bearing proposal
  -> specification-review for independent artifact-integrity findings and readiness limits
  -> producer or accountable owner applies accepted repairs
  -> specialist evaluation only where a finding exposes a substantive unresolved judgment
  -> implementation, adoption, or decision when the accountable owner accepts the remaining limits
```

Use `specification-review` when ambiguity can propagate into consequential
downstream work. It finds contradictions, competing interpretations, hidden
decisions, unsupported claims, missing boundaries or failure behavior, and
wording loopholes without rewriting the candidate. A small clear reversible
action can bypass the pass. Editorial documents remain with `technical-writing`,
architecture fitness with `software-risk-assessment`, and code candidates
with `code-review`.

### Security-sensitive software change

```text
accepted product, domain, and software-change behavior
  -> software-security-design when attacker-controlled inputs, protected data
     or effects, identity, secrets, dependencies, tenant boundaries,
     privilege, AI agents, or unsafe defaults create material security decisions
  -> prioritized THR-* paths, explicit exclusions, fixed CHG-* and SEC-*
     requirements, safe finding handling, and owned residual risks
  -> specification-review for artifact integrity
  -> a fixed independent-security-challenge handoff to a named reviewer when
     consequence or governance requires distinct subject-matter judgment
  -> one scoped-change-implementation executor using repository and framework
     secure paths
  -> code-review for implementation defects and requirement conformance
  -> software-verification for fixed security claims and method limits
  -> accountable release and residual-risk decision
```

Security design enters only when the threat or control decision has material
value. A local change governed by unchanged repository security policy can
proceed through ordinary implementation and review. `software-security-design`
produces the security contract; it does not implement controls, certify its own
design, or replace independent challenge. High-assurance work remains not ready
for its dependent action when the required independent reviewer, evidence, or
safe handling channel is unavailable. `ready for accountable decision` is not
implementation readiness; implementation readiness requires accepted material
security rules and residual risks plus named verification and challenge gates.
Stable recurring findings should move into safe defaults, shared APIs,
repository checks, or platform controls instead of remaining reviewer memory.

### Bounded software change

Let the active agent continue within the accepted outcome and authority. Use
the existing issue, specification, design, or task as the canonical context;
add durable state only when ownership or re-entry needs it. A host goal runtime
owns continuation, pause, resume, and status when one is active.

Choose one primary executor by the requested effect: `scoped-change-implementation`
for intended behavior and `behavior-preserving-refactoring` for pure structure.
Route unresolved behavior to specification, interacting structural decisions
to system design, and other missing judgments to their specialists. Integrate
accepted decisions before dependent work without rerunning their whole workflows.

Required independent review and verification keep their own criteria. Resolve
applicable findings, independently confirm material review fixes, and reuse
unaffected evidence. Close against the requested outcome, including the running
consumer path when required; component completion or local checks alone do not
establish that outcome. Existing authorization carries forward; new scope or
consequential actions still require their own authority.

### Session boundary or non-obvious re-entry

```text
active work remains in the current session while continuation is obvious
  -> update the existing canonical resume surface only for a pause, session change, context reset, delegation, or non-obvious re-entry
  -> next agent rechecks linked canonical state and resumes from the named frontier
```

Keep specifications, plans, ADRs, issues, commits, diffs, and program surfaces canonical. When one of those surfaces owns resume state, update it when authorized. Use session-local transport only when the next agent can access the same environment; cross-environment continuation needs a shared canonical location. Continuation never transfers missing authority. Do not create routine stage-to-stage paperwork inside an uninterrupted composition.

### Cross-view journey walkthrough

```text
supplied, recovered, expected, or current-versus-expected cross-view journey
  -> software-system-mapping for one stable scenario spine across experience, operations, domain state, systems, and interfaces
customer-only touchpoints, pain, emotion, adoption, need, or value
  -> product-opportunity-discovery directly
  -> domain-modeling when terms, rules, events, states, or invariants are disputed
  -> broaden software-system-mapping orientation when the current-system path is still missing
  -> disposable-prototyping only when a runnable artifact is needed
```

Keep product, operational, domain, and system views as aligned lanes of one journey rather than independent pictures. Normal and exception paths are branches inside that journey. Alternative-futures scenario planning asks a different question and should not be composed as another journey branch.

### Product opportunity to delivery

```text
product-opportunity-discovery
  <-> product-opportunity-prioritization when opportunities or bets compete
  <-> software-system-mapping when one outcome must be aligned across experience, operations, domain state, systems, and interfaces
  <-> disposable-prototyping when a local runnable artifact can retire one behavior, state, UI, or interaction uncertainty
  -> domain-modeling when business meaning, rules, or invariants need design
  -> service-boundary-design and deep-module-design when structure is in question
  -> software-change-specification when an accepted change remains too ambiguous for safe delegation
  -> technical-program-orchestration when accepted delivery has several concurrent or interdependent workstreams
  -> co-design observability, verification, and controlled release when applicable
  -> scoped-change-implementation in coherent vertical slices
  -> code-review and software-verification
  -> accountable promotion and product-outcome review
  -> discovery and prioritization reopen when evidence contradicts the bet
```

An opportunity can be stopped, reframed, or left in discovery without entering delivery. Mandatory security, regulatory, contractual, reliability, or end-of-life work can enter the feasible portfolio without masquerading as a customer opportunity, but its authority and proportional scope must remain explicit.

### New or changing business capability

```text
domain-modeling
  -> service-boundary-design, when deployment/data/ownership is in question
  -> software-contract-evolution, when a shared API, event, schema, protocol, or library contract changes
  -> deep-module-design
  -> software-risk-assessment, when consequences justify it
  -> decision-facilitation
  -> software-change-specification, when the accepted change needs a bounded implementation-ready behavior contract
  -> technical-program-orchestration, when delivery has several concurrent or interdependent workstreams
  -> migration-planning, when the accepted target requires material state,
     consumer, authoritative-path, execution, infrastructure, or authority
     movement through controlled transition states, retireability, and retirement
  -> co-design observability, verification, and controlled release when they apply
  -> scoped-change-implementation in coherent vertical slices
  -> code-review
  -> software-verification for the required claim set
  -> accountable promotion, abort, or risk decision
  -> audit mode of observability-design after representative use
```

### Feature spanning multiple services

```text
domain-modeling
  -> service-boundary-design
  -> software-contract-evolution for changed APIs, events, schemas, protocols,
     translations, consumer adoption, and retirement obligations
  -> technical-program-orchestration for the canonical program surface,
     workstream drivers and frontiers, delivery topology, integration contracts,
     evidence-labeled dominant or coupled constraints, and decision cadence
  -> keep each workstream's accepted decisions and evidence in its existing local surface
  -> deep-module-design in each affected codebase
  -> co-design:
       observability-design for end-to-end and component evidence
       controlled-release-design for authoritative assignment and mixed states
       software-verification for claims, methods, and oracles
  -> scoped-change-implementation in each affected codebase
  -> code-review for each bounded change and the composed workflow
  -> software-verification for local and end-to-end claims
  -> accountable promotion or abort
  -> audit mode of observability-design after representative use
```

Do not let each service independently decide feature exposure when the workflow requires a consistent cohort. Assign once, propagate context, observe end-to-end outcomes, and retain local kill controls only where they govern distinct hazardous effects.

### Shared API, event, or schema evolution

```text
domain-modeling, when meaning or context differs across participants
  -> software-contract-evolution for the actual contract, compatibility matrix,
     translation, deprecation, consumer adoption, and retirement evidence
  -> technical-program-orchestration, when migration has several concurrent or interdependent adoption workstreams
  -> migration-planning, when consumers or state must move through controlled
     contract transition states, authority transfer, retireability, and retirement
  -> observability-design and software-verification for named evidence
  -> scoped-change-implementation, code-review, and software-verification
  -> accountable support, promotion, and retirement decisions
```

Do not remove the old contract because a deadline elapsed or current telemetry is quiet. Match exit evidence to the obligation being retired: consumer drainage, behavioral comparison, state reconciliation, or fencing of stale executors.

### Inheriting a brownfield service

Start with the **Inherited service** and **Ownership handover** paths in
[Software System Mapping](../skills/software-system-mapping/references/architecture-surface-map.md#fast-paths).
Build two linked artifacts for the handover decision.

- **Feature catalog or map.** Use one row per capability. Record the consumer
  and promised outcome, trigger and entry point, main runtime and data path,
  dependencies, owner, and current status with dated evidence. Reconcile the
  handover inventory with deployed routes, jobs, subscriptions, flags, older
  consumers, historical data paths, and manual procedures as applicable.
  Mark where use, reachability, or ownership remains unknown. Include low-frequency
  and compatibility paths even when ordinary traffic does not exercise them.
- **Handover risk list.** Link each item to a feature or shared dependency.
  Record the triggering condition, affected consumers or outcomes, detection
  and recovery, available evidence, and what remains to confirm. Give each
  consequential item a person or team to ask or a specific check to run, and
  name the handover decision that the answer could change.

Walk through features in depth when a broken promise would have material
consequences, a path crosses a trust boundary or creates a durable or external
effect, or failure would be hard to detect or recover from. Use the cross-view
journey to compare the outgoing team's description with available evidence
from code, deployed configuration, or observed runs. Follow the trigger
through visible completion and inspect the failure, retry, or manual recovery
branches that matter for that feature.

```text
software-system-mapping for the inventory and selected journeys
  -> software-risk-assessment for latent risk discovery and consequential architecture scenarios
  -> software-security-design when the mapped trust boundaries or controls raise
     a material security design decision
  -> software-verification for consequential claims that need evidence
  -> service-ownership-design for handover questions, temporary cover, and transfer conditions
```

For an annual export still scheduled for legacy tenants, check the last
eligible run and evidence of delivery. Ask the outgoing team how they would
detect a missed run, who can rerun it, and whether a rerun can send duplicate
exports. If telemetry covers only the last 30 days, leave annual execution
unverified until evidence covers an eligible run.

Stop the initial pass when the team can explain the mapped capabilities and
has a confirmation or verification action for each material open risk. Route
observed, unexplained failures to `software-failure-diagnosis`. Use the audit
mode of `observability-design` to evaluate the live response loop, or its design
mode when future signals need to be defined. Route unresolved business meaning
or structural decisions to `domain-modeling`, `service-boundary-design`, or
`deep-module-design` as applicable. Use `behavior-preserving-refactoring` for
authorized structure-only repair and `controlled-release-design` before the
first consequential feature rollout.

### Existing software scope with recurring structural friction

```text
architecture-improvement-assessment
  -> software-system-mapping, when an unfamiliar module, service, subsystem, or capability needs evidence-ranked orientation
  -> domain-modeling, for semantic confusion
  -> service-boundary-design, for deployment/data/ownership coupling
  -> deep-module-design, for local structure and interfaces
  -> behavior-preserving-refactoring for authorized structural execution
  -> migration-planning, only when the selected target needs material movement,
     controlled transition states, authority transfer, cutover, retireability,
     and retirement
```

Use this route when the decision is which structural opportunity deserves attention first. If one completed design is already selected and material implementation or operational learning has changed its premises, start with `retrospective-architecture-review` instead of running a second broad assessment.

For accepted architecture commitments, start directly with `software-verification`
to define or run architecture tests, including check-effectiveness controls and
enforcement evidence. Use `architecture-improvement-assessment` when the question is which
structural costs or drift deserve investment; consume test results without treating
them as proof of untested qualities.

### New or existing repository setup

```text
agentic-environment-engineering
  -> choose evidence-first Bootstrap, task-centered Retrofit, or correction-driven Renew
  -> trace grounded representative scenarios from effective AGENTS instructions through minimum sufficient authority, including plausible competing authorities until resolved, commands, focused feedback, and broader evidence
  -> improve document function and retrieval through technical-writing when accepted meaning is fixed
  -> compose domain-modeling for semantic conflict, software-system-mapping for an unfamiliar path, or architecture-improvement-assessment only when several structural opportunities need ranking
  -> use software-verification strategy mode to fix a missing or stale claim-to-evidence contract, then implement or wire the fixed repository-owned artifacts
  -> software-contract-evolution before changing, deprecating, or retiring the semantics of a supported or independently consumed command
  -> skill-creator when repeated local procedure warrants a new or materially revised repo skill
  -> verify usable Bootstrap with renewal intake enabled only when justified or explicitly deferred; Retrofit improvement or evidence-backed no-op; or an explicit Renew disposition
  -> require accepted correction and passing replay, contrast, and guardrail evidence for Renew promotion; keep rejection, insufficient evidence, and task-local outcomes valid without an environment change
```

Readiness assessments stop after scoped read-only diagnosis and actionable
findings. Reuse sufficient evidence when moving into authorized lifecycle work.

Start with the repository and its existing systems of record. Setup owns its
authorized harness edits instead of delegating them to a generic implementation
stage. An explicit bootstrap, retrofit, renew, or agent-ready request includes
behavior-preserving repository knowledge reorganization and implementation or
wiring of verification artifacts for fixed claims; it does not authorize new
meaning, product behavior, architecture decisions, or production restructuring.
In Bootstrap, inspect before interviewing and block only scaffolding dependent
on unresolved consequential choices. Materialize local reversible defaults;
enable renewal intake for repeated agent work, recurring intervention, or an
accepted automation goal, otherwise defer it with an activation signal.
Preserve product behavior, baseline failure identity, and compatibility in
Retrofit. In Renew, qualify the correction, trial reusable candidates at their
lowest durable owner, and record a disposition. No environment change may be
the correct evaluation result; only promotion requires passing trial evidence.
Do not call bootstrap complete when the accepted runtime or a required official
command path is unavailable or failing. Direct checks that bypass prerequisites
are supplemental only.

A setup or agent-ready request does not authorize deletion of a pre-existing
path; each deletion needs explicit exact-target authority and any required
consumer or compatibility evidence. Before deleting a replaced tracked or
supported path, prove replacement use. Enable unattended automation only after
its artifact, command, and evidence loop are stable; bound permissions, resource
budgets, pause paths, review capacity, retries, cleanup, and stop conditions.
Enforce hard rules or label them advisory. Promotion criteria do not grant
execution permission; reuse existing explicit task or adopted policy authority
and leave uncovered commit, push, or publication actions blocked.

Composition remains conditional. When a needed specialist workflow is installed
and the work is authorized, obtain its result and resume setup instead of treating
the route itself as completion. Otherwise route only the blocked slice. Keep
cross-repository skills installed or plugin-provided, and create a repo skill
through `skill-creator` only for stable local procedure. Use
`technical-program-orchestration` only when the retrofit becomes several
interdependent workstreams, and
`platform-capability-design` only when repeated cross-context demand warrants a
supported self-service product.

### Contested technical choice

```text
software-risk-assessment, when assumptions need technical analysis
  -> decision-facilitation
  -> technical-program-orchestration, when coordination spans several concurrent or interdependent workstreams
  -> migration-planning, only when adopting the decision requires genuine
     technical movement, controlled transition states, retireability, and retirement
  -> co-design verification, observability, and optional controlled release
  -> scoped-change-implementation
  -> code-review and software-verification
```

### Active production incident

```text
incident-response-coordination
  -> stabilize customer impact and establish delegated workstreams
  -> software-failure-diagnosis for uncertain technical cause
  -> scoped-change-implementation for an authorized repair
  -> code-review and software-verification as urgency and consequence allow
  -> controlled recovery, stability evidence, and accountable closure
  -> incident-learning after restoration
```

The incident commander owns response priorities, risk decisions, and closure. The coordinator keeps mitigation, diagnosis, communications, and recovery coherent; it does not replace technical workstream owners or perform the later learning review during active response.

### Bug, regression, or performance failure

```text
software-failure-diagnosis
  -> scoped-change-implementation, only when repair is authorized
  -> code-review
  -> software-verification when the repair has broader claims
  -> incident-learning when the failure carries operational or organizational learning
```

### Behavior-preserving structural change

```text
deep-module-design for a current design question, or retrospective-architecture-review when accumulated learning leaves the target undecided
  -> behavior-preserving-refactoring
  -> code-review
  -> software-verification when equivalence is consequential
  -> accountable decision on any intentional behavior retirement
```

### Platform and service operating model

```text
platform-capability-design
  -> service-capacity-engineering
  -> service-ownership-design
  -> software-risk-assessment
  -> decision-facilitation
```

### Incident-driven renewal

```text
incident-response-coordination, during an active incident
  -> incident-learning after restoration
  -> audit mode of observability-design for detection, diagnosis, paging, or routing gaps
  -> design mode of observability-design for signal-contract gaps
  -> software-verification for escaped behavior, claim, oracle, or evidence gaps
  -> software-failure-diagnosis for an unresolved technical cause
  -> software-verification for a defined regression or resilience claim
  -> domain-modeling, architecture-improvement-assessment, deep-module-design,
     or service-boundary-design for focused model or structure gaps
  -> service-capacity-engineering for overload and recovery gaps
  -> controlled-release-design for exposure gaps, or migration-planning for
     technical movement, transition-state, authority, or retirement gaps
  -> service-ownership-design or decision-facilitation for authority gaps
  -> update a runbook, automation, or local process directly when sufficient
  -> retrospective-architecture-review only when accumulated learning creates a material foundational design question
```

One incident may produce several independent follow-ups. Route each finding to
the skill it needs; retrospective architecture review applies only when its
design question arises.

### Retrospective architecture review by dominant design question

```text
in-process knowledge, state, or interface question
  -> deep-module-design as the primary lens
  -> behavior-preserving-refactoring for an authorized structure-only route

deployment, data authority, failure, or operating-ownership question
  -> service-boundary-design when deployment, data, failure, or ownership is involved
  -> software-risk-assessment for consequential quality claims
  -> scoped-change-implementation or behavior-preserving-refactoring after the target is accepted

cross-boundary quality scenario, multi-service system, or wider estate question
  -> software-risk-assessment
  -> decision-facilitation for accountable closure when needed
  -> migration-planning, scoped implementation, change review,
     and independent verification execution before consequential cutover
```

A capability may fit any of these routes. Follow its modules, services, data,
runtime, and owners to choose one. The retrospective architecture reviewer works
read-only on one selected completed design, and only when implementation,
repeated change, operation, support, or ownership has materially changed what is
known about that design. General portfolio ranking and a second attempt at a
weak initial design remain outside its scope.

The reviewer compares alternatives against the current or minimally consolidated
design as a credible baseline. It may recommend retain or quarantine when
evidence does not justify change, and names the skills needed for deeper design,
scoped implementation, behavior-preserving refactoring, controlled release, or
verification. The accountable human confirms support-policy changes, route
selection, cutover, and residual-risk acceptance. Checks run by the builder may
support the decision; they do not establish an independent equivalence verdict.

## Applying the collection in a large organization

1. Start read-only on a completed or pending real decision.
2. Bind the skill to local repositories, domain language, ADRs, ownership, telemetry, incidents, policies, and supported environments.
3. Preserve the decision owner, affected owners, operators, evidence owners, and risk acceptor.
4. Increase scenario breadth, independent evaluation, and retained evidence with consequence and irreversibility.
5. Measure improved decisions and avoided failure, not report length.
6. Review a skill after incidents, platform or governance changes, and repeated user workarounds.
