# Skill catalog

Choose the skill that owns the decision, artifact, or action you need. To compare
similar skills, see [skill boundaries and relationships](skill-boundaries.md).
Workflows identify evidence, uncertainty, and decision authority. Insufficient
inputs can lead to a conditional or `not ready` result.

Name the subject of interest, decision lens, and work or coordination unit
separately; each describes a different aspect of the request. See the
[scope vocabulary](skill-boundaries.md#scope-vocabulary).

## Invocation policy

Allow implicit invocation for these entry points, each of which handles a
distinct common request:

- `research-synthesis`
- `software-system-mapping`
- `deep-module-design`
- `decision-facilitation`
- `software-change-specification`
- `software-system-design`
- `experience-design-specification`
- `scoped-change-implementation`
- `behavior-preserving-refactoring`
- `software-failure-diagnosis`
- `specification-review`
- `code-review`

Set `policy.allow_implicit_invocation: false` in `agents/openai.yaml` for every
other catalog skill. These specialist, evaluator, planning, and control
workflows remain available through explicit `$skill-name` invocation and an
active entry-point workflow's routing guidance, without competing in the
default agent context.

This policy controls automatic selection; it does not rank skills or require a
sequence. Add another implicit entry point only when it owns a common request
that existing entry points cannot route reliably without knowing the
specialist's name.

## Choose by the artifact you need

Use the ownership column to narrow the choice and the output column to check
whether the skill produces what you need.

### Understand and design

| Skill | It owns | Primary output |
| --- | --- | --- |
| [`research-synthesis`](../skills/research-synthesis/) | Bounded synthesis of what papers, standards, official guidance, reports, datasets, and other high-trust sources collectively support | Bounded answer, claim-level provenance, contradictions, applicability, confidence, unresolved gaps, and stop rationale |
| [`product-opportunity-discovery`](../skills/product-opportunity-discovery/) | Customer opportunity and solution-direction learning before heavy implementation | Decision frame, opportunity model, hypotheses, alternatives, learning evidence, and bounded disposition |
| [`experience-design-specification`](../skills/experience-design-specification/) | How users understand and accomplish a bounded task in its target environments before consequential UX choices reach implementation | Reviewable concepts, task flows, reasoned interactions, platform adaptations, access and recovery behavior, and unresolved decisions |
| [`disposable-prototyping`](../skills/disposable-prototyping/) | Construction of one disposable runnable software artifact for a behavior, state, UI, or interaction design question | Local prototype, observation surface, fidelity limits, captured learning, and lifecycle route |
| [`software-system-mapping`](../skills/software-system-mapping/) | Evidence-ranked orientation to unfamiliar software and bounded cross-view journeys across experience, operations, domain state, systems, data, interfaces, and owners | Architecture-surface map, feature catalog, or stable journey spine, path traces, branches, contradictions, confidence, and next probes |
| [`domain-modeling`](../skills/domain-modeling/) | Problem-specific behavior, invariants, vocabulary, consequential classifications, and semantic contexts | Operational principles, compared models, classification choices, semantic boundaries, translations, and unresolved owner decisions |
| [`software-system-design`](../skills/software-system-design/) | Technical synthesis of a bounded capability across responsibilities, state, interfaces, and execution | Coherent end-to-end candidate, composition traces, alternatives, preserved commitments, and unresolved decisions or evidence |
| [`service-boundary-design`](../skills/service-boundary-design/) | Choosing whether service-level enforcement belongs in an existing deployment, an in-process module, a split or merged service, or stronger data and failure isolation | Boundary force matrix, scenario traces, enforcement choice, prerequisites, and focused module-design handoff when needed |
| [`deep-module-design`](../skills/deep-module-design/) | Read-only retain-or-redesign decisions for in-process knowledge, interfaces, seams, state, resources, and lifecycle semantics | Current baseline and alternatives, deep or composable growth strategy, honest contract, tests, and adoption or retirement direction |
| [`software-security-design`](../skills/software-security-design/) | Change-level secure-by-design and threat-modeling decisions before or during delivery, including AI or agent trust boundaries when applicable | Prioritized threat paths and explicit exclusions, `SEC-*` requirements, secure defaults, control and exception ownership, safe finding handling, executable assurance gates, residual risks, and defined disposition |
| [`platform-capability-design`](../skills/platform-capability-design/) | Self-service internal capabilities, paved roads, controls, and escape hatches | User-work evidence, capability boundary, interface, operating contract, and adoption slice |

### Assess, engineer, and decide

| Skill | It owns | Primary output |
| --- | --- | --- |
| [`product-opportunity-prioritization`](../skills/product-opportunity-prioritization/) | Product-level allocation among opportunities and bets across evidence, constraints, capacity, and learning horizons | Normalized candidate set, feasible portfolio options, priority rationale, dispositions, and review triggers |
| [`architecture-improvement-assessment`](../skills/architecture-improvement-assessment/) | Discovering and ranking structural opportunities, including evidence-backed drift and accumulated change cost, before a redesign target is selected | Ranked architecture improvement portfolio with justified evolution and evidence gaps distinguished |
| [`software-risk-assessment`](../skills/software-risk-assessment/) | Architecture scenario evaluation and latent risk discovery in existing software | Risks, non-risks, sensitivities, tradeoffs, unknowns, and evidence needs |
| [`service-capacity-engineering`](../skills/service-capacity-engineering/) | End-to-end demand, capacity, headroom, overload, and recovery behavior | Capacity model, operating envelope, falsification evidence, and overload controls |
| [`service-ownership-design`](../skills/service-ownership-design/) | Handover due diligence and sustainable lifecycle ownership | Ownership trace, cognitive-load assessment, model options, prerequisites, and transition |
| [`decision-facilitation`](../skills/decision-facilitation/) | Intent, authority, participation, alternatives, assumptions, tradeoffs, closure, and commitment for consequential or contested choices | Decision frame, authority map, challenge result, bounded disposition, commitments, and reopening conditions |
| [`specification-review`](../skills/specification-review/) | Independent read-only evaluation of a fixed specification, RFC, requirements set, behavioral contract, or decision-bearing proposal before downstream use | Prioritized integrity findings, decision-changing questions, specialist routes, readiness limits, and review outcome |

### Plan, coordinate, and control change

| Skill | It owns | Primary output |
| --- | --- | --- |
| [`software-change-specification`](../skills/software-change-specification/) | Pre-implementation intent, behavior delta, scope, invariants, affected surfaces, acceptance claims, unknowns, and readiness for one bounded change | Source-faithful specification delta, representative examples, `CHG-*` claims, routes, and readiness classification |
| [`technical-program-orchestration`](../skills/technical-program-orchestration/) | Multi-workstream outcome coherence, owned local loops, dependency and integration flow, evidence-labeled constraints, and replanning | Canonical program surface, delivery topology, workstream contracts and frontiers, dominant or coupled constraint model, integration state, evidence trend, and closure |
| [`software-contract-evolution`](../skills/software-contract-evolution/) | Shared contract semantics, compatibility, translation, deprecation, consumer adoption, and retirement policy | Actual-contract frame, compatibility matrix, evolution choice, adoption obligations, and retirement evidence |
| [`controlled-release-design`](../skills/controlled-release-design/) | Feature flags, exposure assignment, cohorts, release phases, and kill controls | Release contract, control topology, evidence, phase criteria, retreat, and cleanup |
| [`migration-planning`](../skills/migration-planning/) | Current-to-transition-to-target technical movement and authority transfer after the target and contract decisions are accepted | Migration state model with evidence-gated cutover, retreat or compensation, retireability, retirement, and cleanup |

### Implement, diagnose, and verify

| Skill | It owns | Primary output |
| --- | --- | --- |
| [`agentic-environment-engineering`](../skills/agentic-environment-engineering/) | Read-only diagnosis, Bootstrap, Retrofit, and Renew of repository paths for coding-agent work across the software lifecycle | Task-path gaps and repair owners; or paths bounded by demonstrated work classes, Retrofit improvement/no-op, and Renew dispositions with separate promotion evidence |
| [`autonomous-delivery`](../skills/autonomous-delivery/) | Specialist coverage and completion of an authorized change through applied or reused judgments, integration, repair, and verification | Delivered change, executed evidence, reviewable debrief, and precise human gates or re-entry state |
| [`scoped-change-implementation`](../skills/scoped-change-implementation/) | Authorized bounded behavior change through coherent vertical slices, with outcome and workload fit checked against implementation evidence | Maintained code, behavior evidence, completed ownership, deviations, and remaining gaps |
| [`behavior-preserving-refactoring`](../skills/behavior-preserving-refactoring/) | Structural improvement without intentional supported-behavior change | Consolidated ownership, refactoring-safe evidence, retired old paths, and equivalence limits |
| [`software-failure-diagnosis`](../skills/software-failure-diagnosis/) | Causal investigation of bugs, regressions, intermittent failures, and performance degradation | Symptom contract, evidence loop, competing hypotheses, supported cause, and repair boundary |
| [`code-review`](../skills/code-review/) | Independent read-only review of a bounded software change | Prioritized evidence-backed findings, questions, scope limits, and residual risks |
| [`software-verification`](../skills/software-verification/) | The claim-to-evidence lifecycle, including architecture testing: designing falsifiable methods and fixed oracles, then reusing or executing evidence without moving criteria after observation | Risk-to-evidence portfolio plus per-claim results, check-effectiveness evidence, counterexamples, enforcement and coverage limits, and gaps |

### Communicate knowledge

| Skill | It owns | Primary output |
| --- | --- | --- |
| [`technical-writing`](../skills/technical-writing/) | Reader-task-specific technical documentation and evidence-grounded technical blog posts without taking over source decisions | Verified tutorial, how-to guide, explanation, reference, procedure, runbook, or technical article with visible source and freshness limits |

### Operate, learn, and renew

| Skill | It owns | Primary output |
| --- | --- | --- |
| [`incident-response-coordination`](../skills/incident-response-coordination/) | Live stabilization, accountable command, delegated workstreams, and response communication | Operational picture, impact trend, command decisions, workstreams, recovery criteria, and handoff |
| [`observability-design`](../skills/observability-design/) | Prospective measurement contracts and the live telemetry-to-decision-to-action loop after representative operation | Execution-path map, signals, navigation, alerts, runtime counterexamples, contract deltas, routing, control-path, and learning findings |
| [`incident-learning`](../skills/incident-learning/) | Learning from incidents, near misses, and operational surprises | Evidence timeline, local perspectives, model gaps, protective capacity, and branching follow-through |
| [`retrospective-architecture-review`](../skills/retrospective-architecture-review/) | Reconsidering one selected completed design after material implementation or operational learning changes its premises | Knowledge delta, durable commitments, candidate comparison, and retain/quarantine/prune/reshape/rebuild route |

### Develop technical capability

| Skill | It owns | Primary output |
| --- | --- | --- |
| [`technical-growth-coaching`](../skills/technical-growth-coaching/) | Adaptive engineering learning through explanation, inquiry, practice, feedback, and transfer | Diagnosed learning gap, useful explanation or next practice action, observed progress and limits, and necessary support |
