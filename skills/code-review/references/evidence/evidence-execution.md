# Software Verification Execution Reference

Keep execution records in the repository's existing test, CI, experiment, or change artifact when possible. Do not create a parallel evidence bureaucracy.

## Result status

- **Pass:** The executed method satisfied the predeclared oracle under the recorded conditions.
- **Fail:** The method produced a valid counterexample or crossed a fixed failure threshold.
- **Inconclusive:** The method, environment, oracle, harness, or evidence integrity cannot adjudicate the claim.
- **Not run:** Execution did not occur. State why and who owns the missing action.

Never use “pass with caveats” when the caveat invalidates the oracle or requested environment. Use **inconclusive**.

## Evidence ledger

| Claim key and label | Method and oracle | Version, environment, and inputs | Invocation and artifact | Result | Limits and next action |
| --- | --- | --- | --- | --- | --- |

## Attempt record

- Claim key and label:
- Strategy version or source:
- Executor and evidence owner:
- Start/end time when material:
- System and dependency versions:
- Configuration, instrumentation, and data identity:
- Exact invocation or experiment steps:
- Workload, seed, schedule, population, or failure injected:
- Predeclared oracle and tolerance:
- Stop condition and isolation:
- Exit status and raw artifacts:
- Result classification:
- Unexpected observations:
- Cleanup and restoration evidence:

## Counterexample record

- Claim violated:
- Smallest still-reproducing input, history, or condition:
- Original and minimized evidence:
- Reproduction command or replay identity:
- Whether failure belongs to product, harness, environment, or oracle:
- Evidence that rejects nearby explanations:
- Regression destination and owner:

## Method boundary prompts

- **Check effectiveness:** Do planned controls reject a violating case for the
  intended reason and accept a legitimate case? Scale controls to distinct
  uncertainty; reuse valid evidence rather than requiring a new mutation for
  every run. Missing controls leave effectiveness unverified.
- **Discovery and enforcement:** Did the method examine the intended inputs,
  or pass through empty discovery, unresolved inputs, or excluded scope?
  For targeted runs, record selected and omitted claims; reconcile required
  inventory with discovered cases so new or unmapped checks cannot silently
  disappear. Unexpectedly empty required selection is a harness error. When
  enforcement is claimed, does the actual required path run the check and fail
  when it rejects a case? Distinguish advisory output from enforced controls.
- **Exceptions and baselines:** Are exclusions scoped, justified, owned, and
  subject to a revisit condition? Preserve existing violations and accepted
  no-new-violations policies visibly. Do not refresh a baseline or weaken an
  oracle to fit results; revise the contract with its owner and rerun affected
  evidence when the accepted requirement changes.

- **Static/model evidence:** Which implementation and environment assumptions remain unconnected?
- **Example or contract tests:** Which consumer, adapter, ordering, failure, or version states remain outside the seam?
- **Property/fuzz evidence:** Is the oracle meaningful, and what input regions did generation actually reach?
- **Simulation:** Which network, disk, clock, runtime, dependency, or operator behavior is simplified?
- **Load/performance:** Does workload, offered load, data size, topology, warm-up, and statistic match the claim?
- **Fault injection/game day:** Is steady state customer-visible, is the experiment bounded, and did the control path remain usable?
- **Canary/shadow/runtime:** Which cohorts and rare paths were absent, and were side effects isolated or comparable? Preserve test identity across storage, messaging, caches, observability, and effects; stop if context can leak.

## Reviewable expectations and journey evidence

Use a golden record (a versioned expected result) when representative output
or a journey is easier to review that way. Do not require snapshots or a new
reporting format when ordinary assertions and existing artifacts are sufficient.

- Present the behavior claim, meaningful inputs, expected and observed outcomes,
  result, and exact differences in language the reviewer can interpret. Use
  stable case or step identifiers when feedback needs to refer to a journey.
  Supplement with screenshots or traces only where they expose relevant evidence.
- Keep expectations independent of the candidate's production logic. Shared
  fixtures align checks but may share a wrong assumption; agreement is not
  independent confirmation of the contract.
- Normalize only declared incidental variation. Preserve claim-bearing values,
  ordering, identity relationships, side effects, and negative assertions.
  Fix visual tolerances and environment assumptions before judging captures;
  uncalibrated screenshots support review without establishing an automated gate.
- Exercise the supported consumer path for each transition claimed by a journey.
  Controlled setup may bypass unrelated steps, but cannot establish those steps
  as verified. Observe relevant state before and after actions; use bounded
  readiness or completion conditions instead of fixed sleeps.
- Keep normal execution from rewriting accepted expectations. Distinguish a
  product mismatch, harness/environment defect, and disputed expectation.
  Propose an expectation change with its differences; obtain the owning contract
  decision within existing authority before replacement, then rerun affected
  claims. Observed output alone is not that authority.

## Independence calibration

Increase separation when a failure would be costly, hard to reverse, easy for the builder to rationalize, or dependent on subjective interpretation. Independence may mean a fresh context, different owner, separately authored oracle, external reference implementation, consumer-owned contract, or production evidence. It does not require a different person for every local test.
