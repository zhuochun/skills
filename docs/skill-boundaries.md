# Skill boundaries and relationships

Use this guide to choose between neighboring skills and separate artifact
production from evaluation. For common multi-skill routes, see the
[composition guide](composition-guide.md).

Each skill has a defined scope and authority; a broad request does not expand
them. Independent evaluation requires more than the producer's confidence.

## Autonomous delivery and specialist ownership

`autonomous-delivery` owns the primary executor's continuity for one authorized
change, including discovery, routing, integration, repair, verification, and
the debrief. It checks material specialist triggers before dependent work and
closure, integrating applied or sufficient reused results into the change.
Specialist skills retain their decisions and evidence contracts;
the executor reads and applies needed workflows rather than treating a route
as completed work. `scoped-change-implementation` owns ready behavior changes,
while `technical-program-orchestration` owns shared steering only when concurrent
or interdependent workstreams need it. A small fix needs neither program
machinery nor separate lifecycle documents.

Routine reversible choices proceed within accepted intent and authority.
Consequential meaning, schema, policy, compatibility, or architecture decisions
remain with the accountable owner when not already accepted. Prepare concrete
proposals and isolated evidence before pausing the dependent action; continue
safe independent work. Post-review does not authorize prior irreversible effects
or replace required independent evaluation, release controls, or cutover authority.

## Scope vocabulary

Do not force module, codebase, service, platform, product, change, and program
into one size hierarchy. Before routing work, name three independent things:

| Axis | Question | Typical terms |
| --- | --- | --- |
| **Subject of interest** | What named thing and boundary are being examined? | module, codebase, service, subsystem, platform, product, capability, system, estate |
| **Decision lens** | What judgment or action is missing? | research synthesis, domain modeling, architecture orientation or assessment, boundary or ownership design, capacity, observability, incident response or learning |
| **Work or coordination unit** | What state must remain coherent while work moves? | bounded change, migration, workstream, technical program |

These are roles in the current request, not mutually exclusive types. A
platform may be made of services and offered as an internal product; a
capability may cross codebases and services; a service may be the subject of
domain, architecture, ownership, capacity, or incident work.

Use the terms consistently:

- **Software** is the broad medium of this catalog, not an architecture level.
  A **system of interest** is the declared subject boundary for the current
  question.
- A **module** is an in-process knowledge, state, and interface boundary. A
  **codebase** is a source and build boundary. A **service** is an operated
  runtime boundary with deployment, failure, data-authority, and lifecycle
  obligations. None implies one of the others.
- A **platform** is a shared enabling capability with a usable and supportable
  interface. A **product** is a customer or user value-and-outcome boundary. A
  **capability** is an ability or outcome path that may cross modules, services,
  repositories, teams, and products.
- **Architecture** is the consequential structure, relationships, constraints,
  and tradeoffs of a declared subject. A **surface** is one evidence-bearing
  view of that subject, such as semantics, code, data, runtime, dependencies,
  recovery, or ownership. A **boundary** is where meaning, authority, state,
  change, failure, deployment, or ownership is enforced.
- A **domain** is the problem meaning, behavior, rules, and invariants being
  modeled. A semantic context is not automatically a module or service.
- **Ownership** combines accountable authority with the capability and feedback
  to act. **Lifecycle** is the time span that ownership covers, not another
  boundary type. Team split, staffing, interaction mode, and reporting structure
  remain organizational-design questions.
- An **incident** is a bounded operational episode and response or learning
  frame, not an architecture level. Lifecycle state matters: active response,
  restored learning, and later architecture reconsideration are different
  decisions even when they share evidence.
- A **bounded software change** is one accepted behavior or structure delta
  carried through evidence. A **migration** moves obligations from an
  established technical state through controlled transition states to an
  accepted replacement with the intent to remove old authority and make the
  old state retireable. Retireable means its supported obligations and
  authority have been transferred, drained, or fenced so removal would preserve
  accepted behavior and support commitments; physical retirement may follow
  later. A **workstream** is one coherent contribution with a driver and
  frontier. A **technical program** keeps one outcome coherent across several
  concurrent or interdependent workstreams.
- A **goal** is an intended outcome with observable success and termination
  conditions. It may contain several decisions or work units, but it does not
  replace their specialist, change, migration, workstream, or program owners.
- A **slice** is a bounded increment of learning or delivery, not a scope level.
  A vertical slice crosses enough input, decision, state, effect, and output to
  demonstrate useful behavior. Product, service, architecture, and incident are
  better treated as practice or decision families than as delivery slices.

Route by the missing decision and coordination topology, not apparent size,
repository count, or team count.

## The relationship model

The graph shows common relationships between current owners, not a required
sequence or a complete route inventory. A downstream skill consumes an upstream
result only when its decision needs it. Journey tracing belongs to
`software-system-mapping`; verification strategy and execution belong to
`software-verification`; prospective measurement and operational audit belong to
`observability-design`.

```mermaid
flowchart LR
    RS["Research synthesis"] -.-> PD
    RS -.-> DM
    RS -.-> AR
    RS -.-> TGC["Technical growth coaching"]

    PD["Product opportunity discovery"] <--> PP["Product opportunity prioritization"]
    PD -.-> SM
    PD <--> PTL["Disposable prototyping"]
    PD --> DM["Domain modeling"]
    SM <--> DM
    DM <--> PTL
    PD -.-> OD["Observability design"]
    PD -.-> CR["Controlled release design"]
    PP --> TP["Technical program orchestration"]
    PP --> SPEC["Software change specification"]
    PP --> SCI["Scoped change implementation"]

    SM["Software system mapping"]
    SM --> SB["Service boundary design"]
    SM --> MD["Deep module design"]
    SM --> OD["Observability design"]

    PD -.-> UX["Experience design specification"]
    UX <--> PTL
    UX --> SPEC
    SPEC -.-> SSD["Software system design"]
    SM -.-> SSD
    SSD -.-> DM
    SSD -.-> SB
    SSD -.-> MD
    SSD -.-> SEC["Software security design"]
    SSD -.-> AR
    SSD --> SCI
    SEC --> SPEC

    DM --> SB
    SB --> MD["Deep module design"]
    CA["Architecture improvement assessment"] --> DM
    CA --> SB
    CA --> MD

    PC["Platform capability design"] --> AR["Software risk assessment"]
    SB --> AR
    MD --> AR
    CAP["Service capacity engineering"] --> AR
    OWN["Service ownership design"] --> AR

    AR --> DF["Decision facilitation"]
    DF --> TP["Technical program orchestration"]
    SB --> TP
    DM --> CE["Software contract evolution"]
    DM --> SPEC
    SB --> CE
    SB --> SPEC
    MD --> SPEC
    CE -.-> TP
    CE --> SPEC
    CE --> HR["Migration planning"]
    CE --> OD
    CE --> VER
    CE --> SCI
    DF --> HR["Migration planning"]
    MD --> OD
    SB --> OD
    MD --> CR["Controlled release design"]
    MD --> VER["Software verification"]
    MD --> SCI["Scoped change implementation"]
    MD --> BPR["Behavior-preserving refactoring"]
    MD <--> PTL
    SM -.-> PTL
    PTL -.-> SPEC
    PTL -.-> SCI
    HR -.-> CR
    HR --> OD
    HR --> VER
    CR --> SCI
    OD --> SCI
    HR --> SCI
    TP -.-> HR
    TP -.-> CR
    TP -.-> OD
    TP -.-> VER
    TP -.-> SPEC
    SPEC -.-> SPR["Specification review"]
    SPR -.-> SPEC
    SPEC --> VER
    SPEC --> SCI
    TP --> SCI
    SFD -.-> SPEC
    SFD["Software failure diagnosis"] --> SCI
    SCI --> SCR["Code review"]
    BPR --> SCR
    SCI --> VER
    BPR --> VER
    SCR --> DEC["Accountable promotion or cutover"]
    VER --> DEC
    DEC --> OD

    IRC["Incident response coordination"] -.-> SFD
    IRC --> IL["Incident learning"]
    OD --> IL["Incident learning"]
    IL --> OD
    IL --> VER
    IL --> CAP
    IL --> OWN
    IL --> CR
    IL --> HR
    IL -.-> RAR["Retrospective architecture review"]
    RAR --> DM
    RAR --> SB
    RAR --> MD
    RAR --> BPR
```

Follow only the paths the request needs:

- An uncertain product request may loop between discovery and prioritization
  until evidence supports stopping or investment.
- A local reversible feature may need only `scoped-change-implementation` and
  repository checks. A structure-only cleanup may use
  `behavior-preserving-refactoring` without architecture review.
- A feature with several workstreams may use `technical-program-orchestration`
  to coordinate progress and integration, alongside observability, controlled
  release, change review, and verification, without a full architecture evaluation.
- A multi-region ledger migration may require architecture evaluation, a
  decision record, technical program orchestration, migration planning,
  controlled exposure, layered verification, and an operational feedback audit.
- An active outage may need incident-response coordination and diagnosis before
  recovery and incident learning.

## Design and evaluation are different jobs

A skill that creates an artifact should not silently certify that artifact. For consequential work, use a separate evaluation pass with explicit claims, independent evidence, and permission to reject or revise the design.

| Produced artifact | Appropriate evaluator or challenge |
| --- | --- |
| Product opportunity discovery result | Accountable product owner and cross-functional decision group challenge the evidence, affected population, alternatives, and limits; prioritization may reject investment readiness without rewriting the discovery result |
| Product opportunity priority recommendation | Accountable product owner or declared forum closes the decision after customer, commercial, technical, operational, and mandatory-risk owners challenge the rationale and feasibility |
| Cross-view journey trace | Customer, operational, domain, data, interface, and system owners challenge the steps they own; source evidence is rechecked before consequential use |
| Learning prototype | The user or relevant design owner drives the artifact and challenges whether it preserves the tested mechanism; any maintained implementation requires separate implementation and evidence |
| Research synthesis | Source-owner checks for exact claims and accountable specialist challenge for interpretation and applicability; the synthesis does not certify truth or close the downstream decision |
| Concept teaching session | The learner reconstructs and transfers the concept in a changed case; source or domain owners challenge consequential facts and interpretations |
| Specification, RFC, requirements set, behavioral contract, or decision-bearing proposal | `specification-review` challenges artifact integrity, ambiguity, contradictions, hidden decisions, unsupported claims, missing boundaries, failure behavior, and wording loopholes; specialist owners retain substantive judgment |
| Technical document or blog post | Source and domain owners challenge consequential claims; representative readers test whether the artifact performs its declared learning, action, reference, understanding, or argument job |
| Session handoff | The next agent rechecks freshness and completion against linked canonical state before consequential continuation; the handoff does not certify the artifacts it compresses |
| Architecture surface map | Source-owner review and focused follow-up; orientation does not certify architecture fitness, readiness, or safety |
| Domain, service-boundary, module, or platform design | `software-risk-assessment` for consequential quality and operating scenarios |
| Architecture improvement portfolio or selected candidate | Local evidence review, followed by the relevant focused design skill |
| Architecture option comparison | `decision-facilitation` for accountable weighting and closure |
| Technical program orchestration state | Accountable outcome owner and integrated delivery evidence; activity and coordinator confidence do not certify the outcome |
| Software contract evolution design | Producer, consumer, data, and support-policy owners review the recovered contract and compatibility claims; use `software-verification` and independent architecture challenge as consequence warrants |
| Software change specification | `specification-review` independently challenges the fixed artifact's integrity and readiness limits; accountable change, product, domain, consumer, security, data, and operational owners retain the interpretations they own |
| Software security design | A named reviewer distinct from the producer challenges the fixed snapshot with relevant expertise, evidence access, safe finding handling, and authority to reject or require repair; `specification-review` checks artifact integrity and `software-verification` evaluates fixed claims without accepting risk |
| Observability design | Instrumentation and signal verification, then audit mode against representative runtime use |
| Controlled release design | `software-verification` for claims and phase evidence; accountable owners retain promotion authority |
| Migration plan | `software-verification` for falsifiable phase and invariant evidence |
| Running telemetry and response system | `observability-design` against observed decisions and incidents |
| Scoped implementation | `code-review` for an independent diff challenge and `software-verification` for fixed consequential claims |
| Behavior-preserving refactoring | `code-review`, plus `software-verification` when equivalence crosses consumer, data, concurrency, performance, failure, or operating boundaries |
| Failure diagnosis | Reproducible or durable causal evidence reviewed by the relevant owner; any repair becomes a separately authorized implementation |
| Live incident response and recovery claim | Accountable incident commander, observed customer and system stability, and a deliberate recovery handoff; use `incident-learning` only after restoration |
| Completed implementation | Executed repository evidence, `code-review`, and independent `software-verification` when warranted; `retrospective-architecture-review` only when accumulated learning creates a material reason to reconsider the design |

The evaluator receives the artifact and evidence, can identify missing claims,
and is free to reject the producer's choices. A local change does not always
require different people, but evaluation must have its own criteria. Increase
independence with consequence, irreversibility, and uncertainty.

### Keep cross-skill references readable

When skills work together in one task, keep the decision context in the current
conversation or artifact instead of creating a handoff file. Use a stable
namespaced key with its plain-language label, for example
`OBS-settlement-age — Settlement completion age`. Repeat both whenever the
contract is cited. The prefix identifies the contract family; the label tells
the reader what it means.

## Important distinctions

### Concept teaching, writing, research, and growth coaching

- `technical-growth-coaching` owns the engineering learning loop: diagnose the gap, adapt explanation, inquiry, practice, or support, and test transfer. Mental-model correction can happen within work practice; no mode transition or full growth program is required for a direct explanation.
- `technical-writing` owns a durable technical tutorial, explanation, reference, or other reader artifact. A static explanation does not become concept teaching merely because readers may learn from it.
- `research-synthesis` owns what cross-source evidence supports. `technical-growth-coaching` consumes supplied or verified subject evidence and does not make a disputed claim true by explaining it clearly.
- Repeated work may need practice design, feedback, and calibrated delegation from `technical-growth-coaching`. Those details load conditionally; source, learner-agency, execution, and evidence boundaries remain in its entry point. One successful concept check does not certify professional capability.

### Specification production, review, and specialist judgment

- The producing skill owns the specification's substantive content and accepted
  revisions. `specification-review` owns a read-only judgment of one fixed
  candidate's integrity, ambiguity, contradictions, hidden decisions,
  unsupported claims, missing boundaries or failure behavior, loopholes, and
  readiness limits.
- Artifact integrity does not establish subject-matter correctness. Keep
  customer opportunity and product evidence with `product-opportunity-discovery`,
  domain meaning with `domain-modeling`, architecture fitness with
  `software-risk-assessment`, contract compatibility with
  `software-contract-evolution`, and accountable closure with
  `decision-facilitation`.
- A fresh agent supports independence only when it directly inspects the fixed
  artifact, applies distinct criteria or evidence, and may reject it. Replaying
  the producer workflow or changing the role label does not certify the result.
- Let a small clear reversible action proceed without a separate specification
  review. Increase review depth with ambiguity, propagation, consequence,
  irreversibility, feedback delay, and coordination boundaries.

### Technical writing, source ownership, and session continuity

- `technical-writing` owns transfer to a declared reader through a tutorial, how-to guide, explanation, reference, procedure, runbook, or technical article. It consumes accepted decisions and inspected evidence; it does not decide product value, domain meaning, architecture, support policy, operational risk, or factual truth merely because those claims appear in prose.
- The active owner updates the existing canonical surface when accepted meaning,
  evidence, or a real pause or handoff needs durable state. Session transport
  does not replace canonical decisions, transfer authority, or justify routine paperwork.
- `skill-creator` and the repository authoring contract own new or materially revised skills. `technical-writing` may improve reader transfer in supporting documentation, but it must not become a second skill-authoring authority.

Technical writing can follow research, design, implementation, or operations
when someone needs a document. The source owner retains interpretation and
decision authority. The writing skill chooses the document's function and
structure, preserves source attribution and voice, and checks that readers can
use it. Update canonical state only when work needs to pause or continue
elsewhere; writing a document does not itself require a continuation record.

### End-to-end journey tracing, customer journeys, and scenario planning

- `software-system-mapping` owns broad evidence-ranked orientation to
  current software and one bounded evidence-labeled journey spine aligned
  across experience touchpoints, operational work, domain transitions,
  systems, data authority, interfaces, and owners. It may explain a supplied
  picture, recover a current path, propose an expected path, or compare
  expected and observed behavior without taking product or architecture
  judgment.
- Customer journey mapping stays with `product-opportunity-discovery` when the missing artifact concerns only customer context, touchpoints, needs, pains, emotions, adoption, or value. A customer journey can become the experience lane of a cross-view trace.
- Alternative-futures scenario planning varies external worlds, driving uncertainties, and strategic responses. Rejection, cancellation, timeout, and recovery are branches within one journey, not scenario planning.
- `disposable-prototyping` owns runnable software for hands-on learning. A story, matrix, flowchart, sequence diagram, or state trace is not a prototype merely because it is interactive to discuss.

### Product discovery, prioritization, and delivery

- `experience-design-specification` owns the proposed user experience: concepts,
  task flows, information hierarchy, interaction states, feedback, and recovery.
  It preserves shared task semantics while specifying consequential platform,
  input, navigation, window, and continuity differences; it does not select
  implementation architecture or invent persistence and conflict policy.
  Discovery retains opportunity, value, adoption, and usability hypotheses and
  their research evidence. `domain-modeling` retains disputed business meaning.
  `software-change-specification` checks accepted experience coverage when UX is
  affected and reads and applies this owner for consequential gaps or contradictions.
  It consumes sufficient accepted decisions directly in its broader behavior delta
  without duplicating the design record. It reuses applicable accepted designs
  and keeps unresolved UX dependencies conditional. A fixed design
  may receive integrity review from `specification-review`; that review does not
  certify usability or accessibility. Design is not implementation authority.

Experience specification is an implicit front door because requests to design
a user flow or interaction have a distinct common artifact that neither
opportunity discovery nor a general change contract owns. Small clear edits
still bypass a full design workflow.

- `product-opportunity-discovery` reduces uncertainty about a desired outcome, customer opportunity, assumptions, and alternative solution directions. It may recommend learning, narrowing, pivoting, stopping, prioritization, or investment readiness; it does not allocate the roadmap or promise delivery.
- `disposable-prototyping` constructs a local disposable software artifact for one named behavior, state, UI, or interaction design question. It consumes a discovery or design question when supplied and returns an observation surface and captured learning; it does not decide customer value, architecture acceptance, or production readiness.
- `domain-modeling` retains disputed business meaning, rules, and invariant
  authority. `disposable-prototyping` may exercise supplied candidate models, but
  internally coherent prototype behavior does not settle a semantic dispute.
- `product-opportunity-prioritization` allocates bounded product attention and capacity among sufficiently framed opportunities and bets. It keeps mandatory and enabling work visible, preserves different learning horizons, and makes selection, deferral, and review rationale inspectable; it does not discover every opportunity or sequence execution.
- `technical-program-orchestration` coordinates several concurrent or interdependent workstream loops, dependencies, integration, and evidence after an outcome and investment direction have been accepted. Team count alone does not define a program. `scoped-change-implementation` owns a bounded authorized implementation.

Discovery, prototyping, and prioritization can form a feedback loop. Prioritization may fund another discovery slice rather than a full solution; discovery evidence may split, merge, weaken, strengthen, or remove an opportunity and reopen priority. Discovery owns the hypothesis and evidence contract while `disposable-prototyping` owns authorized local software construction. `domain-modeling` owns complex software meaning, behavior, and invariants once those become the problem, while `controlled-release-design` and `observability-design` own governed production exposure and deployed measurement contracts.

### Bounded changes, specification, and program orchestration

- The active agent preserves the accepted outcome and selects the next useful
  action. A host goal runtime owns continuation, pause, resume, and status.
- `software-change-specification` owns the behavior contract for an accepted
  but ambiguous change. It updates the existing canonical surface when authorized
  and may return a conditional or not-ready result.
- `behavior-preserving-refactoring` is the primary executor for pure structure;
  `scoped-change-implementation` owns intended behavior changes. Split mixed work
  or nominate one executor and borrow only necessary checks. Review, verification,
  promotion, and residual-risk acceptance remain separate judgments.
- `technical-program-orchestration` owns shared delivery topology, dependencies,
  integration, evidence, and replanning across concurrent or interdependent
  workstreams. Local drivers retain their decisions, execution, and artifacts.

A bounded change may cross repositories without needing a program. Keep clear
work inline and reuse existing issues, specifications, or designs when durable
state is needed. Preserve accepted scope, authority, decisions, current state,
evidence limits, and the next action at a real continuation boundary.

Use program orchestration for interdependent workstreams requiring shared
integration or constraint steering. Repository and team counts alone do not
establish that need. Neither completed child tasks nor green local checks prove
the requested end-to-end outcome.

### Research synthesis versus surface mapping and specialist inquiry

Use `research-synthesis` when the missing artifact is a bounded answer assembled across papers, standards, official guidance, reports, datasets, or other high-trust sources. It owns source strategy, exact claim provenance, comparison, contradiction, applicability, confidence, and the decision to stop or return an inconclusive result. It does not own the customer, architecture, domain, causal, verification, or accountable decision judgment that may consume the brief.

Use `software-system-mapping` when the question is how a declared current software subject actually works. Its primary evidence is the subject's semantics, code, configuration, interfaces, data, runtime, dependencies, change paths, controls, recovery, and ownership. When external evidence and current-system facts both matter, the research synthesis and surface map remain separate inputs to the relevant specialist; neither substitutes for the other.

Route direct customer learning to `product-opportunity-discovery`, a concrete unexplained software failure to `software-failure-diagnosis`, local meaning and rules to `domain-modeling`, engineering claim design or execution to `software-verification`, regulated applicability to the accountable domain owner, and accountable weighting or closure to `decision-facilitation`. Capturing or summarizing one source is not cross-source research synthesis unless the user also asks what broader evidence supports; when no repository-native workflow exists, summarize or extract that source directly without research-record machinery.

### Orientation versus assessment

Use `software-system-mapping` to understand unfamiliar software within a
declared module, service, subsystem, platform, codebase, or capability. It traces
critical workflows, reconciles declared, executable, and observed structure,
locates controls and owners, and ranks the next probes. It does not evaluate
architecture fitness, score readiness, prescribe a portfolio, or design the
target architecture.

Use `architecture-improvement-assessment` to diagnose and rank structural improvement opportunities across a declared module, service, subsystem, platform, codebase, capability, or estate scope. Use `software-risk-assessment` to challenge architecture against stakeholder scenarios or discover latent risks in existing software. Mapping owns feature coverage and journey evidence. Service ownership owns transfer conditions. Verification owns methods and results for fixed claims.

### System synthesis and focused boundaries

`software-system-design` owns how a bounded capability's parts work together to
deliver the complete application outcome. It proposes a coherent arrangement,
checks cross-component assumptions, and compares alternatives under local constraints.
It applies within one application as well as across services. It is an implicit
entry point for unsettled end-to-end technical design, not a mandatory stage for
every feature or a replacement for the specialist judgments below.

`software-change-specification` owns the behavioral contract; system design consumes
it without redefining accepted behavior. `software-system-mapping` recovers the
observed path; system design proposes a path. `software-risk-assessment` independently
challenges consequential quality claims; a producer's self-check does not replace it.

- `domain-modeling` owns disputed or materially complex meaning, behavior, invariants, vocabulary, consequential classifications, and bounded contexts. It exposes category exclusions, affected perspectives, and contest or revision authority while leaving legal, privacy, fairness, and safety judgments with accountable owners. It first locates both the requested-surface owner and the preserved semantic or state owner; settled local presentation or technical policy stays with those owners or a compact implementation rather than creating another model.
- `service-boundary-design` owns deployment, data authority, failure, change cadence, and operating ownership. A bounded context is not automatically a service.
- `deep-module-design` owns the read-only decision to retain or redesign interfaces, seams, state, resources, hidden complexity, and request, stream, or process lifecycle semantics inside a codebase or service. A module is not automatically a deployable unit.

For a new capability with interacting structural decisions, compose only the
missing judgments:

```text
software-system-design
  -> domain-modeling for unresolved meaning
  -> service-boundary-design for a separate enforcement-boundary decision
  -> deep-module-design for a separate module/interface decision
  -> integrate owned results into the complete operation
```

For existing service sprawl, boundary evidence may expose semantic confusion and route back through domain modeling before the boundary is reconsidered.

### Architecture improvement assessment versus focused design

Use `architecture-improvement-assessment` to discover and rank structural problems across a declared existing architecture scope. Use `deep-module-design` for one selected module or interface, and `software-system-design` when the selected capability needs interacting responsibilities, state, and execution designed together. A ready implementation bypasses both.

### Portfolio assessment versus retrospective review

- `architecture-improvement-assessment` starts before a redesign target is selected. It compares structural pressures across a declared module, service, subsystem, platform, codebase, capability, or estate scope and ranks which opportunities deserve focused investigation or investment.
- `retrospective-architecture-review` starts with one selected completed design and a material knowledge delta from implementation, repeated change, operation, support, or ownership. It recovers durable commitments, compares the current design with materially different alternatives—including a credible lower-complexity option when optional machinery has cost but no demonstrated benefit—and recommends retain, quarantine, prune, reshape, or rebuild without presuming removal.

Route by the decision, not by shared evidence. “Where should we invest in architecture?” belongs to portfolio assessment. “Has what we learned changed the right design for this capability?” belongs to retrospective review. Do not run both as serial general assessments; route a selected portfolio candidate to the focused design skill it needs, and use retrospective review only when accumulated learning creates its distinct decision.

### Design, prototyping, specification, implementation, and refactoring

- `deep-module-design` explains a sufficient current boundary or decides where knowledge, state, resources, and interface semantics should live. It does not modify the target. Accepted structure-only execution routes to `behavior-preserving-refactoring`; intentional behavior change routes through `software-change-specification` or `scoped-change-implementation`.
- `disposable-prototyping` modifies local files only to create a disposable observation surface for one design question. Its code creates no supported behavior or production-readiness claim; preserve the learning and route any maintained implementation separately.
- `software-change-specification` turns one accepted but ambiguous change into a reviewable behavioral contract: current and desired behavior, invariants, scope, affected surfaces, representative examples, acceptance claims, unknowns, and readiness. It specifies the change rather than the patch and does not authorize implementation.
- `software-security-design` owns change-level threat paths and explicit
  exclusions, relative risk priority, security requirements, secure defaults,
  control and exception ownership, safe finding handling, verification and
  independent-challenge obligations, defined readiness, and residual-risk
  framing before or during delivery. It conditionally covers AI and agent trust
  boundaries, consumes accepted behavior without rewriting product intent, and
  does not implement controls, certify its own design, accept risk, or assess an
  organization-wide security or compliance program.
- `specification-review` independently challenges one fixed specification for
  artifact-integrity failures and readiness limits. It does not rewrite the
  contract or decide unresolved product, domain, architecture, compatibility,
  security, data, or operational meaning. It routes substantive threat,
  security requirement, secure-default, and control-ownership decisions to
  `software-security-design`.
- `scoped-change-implementation` consumes that contract when one exists, or resolves a compact inline contract for a local reversible change, then changes supported behavior through coherent vertical slices. It proceeds independently on routine code choices, but stops when required behavioral outcomes cannot be distinguished from the inputs or state available at the decision seam. TDD is one optional inner feedback loop, not the skill's whole contract.
- `behavior-preserving-refactoring` changes structure while keeping supported behavior stable. Classify by semantic effect rather than request wording: changed accepted inputs, results, errors, precedence, state, data meaning, support, or operational semantics become a separate scoped implementation decision, or specification when unresolved.

A cheap reversible change can proceed without a separate specification when
its intent and contract are clear. Keep implementation focused by avoiding
unnecessary coupling, competing owners, and unrelated changes, while completing
the ownership and cleanup the behavior requires. Diff size alone does not
measure that focus.

Implementation also checks whether the approach fits the intended outcome and
the affected path's workload. A newly discovered workaround, limitation, or
resource cost can reopen the smallest affected decision even when the literal
ticket is executable. Specification preserves the outcome, the mechanism's
rationale, relevant operating constraints, and any proposed contract revision.
Implementation can choose suitable alternatives within accepted authority;
changing accepted behavior or a mandated design remains an owner decision.
Use `decision-facilitation` only for consequential or contested tradeoffs.
Routine sizing stays with implementation; consequential capacity decisions
belong to `service-capacity-engineering`, and verification methods to
`software-verification`. A small bounded operation needs no mandatory capacity
plan, and repository size does not establish runtime demand.

### Failure diagnosis versus repair

Use `software-failure-diagnosis` while the cause of a bug, regression, intermittent failure, or performance degradation remains uncertain. It owns symptom preservation, evidence loops, competing hypotheses, causal explanation, and the smallest faithful reproduction or observation recipe. It defaults to read-only diagnosis.

After the cause is supported, use `scoped-change-implementation` only when repair is authorized. Preserve the diagnosis as the reason and regression signal; do not let a plausible patch retroactively become proof of cause.

### Incident response coordination versus diagnosis and learning

Use `incident-response-coordination` during an active outage or severe degradation to establish accountable command, reduce customer harm, organize delegated workstreams, protect communication bandwidth, and reach a deliberate recovery handoff. It owns response coherence, not the technical cause.

Use `software-failure-diagnosis` for the causal technical investigation, whether or not an incident is active. Use `incident-learning` only after restoration to reconstruct local perspectives, system conditions, protective capacity, and durable follow-through. The response coordinator preserves evidence for that later review but does not conduct the postmortem while responders are still stabilizing the system.

Use `observability-design` outside the urgent command loop to evaluate whether telemetry, routing, diagnosis, and control paths produced effective operational action. The live coordinator consumes those mechanisms under pressure; it does not independently audit and certify them during the response.

The agent supports a human incident commander by default. It may maintain the operational picture, draft updates, detect conflicts, and coordinate within explicit delegation; consequential production actions, customer commitments, risk acceptance, and incident closure require accountable authorization or a pre-approved bounded runbook.

### Specification review, change review, and software verification

Use `specification-review` before downstream use to challenge a fixed
specification, RFC, requirements set, behavioral contract, or decision-bearing
proposal for contradictions, ambiguity, hidden decisions, unsupported claims,
missing boundaries or failure behavior, and wording loopholes. It evaluates
the artifact's integrity and readiness limits, not the correctness of every
specialist decision inside it.

Use `code-review` to inspect a bounded diff against intent, repository constraints, behavior, contracts, maintainability, and claimed evidence. It produces prioritized findings and does not change the target.

Use `software-verification` in strategy mode to preserve upstream behavior and
invariant claims while defining missing `VER-*` methods, fixed oracles, limits,
and renewal obligations. Use execution mode to validate snapshot-bound
evidence and run claims that are missing, stale, invalidated, suspicious,
explicitly independent, or required as a fresh set. Freeze criteria before
observation. Preserve raw evidence, environment context, counterexamples,
inconclusive results, and cleanup; neither mode silently approves release.

For architecture testing, design owners supply accepted boundaries and quality
commitments; `software-verification` owns methods, check-effectiveness controls,
coverage limits, and evidence verdicts. `agentic-environment-engineering` can implement
fixed repository checks and their local/CI wiring within authorized scope.
`architecture-improvement-assessment` uses those results alongside history and real change
cost to distinguish harmful drift, justified evolution, and unknowns when
ranking investment. Passing architecture tests do not replace that judgment;
an assessment is not a prerequisite for implementing already-accepted checks.

### Contract evolution versus transition and program orchestration

Use `software-contract-evolution` to recover what producers and consumers rely
on and decide how shared semantics, compatibility, translation, deprecation,
adoption, and retirement should work. Its scope includes the
producer-consumer-state-executor compatibility matrix and support-policy
obligations as well as API versioning.

Use `migration-planning` after those contract decisions are accepted when consumers, state, an authoritative traffic path, execution, infrastructure, or authority must move to a target and the old state becomes retireable. Cohort assignment or version exposure alone is controlled release, not traffic migration. Migration planning owns permitted online or offline transition states, authority transfer, cutover, retreat or compensation, and retirement order. Use `technical-program-orchestration` when adoption forms several concurrent or interdependent workstreams and needs owned frontiers, dependency-aware slices, integration, decision flow, and replanning. Contract evolution defines what must remain true; the migration plan defines how technical state and authority move; program orchestration keeps the participating workstreams delivering the end-to-end outcome.

`service-boundary-design` consumes semantic boundaries from `domain-modeling` and decides whether data, deployment, failure, and operating enforcement should move. When in-process modularity is selected, `deep-module-design` owns the hidden knowledge, interface, lifecycle semantics, and adoption details. A contract may evolve at a stable boundary, or a boundary decision may create contracts that then need an evolution policy.

### Architecture risk versus migration planning

Use `software-risk-assessment` to ask whether the proposed target architecture can satisfy important scenarios and quality drivers. Use `migration-planning` only after a target direction exists and its adoption requires material movement of consumers, state, an authoritative traffic path, execution, infrastructure, or authority through controlled transition states, cutover, retireability, and retirement.

```text
software-risk-assessment
  -> decision-facilitation
  -> migration-planning
  -> co-design verification, observability, and optional controlled release
  -> scoped-change-implementation
  -> code-review and software-verification
  -> accountable cutover
```

### Decision facilitation, technical program orchestration, and migration planning

Use `decision-facilitation` to clarify, challenge, and close a consequential or contested choice with explicit authority and accepted tradeoffs; route subject-matter analysis to its specialist. Use `technical-program-orchestration` when an outcome has several concurrent or interdependent workstreams whose dependencies, integration points, shared decisions, or constraints need active steering through local and program frontiers. Preserve coupled constraints when evidence does not support one dominant limiter. Use `migration-planning` to design one accepted target's current-to-transition-to-target movement and authority transfer. Risk or production impact alone does not create a migration.

A technical program may contain several ordinary delivery slices and several specialized change plans. It references those plans and exposes their dependencies without taking over their invariants, release controls, measurement contracts, or verification oracles. A single-team feature or one local reversible change does not need program machinery merely because it has several tasks.

```text
decision-facilitation, when clarification, challenge, or closure is needed
  -> technical-program-orchestration, when delivery has several concurrent or interdependent workstreams
       -> migration-planning for each workstream that owns genuine technical movement, transition states, authority transfer, retireability, and retirement
       -> coordinated observability, release, verification, implementation, and integration
  -> accountable outcome and residual-risk decision
```

### Controlled release versus migration planning

Use `controlled-release-design` to define exposure assignment, feature-flag semantics, cohorts, promotion, hold, abort, kill controls, and flag cleanup. Use it alone when one compatible behavior is merely being exposed gradually. Use `migration-planning` when an accepted replacement must take over obligations from an established technical state through material consumer, state, execution, infrastructure, or authoritative-path movement and the old state is intended to lose authority and become retireable. When both apply, controlled release is an optional nested subplan of the authoritative migration plan; many ordinary feature releases need controlled exposure without a migration, and some migrations need no exposure subplan.

### Prospective observability versus operational feedback audit

Use `observability-design` before implementation or release to define normative measurement contracts, correlation, health entry points, diagnostic navigation, alerts, and control evidence. Use `observability-design` after representative operation to recover those contracts, compare intended and deployed semantics, and report runtime counterexamples and required design deltas. A missing contract is an audit finding, not permission for the auditor to create and certify its own replacement.

```text
observability-design
  -> scoped-change-implementation, with controlled release when applicable
  -> software-verification for claims that consume runtime evidence
  -> audit mode after representative operation
  -> revise observability design
```

The designer and auditor may be the same person for low-risk work, but the audit must use distinct runtime evidence and retain permission to reject the original assumptions.

### Observability, verification, and operational feedback

- `observability-design` owns the runtime evidence substrate: signal semantics, correlation, navigation, alerts, and control visibility.
- `software-verification` owns the broader claim-to-evidence lifecycle. Strategy
  mode selects tests, static checks, formal methods, simulation, load tests,
  failure injection, rollout evidence, and production telemetry according to
  risk; execution mode runs fixed claims and preserves results,
  counterexamples, environment context, safety stops, and inconclusive evidence.
- Audit mode of `observability-design` evaluates whether running telemetry,
  ownership routing, diagnosis, and control paths actually produced useful
  operational action.

Observability can supply evidence to verification, but telemetry is not a substitute for earlier checks. An operational audit can reject both a weak observability design and the assumption that a green signal proved the system healthy.

### Repository environment, program coordination, and platform capability

`agentic-environment-engineering` assesses readiness read-only through representative
task paths. Its findings identify evidence, gaps, repair owners, next actions,
and verification criteria; no change or unresolved evidence can be a valid result.
Authorized lifecycle work reuses sufficient diagnosis without a separate assessment.

- `agentic-environment-engineering` directly bootstraps, retrofits, or renews the reusable
  repository foundation when repo writes are authorized and the product,
  delivery, runtime, and foundational architecture constraints needed by
  scaffolding are accepted; observed files do not establish bootstrap acceptance.
  It owns effective repo `AGENTS.md` routing, task-to-authority repository
  knowledge architecture, agent-facing commands, runtime setup within accepted
  constraints, implementation and wiring of fixed verification contracts,
  hooks, setup and verification CI, and repo-specific skill placement and routing.
  It tests representative work paths from intake or operational signal through
  context, execution or diagnosis, evidence, and reviewable handoff. Readiness
  is bounded by the tested work class and partition. It does not decide product
  behavior, application architecture, or specialist design and review verdicts
  from that rehearsal.
  Bootstrap recommends local reversible defaults and defers unneeded choices;
  it enables renewal intake only for demonstrated repetition, recurring
  intervention, or an accepted automation goal. Completion requires a usable
  Bootstrap; a demonstrated improvement or evidence-backed no-op for Retrofit;
  or an evidence-backed candidate disposition for Renew, including no change.
  Renew promotion requires accepted correction and passing replay, contrast,
  and guardrail evidence; evaluation can end in rejection or insufficient
  evidence without a promotion pass. An entrypoint edit alone is insufficient.
  A bootstrap remains incomplete when
  the accepted runtime or a required official command path is unavailable or
  failing; evidence obtained by bypassing that path is supplemental only.
- `technical-program-orchestration` owns coherence among several concurrent or
  interdependent workstreams. It does not become the runtime or source of truth
  for their local work.
- `platform-capability-design` owns a shared self-service product and operating
  contract for internal users. A repository-local harness becomes a platform
  question only after repeated cross-context demand and support obligations
  justify that product boundary.

Keep local placement explicit: the effective instruction chain routes discovery
and execution; accountable decisions and documents preserve accepted intent and
rationale; tests and controls encode only their named executable claims; code
and runtime evidence show observed state without establishing acceptance; skills
expose reusable judgment; commands execute operations; and the established issue
or change surface owns durable pause and re-entry state.
Keep domain vocabulary, concepts, invariants, and semantic contexts
distinguishable from architecture responsibilities, interfaces, dependencies,
and deployment or data boundaries. Keep both distinguishable from behavior
specifications, execution guidance, and history without imposing one file tree.
Judge context by minimum sufficiency and task success; lower file, token, or step
counts do not independently prove improvement. Plausible competing authorities
remain retrievable and visible until their conflict is resolved; setup does not
optimize one away merely to reduce context.

`software-verification` owns fixed claim-to-evidence contracts;
`software-contract-evolution` owns compatibility design, versioning,
deprecation, and retirement for semantic changes to supported or independently
consumed commands;
`skill-creator` owns new or materially revised repo skills; and
`observability-design` owns the runtime signal substrate. Setup may add a new
local command or behavior-preserving wrapper, but verification wiring does not
authorize it to change an existing supported command's semantics. Cross-repository
skills remain installed or plugin-provided.
When authorized setup needs an available specialist workflow, it obtains that
owned result and resumes integration; it does not treat a named route as completed
work. If the skill, evidence, authority, or decision is unavailable, setup routes
only the blocked slice.

Setup may implement or wire a verification artifact only after the claim,
method, oracle, environment, scope, and validity limit are fixed. Production-code
seams route to their implementation or refactoring owner. Missing or disputed
claims and oracles, consequential method choices, broader-gate scope, and
independent verdicts remain with `software-verification`. When setup changes a
gate or protected control, it preserves pre/post scope and does not use the
changed gate as the sole proof that scope was preserved. Product behavior,
domain meaning, architecture decisions, production-code redesign, release or
deployment design, supported command evolution, skill authoring, and external
actions remain with their canonical owners.

An agent-ready or setup request does not authorize deletion of any pre-existing
path. Each deletion needs explicit exact-target authority; tracked or supported
paths being replaced additionally require proven replacement use and satisfied
consumer and compatibility obligations. Unattended automation starts only after
its artifact, command, and evidence loop are stable. It exposes a pause or
operator-control path and remains bounded by accountable review capacity,
permissions, resource budgets, retries, cleanup, and stop conditions. Enforce
hard rules or label them advisory. Promotion levels select evidence and review,
not action permissions; existing explicit task or adopted policy authorization
is reusable, while uncovered commits, pushes, or publication remain blocked.

### Capacity, ownership, and platform capability

- `platform-capability-design` creates a self-service capability and its operating contract.
- `service-capacity-engineering` tests whether useful work completes within an explicit demand and overload envelope.
- `service-ownership-design` tests whether responsibility moves with authority, capability, feedback, staffing, and specialist support.

Choose among these skills according to the capability, capacity, or ownership
question you need to answer.
