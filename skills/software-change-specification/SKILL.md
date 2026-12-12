---
name: software-change-specification
description: Specify accepted software changes when implementers would otherwise invent consequential behavior. Recover current and desired behavior, invariants, scope, acceptance claims and unresolved decisions. Route fixed drafts to specification-review, clear small changes to scoped-change-implementation and specialist judgments to their owners.
---

# Software Change Specification

Make intended behavior reviewable without prescribing the patch.

## Preserve authority and flow

- Work read-only by default. Do not edit code, authorize implementation, assign teams, promise delivery, or approve release merely because the specification is ready.
- Identify the change owner and needed domain, product, consumer, security, privacy, data, and operational owners. Humans confirm disputed meaning and residual risk.
- Recover evidence from the request, current behavior, code, tests, contracts, decisions, telemetry, incidents, and named stakeholders. Mark material statements as confirmed, inferred, assumed, proposed, or unresolved instead of manufacturing certainty.
- Match depth to uncertainty, consequence, reversibility, and coordination. Keep local reversible changes in `scoped-change-implementation`; use this skill when clarification has decision value.
- Use the existing issue, plan, conversation, or artifact. Update its canonical surface within existing record-write authority; otherwise return inline. Never create a second handoff record.
- Keep local transcripts, session IDs, and raw review logs in an existing private or ignored evidence surface. Specifications carry accepted meaning, unresolved decisions, self-contained rationale, and evidence accessible to their intended readers.
- Keep opportunity selection, domain meaning, architecture design, contract evolution, rollout, verification methods, and implementation with their canonical owners. Reference their decisions by stable key and plain-language label when present rather than copying entire artifacts.
- “Implementation-ready” does not authorize missing domain, architecture, compatibility, security, data, or recovery decisions. Return a conditional partial specification and `not ready` when owners have not decided.
- Inspect discoverable behavior before asking the owner. Expose relevant ambiguity, assumptions, unknowns, and missing authority even without interaction.

## Clarify and stress-test interactively

- Use interactive clarification when the user asks to grill, challenge, or stress-test the change, or when material owner-controlled ambiguity blocks a useful specification.
- Ask only questions changing behavior, examples, boundaries, invariants, failure semantics, acceptance claims, or readiness. Route specialist decisions to their owners.
- Partition questions by behavioral and disclosure dependency. Batch independent low-sensitivity questions; serialize adaptive, sensitive, or gating ones.
- After each batch, update the behavioral model and suppress questions answered by repository evidence or prior responses. Challenge the clarified model with disagreement-rich examples and failure cases before declaring readiness.

## Specification workflow

1. **Frame the decision.** State outcome, urgency, request and decision authority, users/callers, environment, obligation, and consequence. Separate accepted direction from implementation permission.
2. **Recover current behavior.** Trace the relevant user or caller path through inputs, decisions, state, effects, outputs, contracts, and operating controls. Distinguish documented intent, observed behavior, supported behavior, accidental behavior, and unknown behavior. Do not let the requested solution become the only description of the problem.
3. **Separate requirements from solutions.** Classify outcomes, constraints,
   accepted designs, proposals and open questions. Preserve mandates with source
   and rationale. Treat unverified prescriptions as options until owner acceptance.
   Keep accepted behavior confirmed even when implementation proves difficult.
   Record why the mechanism should work and the supporting evidence or assumption.
   When costs, limitations or workarounds undermine fit, reopen only the affected
   decision.

4. **Map affected surfaces.** Name relevant journey, entry points, domain decisions, state authority, data lifecycle, consumers, contracts, permissions, dependencies, trust or tenant boundaries, attacker-controlled inputs, protected effects, failure/recovery, telemetry, release controls, and owners. Record confidence; omit irrelevant fields.
   When the change involves UX, apply the experience-design composition below
   before finalizing dependent behavior or readiness. UX includes changes to
   user-facing concepts, flows, information hierarchy, interaction states,
   feedback, access, or platform continuity, even without a new screen.
5. **Probe with examples.** Pair success and rejection. Vary relevant order, identity,
   timing, retries, failure, permissions, entry paths and unsafe defaults.
   When histories require different outcomes, identify the distinguishing signal
   at decision time. If missing, preserve confirmed behavior, route the gap to
   the design owner and mark dependent work `not ready`. Leave only undecided
   behavior open for its owner. Collect conflicting views independently.
   Retain representative cases only after resolution. Route undecided threats
   or controls to `software-security-design`.
   Where the mechanism's fit is uncertain, include a case where it behaves as
   requested but the intended outcome remains unmet. Recover relevant data
   bounds, demand, and user-visible quality targets with their evidence;
   label missing bounds instead of inferring scale from repository size.
   Keep sizing methods and capacity decisions with their specialist owners.
6. **Define the change contract.** State confirmed desired behavior, preserved behavior, invariants, validation and authorization rules, state transitions and authority, effects, error and failure semantics, compatibility expectations, quality constraints, recovery expectations, and explicit non-goals. Preserve accepted `SEC-*` requirements, enforcement boundaries, secure defaults, and exception behavior from `software-security-design`. Where an owning decision is unresolved, state the obligation and conditional alternatives without selecting one; keep dependent claims conditional. Describe what must be true without prescribing file edits, service ownership, protocol shape, migration policy, or implementation choreography.
7. **Bound delivery.** Identify the smallest useful end-to-end slice and independent follow-ons. Name prerequisites and cross-slice invariants; route workstream steering to `technical-program-orchestration` and replacement-state movement to `migration-planning`.
8. **Name acceptance claims.** Give each consequential claim a stable key and plain-language label, such as `CHG-refund-once — One approved refund produces at most one transfer`. State the behavior and representative conditions that make the claim meaningful. Do not select test methods, environments, or production signals here; route those to `software-verification` and `observability-design`.
9. **Route uncertainty.** For each material unknown outside behavioral-specification authority, state why it matters, owner, smallest probe/skill, and whether work can proceed. Do not gate every unknown, hide decisions as assumptions, or invent closure.
10. **Make readiness explicit.** Return `ready`, `ready with owned follow-through`, or `not ready`, with the evidence basis and accountable confirmation still required. A ready specification means an implementer should not need to invent consequential behavior; it does not prove the design, authorize implementation, or certify release.

Keep a local reversible contract compact. Increase precision when ambiguity,
concurrency, partial failure, safety, or difficult reversal widens the state space.
Read the relevant section of [references/change-specification.md](references/change-specification.md)
when an unresolved form, state-space, or probe-versus-claim question needs it;
choosing a compact result alone does not require the reference.

## Compose without taking over

- Consume accepted scope, claims, evidence, and the current question. Preserve
  meaning and reopen only the decision affected by contradictory evidence,
  weakened outcome or operating fit, or a blocker. Return the contract and
  readiness delta; a proposed revision does not supersede accepted behavior.
- Send a fixed consequential candidate to `specification-review` for independent
  ambiguity, contradiction, loophole, and readiness judgment. Apply accepted
  repairs here; the reviewer does not rewrite or settle routed decisions.
- Leave investment to product discovery; meaning to `domain-modeling`;
  end-to-end technical synthesis to `software-system-design`; focused boundaries to
  `service-boundary-design` or `deep-module-design`; and unexplained failure to
  `software-failure-diagnosis`.
- For UX changes check accepted decisions against the affected experience and
  environments. Skip backend-only work without UX effects. Reuse sufficient
  decisions directly. For missing or contradicted consequential choices, read
  [experience-design-specification](../experience-design-specification/SKILL.md)
  and apply it only to those gaps. Supply outcome, current evidence, environments,
  constraints, accepted decisions and open questions.
  Resume with accepted references in the behavior delta and `CHG-*` claims.
  Keep proposals conditional. If the skill or a required decision is unavailable,
  name the blocked slice, mark dependent work `not ready` and continue independent
  work. Do not infer the workflow from its name.

- Leave security threat and control decisions to `software-security-design`;
  compatibility and deprecation to `software-contract-evolution`;
  transition states to `migration-planning`; release controls to
  `controlled-release-design`; signals to `observability-design`; evidence
  methods to `software-verification`; and multi-workstream flow to
  `technical-program-orchestration`.
- Send intentional behavior changes to `scoped-change-implementation` and
  structure-only work to `behavior-preserving-refactoring`. Do not create a
  second change record or invent behavior to make either route ready.

## Validate the specification delta

Check meaning, links, examples, and affected consumers. Reuse valid runtime evidence
after prose-only edits. Reassess evidence for changed current-behavior claims or
executable inputs, suspect results, and required fresh checks; run only the
runtime checks those obligations need. Keep new desired-behavior claims unverified
and route their methods to `software-verification`. Preserve known failures and
evidence limits; document checks do not verify behavior.

## Hand off only what is ready

Use the contract itself as the handoff. For multiple decisions, states, effects
or owners include one self-contained text flow, table or diff. Mark current,
desired, preserved, accidental and unknown behavior. Connect evidence-ranked
examples and affected consumers to observable `CHG-*` claims and the coherent
slice. State what implementers may rely on, must not infer and still need confirmed.
Ownerless blocking decisions prevent readiness. Missing paperwork alone need
not delay reversible work.

Keep implementation steps, test strategy, rollout and migration sequencing
with their owners. Readiness grants no implementation or release authority
and establishes no verification result.
