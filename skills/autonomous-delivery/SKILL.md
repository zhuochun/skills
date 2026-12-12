---
name: autonomous-delivery
description: Carry one authorized software change through delivery and verification. Use for “go fix it” or “take this through completion” when specialist judgments need integration. Keep reversible choices moving. Pause only dependent work for consequential uncertainty, missing authority, or unsafe execution.
---

# Autonomous Delivery

Complete one requested software outcome and make the result easy to review.
Own specialist coverage, continuity, integration, repair, cleanup, and the
debrief while specialist skills retain their decisions and evidence contracts.

## Establish the execution boundary

- Recover outcome, non-goals, constraints, decisions and permissions from the
  request and repository. Implementation covers necessary in-scope local discovery,
  design, edits and checks. Discussion, diagnosis, planning or review alone
  authorizes only that result.
- Reuse explicit authority and adopted policy unless scope, conditions or
  consequences change. Choose routine means. Record reversible assumptions
  and proceed when alternatives affect only implementation detail.
- Preserve unrelated work. Use existing authoritative records for durable state.
  Keep one primary executor, applying specialist workflows locally or delegating
  permitted bounded work. Respect hooks, permissions, checks and branch controls.

## Pause only for a controlling decision or action

Assess impact, uncertainty, blast radius and recovery. Reverting code may leave
data, external effects or adopted meaning unchanged. Obtain the accountable
human's decision before crossing any of these uncovered boundaries.

- Changed product meaning, invariants, classifications or promises.
- Consequential schema or data choices affecting identity, invariants, compatibility,
  authority, recovery or deletion. Prepare a proposal and isolated rehearsal.
  Obtain acceptance before adopting the decision in maintained implementation.
- Public contracts, trust, security policy, architecture or resource commitments
  with consequential gaps in intent or risk ownership.
- Production, publication, merge, external communication, destructive operations
  or sensitive transfers beyond current authority.
- Inputs cannot distinguish required outcomes, evidence contradicts accepted
  intent, or missing access blocks required verification.

Implement accepted schemas locally. Shared migrations need environment authority.
Routine indexes preserving semantics and compatibility may proceed with bounded
cost and recovery evidence. Repair established security controls within authority.

Finish safe independent work. Pause the dependent slice with a resume point.
Present evidence, options, recommendation, consequences, recovery limits and
the exact action. Ask only what changes the decision. Never defer permission
for irreversible effects or consequential meaning to post-review.

## Check specialist coverage before dependent work

Check the affected path against the table below before implementation.
Inspect meaning, behavior, state, interfaces, consumers, workload, trust and
recovery even for a “small fix”. For each material question:

- **Covered** — reuse an accepted result if scope, assumptions, evidence and
  authority still fit.
- **Open** — read and apply the owning workflow and gates before dependent
  work. Integrate the result. Preserve proposed, accepted or unresolved status.
  Resolve conflicts through owners. Advice confers no authority.
- **Unavailable** — disclose the gap without claiming specialist coverage.
  Pause only dependent work. Continue within competence and authority.

Keep one short session note per material question linking owner, result and
consequence or block. Recheck affected questions after new meaning, exceptions,
costs or failure paths emerge. At closure mark incomplete any outcome still
missing required judgment or evidence.

## Drive the change

1. **Ground the outcome.** Inspect effective repository instructions, dirty
   state, current behavior, callers, tests, decisions, and operating constraints.
   Trace the affected path from input through state and effects to the observable
   result. Expand discovery only while it can change the decision or evidence.
2. **Resolve the needed judgments.** Run the coverage check and integrate the
   results into current and desired behavior, invariants, consumers, success
   and failure examples, assumptions, and acceptance evidence. Keep a small
   reversible change inline. Use the simplest suitable arrangement and preserve
   accepted claims and human gates.
   When comparing structures, show a small current/candidate flow, tree, table,
   or diff containing the relationships that decide the choice.
3. **Implement a coherent vertical slice.** Use `scoped-change-implementation`
   for behavior change or `behavior-preserving-refactoring` for pure structure.
   The primary executor retains continuity while applying that workflow.
   Include the integration, documentation, and authorized cleanup needed for
   the outcome. Avoid speculative follow-ons or unrelated upgrades.
4. **Run the evidence loop.** Define expected results before observing the
   candidate. Start with the cheapest meaningful check, then run required
   repository and affected integration checks. Exercise the actual consumer
   path when the requested result includes a UI or running system. Preserve
   command results, environment, snapshot, failures, and untested regions.
5. **Challenge and repair.** When a workaround, unexpected cost, or limitation
   challenges fit, compare a concrete counterexample and credible alternative.
   Reopen only the affected decision and coverage; repair supported defects
   within authority, then rerun invalidated checks. Give required independent
   evaluators the contract, artifact, and raw evidence with the right to reject.
6. **Close with a reviewable result.** Inspect the final diff, coverage, and
   remaining state. Complete applicable findings and required independent
   confirmation; the builder's account is not independent certification.
   Report delivered behavior, material decisions and assumptions, executed
   evidence and its limits, deviations, cleanup, residual risk, and the human
   review focus. Name incomplete actions and their exact resumption condition.

Keep feedback and repair bounded by new evidence. If repeated attempts produce
no progress, change the hypothesis, method, or slice before retrying. A real
environment blocker may end the run with partial work; label it incomplete
instead of claiming verification or asking the human to do discoverable work.

## Recognize specialist triggers

Use only rows supported by the affected path.

| Evidence or decision in the affected path | Owning workflow |
| --- | --- |
| Unexplained bug, regression, or performance symptom; cause not established by a plausible patch or passing test alone | `software-failure-diagnosis` |
| Accepted change leaves desired behavior, failure cases, or acceptance claims ambiguous | `software-change-specification` |
| Existing cross-surface path is unclear | `software-system-mapping` |
| New or changed business concepts, identity, classifications, invariants, lifecycle, translations, or repeated semantic exceptions | `domain-modeling` |
| Consequential user flows, interaction states, feedback, access, or recovery remain unsettled | `experience-design-specification` |
| Responsibilities, state ownership, interfaces, and execution need resolution together | `software-system-design` |
| One module seam, abstraction, or interface needs a retain-or-redesign decision | `deep-module-design` |
| Deployment, data, or failure enforcement boundary | `service-boundary-design` |
| Threats, secure defaults, or control ownership | `software-security-design` |
| Demand, overload, or recovery envelope | `service-capacity-engineering` |
| Independently consumed contract compatibility | `software-contract-evolution` |
| Transition states, cutover, and retirement | `migration-planning` |
| Exposure, flags, or promotion controls | `controlled-release-design` |
| Runtime signal semantics and control visibility | `observability-design` |
| Consequential or contested tradeoff | `decision-facilitation` |
| Fixed specification integrity | `specification-review` |
| Consequential architecture quality assumptions need independent scenario challenge | `software-risk-assessment` |
| Material consequence, novelty, uncertainty, or repository policy requires independent diff review | `code-review` |
| Missing verification methods or independent evidence | `software-verification` |
| Concurrent workstreams need shared steering | `technical-program-orchestration` |

Routine workload sizing stays with implementation. Investigate acquisition,
processing, retained state, concurrency, and fanout only as the affected path
requires. Label estimates; measure when uncertainty could reverse the choice.
Do not invent scale targets, require every specialist, or create a document
for each stage. Persist decisions and re-entry state when their later use needs
it; keep a small uninterrupted fix in the session and final debrief.

## Check closure

Keep review-only requests read-only. Distinguish implemented, verified and
released outcomes. A passing build alone cannot establish delivery. Route disputed
criteria to their owner. Never weaken checks or suppress failures. Reserve
post-review for authorized reversible choices with adequate evidence and
preserve required independent review and human gates.
