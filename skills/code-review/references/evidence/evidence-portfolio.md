# Software Verification Evidence Portfolio

## Testing levels, concerns, and suites

Classify tests by the boundary they exercise, not their runner, language,
duration, or number of assertions. Preserve local terminology when its meaning
is explicit; do not impose a new taxonomy on a sufficient existing contract.

| Dimension | Meaning | Typical distinctions |
| --- | --- | --- |
| Level | Scope of the exercised software | Unit: one cohesive behavior or module; component: one bounded part with controlled collaborators; integration: communication between parts; system: the declared complete system through supported interfaces |
| Concern | Property being checked | Functional behavior, interface contracts, UI interaction, visual output, accessibility, security, performance, persistence, recovery |
| Execution suite | Selection for a purpose or run point | Targeted iteration, coherent change, integration gate, release |

A unit need not be one class. Component and integration checks may share a
local selection, but record their actual dependencies and boundaries. A short
browser test against the complete system remains a system test. An E2E test
exercises a complete journey across declared ends; state excluded systems and
controlled substitutes rather than implying an unlimited production chain.
Contract testing checks interface semantics and compatibility; its exercised
level depends on the selected boundary. UI and UX are not testing levels.

Acceptance testing evaluates agreed user needs and acceptance criteria; it may
reuse evidence from several levels. Automated acceptance checks, owner acceptance
of disputed expectations, and release authority remain distinct.

Use complementary boundaries rather than a mandatory ladder. Focused checks
protect rules and localize failures; broader checks expose composition and
deployment assumptions. A system pass does not replace a failed unit invariant.
Select broad journeys for risks narrower checks cannot credibly exercise.

## Feedback selection and coverage maintenance

- Choose the smallest credible set for the changed claim during iteration.
  Expand for affected shared behavior, dependencies, and required gates. If
  impact is uncertain, broaden selection or report an unresolved gap; a targeted
  pass establishes only the selected scope.
- Reuse existing test names, tags, commands, and CI records. Add selection
  machinery only when repeated work justifies it. Preserve complete required
  inventories and failure propagation when adding faster entry points.
- Set feedback budgets for the work context. Measure setup/build cost separately
  from execution when it changes the decision. Improve isolation, fixtures,
  synchronization, or valid reuse instead of removing consequential assertions
  to meet a budget. Speed and meaningful failure detection are separate claims.
- Keep durable checks on stable behavior and supported contracts. Name cases
  and representative inputs so a failure identifies the contradicted claim.
  Hide incidental driver mechanics only where doing so improves readability;
  keep critical transitions and assertions inspectable.
- When coverage moves to a smaller seam, trace each retained obligation to
  matching executed evidence before retiring its former check. Retain broader
  cases for distinct integration or journey risks. Route production-code seam
  changes and structural implementation to their existing owners.

## Method selection

| Evidence method | Strongest use | Common boundary |
| --- | --- | --- |
| Static analysis and types | Structural and interface properties, including resolved dependency direction, cycles, and access boundaries | Resolution and discovery scope; runtime behavior and semantic intent |
| Unit tests | Fast deterministic behavior of one module | Real integration, deployment, and partial failure |
| Integration/component tests | Adapter and dependency behavior | Full consumer estate and production topology |
| System tests and E2E journeys | Complete-system behavior and representative cross-boundary composition | Excluded dependencies, rare paths, and unexercised environments or failures |
| Contract/compatibility tests | Producer-consumer semantics and version combinations | Emergent multi-service behavior |
| Characterization tests | Preserve observed legacy behavior while opening a seam | Whether old behavior is desirable or complete |
| Property-based tests | Generated input spaces with explicit invariants | Properties not encoded in the oracle |
| Stateful/model-based tests | Interaction sequences and state-machine behavior | Environment contracts outside the model |
| Formal specification/model checking | Design-state counterexamples and protocol logic | Implementation, hardware, operations, and omitted assumptions |
| Bidirectional model-code conformance | Repair a formal model without making it too restrictive or too permissive | Traces and invariants can both omit behavior; disagreement still needs diagnosis |
| Deterministic simulation | Replayable concurrency, timing, and failure histories | Simulator fidelity and third-party behavior |
| Load/performance tests | Capacity, latency, queueing, and resource assumptions | Production demand feedback and unmodeled workloads |
| Failure injection/game day | Runtime containment, recovery, and operator behavior | Faults and conditions not injected |
| Shadow/replay/differential checks | Old/new comparison under realistic inputs | Side effects, sampling bias, and hidden state |
| Canary/staged rollout | Current rollout behavior with bounded exposure | Rare paths and future conditions |
| Telemetry and incident evidence | Actual production behavior and unknown interactions | Reactive evidence after exposure |

For model repair, require representative implementation traces to remain possible and explicit safety invariants to exclude prohibited traces. Treat disagreement as evidence about the model, implementation, invariant, instrumentation, or harness; do not automatically weaken either check.

## History-dependent behavior

When operations pass alone but their order matters, start with a property
that a plausible defect would violate. For example, after deletion a delayed
update must not revive a record unless the contract permits restoration.

Model only the state needed to predict legal commands, observable outcomes
and effects independently of the implementation. Exercise short histories
through the supported interface. Compare after each step, including rejected
actions and the next usable state. For wider search generate valid sequences,
record seed and schedule, then shrink while preserving preconditions and the
same failure. Keep the smallest replay. Separate model errors from product
failures. A sequential model alone cannot establish concurrent correctness.

## Agent and tool-using systems

- Define business-grounded cases and separate control activation, execution trajectory, artifact or output result, and customer or business outcome claims.
- Match deterministic, semantic, behavioral, and production-derived evidence to distinct uncertainty instead of relying on one evaluator.
- For a consequential semantic judge, retain blind reviewer labels, inter-rater disagreement and resolution, per-class held-out errors, and rubric-reopen triggers; do not coerce genuine unknowns into pass or fail.
- Bind results to relevant model, prompt, policy, context, tool, harness, environment, and task-set versions. Feed reviewed production failures and corrections back into named regression cases.
- When deciding whether to retain a model-invoked component, include trigger negatives and a with-or-without ablation; a plausible component is not yet an earned one.

For repeated attempts choose the claim before running. Use `pass@k` for at
least one success within k tries when a reliable selector can find it.
Use `pass^k` for all k succeeding when each attempt matters. With three passes
in four comparable attempts, six of six unordered pairs include a pass and
three of six pass twice. Report attempts and failures per task. Do not pool
unlike tasks, count correlated retries as independent or infer reliability from
a selected winner.

For consequential pairwise model judgments, repeat representative pairs in
both orders with fresh calls and fixed rubric. Map verdicts to answer identity.
Compare switches toward each slot against repeated fixed-order variability.
Retain ties and abstentions. A single flip cannot isolate position bias.
Escalate unstable decisions to independent adjudication or limit the claim.

## Strategy matrix

| Claim key and plain-language label | Consequence/reversibility | Assumptions | Evidence and oracle | What it cannot prove | Owner/run point | Renewal trigger |
| --- | --- | --- | --- | --- | --- | --- |

Use keys such as `VER-ledger-conservation — Ledger value is conserved`. Every external reference must repeat the label and point back to this entry. A key makes composition traceable; it must not force a human to reconstruct meaning from an ID alone.

## Cross-boundary contract prompts

Check payload meaning, identifiers, optional or missing fields, ordering, duplication, headers, content types, authorization, timeouts, retry safety, deletion, side effects, and old/new version combinations.

## Architecture claim prompts

- Recover accepted boundaries, quality commitments, rationale, and exceptions;
  current topology alone does not justify freezing implementation structure.
  Route unresolved architecture choices to their design owner while continuing
  verification of independently settled claims.
- Select static checks for dependency or access rules, behavioral methods for
  effects and runtime qualities, and representative scenarios for semantic
  boundaries or change locality. An architecture fitness function checks a named
  property; it is not a separate method or an overall architecture verdict.
- For dependency claims, examine the relevant resolution paths, such as aliases,
  re-exports, generated code, and dynamic loading. Import conformance alone does
  not prove state ownership, recovery, or other runtime properties.
- Show only relationships needed to interpret the claim, reusing existing views.
  Keep untested qualities explicit; broader judgments about structural change
  and investment remain with architecture prioritization in `decision-facilitation`.

## Security claim prompts

- Preserve accepted `SEC-*` requirements and threat boundaries. For each
  material claim, state the attacker capability, entry or trust crossing,
  protected outcome, control, candidate snapshot, environment, and falsifying
  oracle.
- Select security methods for distinct uncertainty: threat-model or architecture
  challenge for missing paths and control ownership; manual review or SAST for
  source and data flow; component and provenance analysis for dependencies;
  secret and configuration analysis for exposed authority; negative contract
  tests for fixed control behavior; property or fuzz testing for generated
  input and state spaces; DAST or penetration testing for deployed paths; and
  runtime evidence for actual control activation or escaped abuse.
- State each method's reach and omissions. A clean scanner, dependency report,
  penetration sample, or exercised happy path does not establish absence of
  vulnerabilities or untested attack paths.
- Require explicit authorization, isolation, test identity, rate and blast
  limits, stop conditions, sensitive-evidence handling, and cleanup before
  active testing against external, shared, or production-like systems.
- Route missing threat, security requirement, secure-default, or control
  decisions to security design in `software-system-design`; verification fixes methods and
  oracles but does not invent the security contract.

## Failure and recovery prompts

- Which failure classes are expected, hazardous but known, or interaction-driven unknowns?
- Does the evidence exercise degraded dependencies, overload, stale authority, partial completion, restart, replay, and restoration?
- Can observers, credentials, abort controls, cleanup, and operators function during the experiment?
- What artifact makes a failure replayable and actionable?

## Portfolio summary

Record:

1. Decision and release scope
2. Highest-consequence claims
3. Minimum required evidence before merge, deploy, exposure, and completion
4. Known gaps and accepted risk owner
5. Feedback-time budget
6. Evidence maintenance and stale-signal review
7. How escaped failures update earlier layers

The portfolio is a plan. Record execution and adjudication separately; an unrun method or unobserved signal is an evidence gap, not a passing result.
