---
name: autonomous-delivery
description: Complete an authorized software change while detecting, applying, and integrating the specialist judgments it needs. Use for requests such as go fix it or take this through completion. Own continuity and verification; keep routine choices moving, and pause dependent work for unresolved consequential judgment, missing authority, or unsafe execution.
---

# Autonomous Delivery

Complete one requested software outcome and make the result easy to review.
Own specialist coverage, continuity, integration, repair, cleanup, and the
debrief while specialist skills retain their decisions and evidence contracts.

## Establish the execution boundary

- Treat an implementation request as authority for necessary local discovery,
  design, edits, and checks within its scope. Discussion, diagnosis, planning,
  or review alone authorizes only the requested result.
- Recover the outcome, non-goals, constraints, existing decisions, and action
  permissions from the request and repository before asking the user.
- Reuse explicit authorization and adopted policy. Do not ask again for an
  already authorized action unless its scope, conditions, or consequences change.
- Choose routine means independently when the outcome remains within that
  boundary. Record a reversible assumption and continue when an alternative
  would change only implementation detail.
- Preserve unrelated work and existing authoritative records. Use the current
  issue, specification, or change surface when durable state is needed.
- Keep one primary executor responsible for the outcome. Apply specialist
  workflows in the current session or delegate permitted, bounded work;
  routing alone does not complete the specialist result.
- A skill supplies advisory instructions. Existing hooks, permissions, checks,
  and branch controls remain enforceable boundaries; do not bypass them.

## Pause only for a controlling decision or action

Assess the next decision by impact, uncertainty, blast radius, and recovery
cost. Code being revertible does not establish that data, external effects,
or adopted business meaning can be reversed.

Before crossing an uncovered boundary, obtain the accountable human's decision:

- A new or reinterpreted domain concept, invariant, classification, or user
  promise changes what the product means. A private helper name alone does not.
- A consequential database schema or stored-data decision changes identity,
  invariants, compatibility, authority, or recovery; or data may be deleted.
  Prepare the proposal and isolated rehearsal first; obtain upfront acceptance
  before adopting that decision in maintained implementation.
- A consequential public contract, trust boundary, security policy, architecture
  commitment, or resource obligation lacks accepted intent or risk ownership.
- Production, publication, merge, external communication, destructive operations,
  or sensitive-data transfer exceeds the request's explicit or adopted authority.
- Available inputs cannot distinguish required outcomes, evidence contradicts
  accepted intent, or missing access prevents a required verification claim.

These are conditional gates, not topic-based bans. An accepted schema design
can be implemented and tested locally. Routine local mechanics, such as a
non-unique index preserving meaning and compatibility, may proceed with evidence
of bounded cost and recovery. Applying migrations to shared state still needs
applicable environment authority. Ordinary repairs to an existing security control need
no new policy decision when its meaning and execution boundary are established.

Prepare the concrete choice, evidence, recommended option, alternatives,
consequences, recovery limits, and exact action needing authorization. Complete
safe independent work first. Ask only the smallest decision-changing question;
preserve a resume point and stop the dependent slice. Do not use post-review to
retroactively authorize an irreversible effect or consequential meaning change.

## Check specialist coverage before dependent work

- Inspect the actual changed behavior, concepts, state, interfaces, trust and
  recovery boundaries, consumers, and workload against the triggers below.
  Task labels such as small fix, CRUD, or UI polish do not establish coverage.
- For each material trigger, identify the owned question and any accepted
  result. Reuse it only when its scope, assumptions, evidence, and authority
  still fit; absence of investigation is not evidence that a lens is irrelevant.
- For a triggered question without a sufficient current result, read and apply
  the owning skill before dependent implementation. Use its workflow and gates;
  a skill name, route, or generic checklist alone does not supply its judgment.
- Carry the result into behavior, design, implementation, or verification.
  Preserve proposed, accepted, and unresolved status; resolve conflicts through
  their owners. Specialist advice does not grant human acceptance or action authority.
- Keep a compact session note linking each material question to its owner,
  applied or reused result, and implementation consequence or remaining block.
  Do not require a separate document, all-catalog ledger, or every specialist.
- If a needed skill is unavailable, disclose that gap. Perform ordinary work
  within competence and authority, but do not claim the specialist was applied.
  Pause only work that needs the missing judgment or evidence.
- Repeat the affected coverage check when discovery, implementation, feedback,
  or verification reveals new meaning, exceptions, cost, or failure paths.
  Before closure, account for every material trigger and resolve required gaps;
  otherwise report the dependent outcome as incomplete.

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

These triggers identify questions to examine, not mandatory lifecycle stages.
A sufficient accepted result may satisfy a trigger without rerunning its skill.

| Evidence or decision in the affected path | Owning workflow |
| --- | --- |
| Unexplained bug, regression, or performance symptom; cause not established by a plausible patch or passing test alone | `software-failure-diagnosis` |
| Accepted change leaves desired behavior, failure cases, or acceptance claims ambiguous | `software-change-specification` |
| Existing cross-surface path is unclear | `architecture-surface-mapping` |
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
| Consequential architecture quality assumptions need independent scenario challenge | `architecture-risk-evaluation` |
| Material consequence, novelty, uncertainty, or repository policy requires independent diff review | `code-review` |
| Missing verification methods or independent evidence | `software-verification` |
| Concurrent workstreams need shared steering | `technical-program-orchestration` |

Routine workload sizing stays with implementation. Investigate acquisition,
processing, retained state, concurrency, and fanout only as the affected path
requires. Label estimates; measure when uncertainty could reverse the choice.
Do not invent scale targets, require every specialist, or create a document
for each stage. Persist decisions and re-entry state when their later use needs
it; keep a small uninterrupted fix in the session and final debrief.

## Reject superficial completion

- A plan, routed question, generated test, or successful build is not the
  delivered outcome. Distinguish implemented, verified, and released results.
- Do not change acceptance criteria, weaken checks, or suppress failures to
  close the task. Resolve disputed criteria through their owner.
- Post-review is suitable for authorized reversible choices with adequate
  evidence. It does not replace required independent review or human gates.
- A review-only request remains read-only even when this skill is invoked.
