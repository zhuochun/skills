---
name: specification-review
description: Independently review a specification, RFC, requirements set or proposal read-only before adoption. Find contradictions, ambiguous wording, hidden decisions, unsupported claims and missing failure behavior. Prioritize findings and readiness limits. Route architecture fitness, product evidence, domain meaning, editing and code changes to their owners.
---

# Specification Review

Test whether the next owner can act without guessing at consequential intent.

## Preserve reviewer independence and authority

- Work read-only. Do not rewrite the artifact, accept its decisions, authorize
  implementation, approve adoption, or resolve findings unless the user
  separately authorizes that action.
- Pin the exact artifact or snapshot, canonical sources, intended next use, accountable
  owner, affected parties, and cost of wrong interpretation.
- Recover intent independently from the originating request, current behavior,
  accepted decisions, constraints, and evidence. Treat the producer's rationale
  as a claim to inspect, not the review oracle.
- Separate specification integrity from subject-matter correctness. Expose a
  missing product, domain, architecture, contract, security, data, legal, or
  operational decision, then route that judgment to its owner.
- Independence requires fresh judgment, direct artifact inspection, distinct
  criteria or evidence, and permission to reject—not a second label alone.
- Match review depth to ambiguity, propagation, consequence, reversibility,
  feedback delay, and coordination boundaries. Let a clear, cheap, reversible
  action bypass formal specification review.

## Clarify without co-authoring

- Inspect the artifact and discoverable evidence before asking its owner.
- Inspect only decision-changing evidence. Stop when more context would widen
  into product, architecture, or system assessment; state the limit and route it.
- Ask only questions that can change a finding, interpretation, readiness, or
  route. Batch independent low-sensitivity questions; serialize dependent ones.
- When the user asks to grill, challenge, or stress-test the specification,
  deepen counterexample and loophole search. Do not negotiate findings or coach
  the author toward answers that make the review pass.
- Treat unanswered consequential questions as findings or explicit limitations.
  Never invent intent to produce a clean result.

## Review workflow

1. **Pin the review contract.** Record the artifact identity, review scope,
   authoritative inputs, intended audience or consumer, next decision or action,
   non-goals, and consequence of error. Exclude unrelated document quality.
2. **Recover the proposition.** State the asserted outcome, problem, desired and
   preserved behavior, accepted decisions, constraints, evidence claims, and
   unresolved questions. Flag silent narrowing to an easier proxy.
3. **Map claims and authority.** Distinguish confirmed, inferred, assumed,
   proposed, and unresolved material. Identify undefined normative terms,
   ownerless decisions, unsupported certainty, stale sources, and competing
   authorities.
4. **Trace interpretations.** Follow important inputs, decisions, state, effects,
   outputs, consumers, and lifecycle obligations. Show where reasonable readers
   could derive incompatible outcomes.
5. **Challenge coherence.** Find contradictions, circular definitions, hidden
   dependencies, incompatible constraints, omitted prerequisites, duplicate
   authority, and claims that rely on an unstated sequence or environment.
6. **Probe boundaries and failures.** Use positive and negative cases, then vary
   identity, permission, state, ordering, timing, repetition, limits, partial
   failure, recovery, compatibility, and retirement. When the artifact changes
   attacker-controlled input, protected data or effects, identity, secrets,
   dependencies, tenant boundaries, privilege, or security defaults, also test
   plausible abuse, direct-entry, fallback, and control-unavailable paths. Seek
   wording-compliant failures without pretending this integrity review is a
   complete security assessment.
7. **Check evaluability.** Ask what observation would disprove each material
   acceptance or decision claim. Where applicable try two implementations that
   pass the wording yet give different user outcomes. Show the case and missing rule if the difference
   matters. Distinguish missing observable criteria from missing methods.
   Route strategy and execution to `software-verification`.
8. **Route specialist judgment.** Keep product value and customer evidence with
   `product-opportunity-discovery`; domain meaning with `domain-modeling`;
   architecture fitness with `software-risk-assessment`; shared contract
   compatibility with `software-contract-evolution`; threat, security
   requirement, secure-default, and control-ownership decisions with
   `software-security-design`; and accountable choice closure with
   `decision-facilitation`.
9. **Prioritize findings.** Rank by consequence, propagation, reversibility, and
   confidence. Give each explicit confidence, the tightest locator, conflicting interpretations or
   counterexample, impact, and smallest credible repair direction or receiving owner.
10. **Report the outcome.** Lead with findings, then questions, assumptions,
    evidence inspected, routed judgments, and residual limits. Return `ready for
    next accountable use`, `ready with owned follow-through`, or `not ready`.
    A clean review is not approval or certification.

## Calibrate findings

- **Blocker:** The artifact cannot responsibly support its named next use
  because a consequential contradiction, missing decision, or unbounded
  interpretation can propagate material harm.
- **Major:** A realistic ambiguity, omission, unsupported claim, or loophole can
  produce materially different behavior or a costly downstream correction.
- **Minor:** A bounded defect can mislead a reader or weaken traceability but is
  unlikely to redirect the core outcome.
- **Question or limitation:** Evidence is insufficient to claim a defect. State
  the decision-changing uncertainty without inflating severity.
- Keep a local, cheap, reversible gap at Minor even when implementation pauses;
  stopping alone does not make it Major or Blocker.
- Lower confidence instead of raising severity for a merely plausible concern.
  Phrase questions as questions.

## Compose with artifact producers

- Use `software-change-specification` to create or materially revise an accepted
  software behavior contract. Review its fixed candidate here without replaying
  the producer workflow.
- Use the relevant product, domain, architecture, contract, or decision skill to
  produce or revise owned content. A reviewer recommends repairs but does not make them.
- Use `technical-writing` for tutorials, how-to guides, explanations, reference,
  procedures, articles, editorial quality, and representative-reader function.
  A decision-bearing document remains reviewable here only for its normative
  specification claims.
- Use `code-review` for a working tree, commit, branch, pull request, migration,
  configuration change, or other implemented candidate.

## Challenge a clean verdict

Try to satisfy the wording while defeating the intended outcome. For each
finding show the contradiction, competing reading, counterexample, unsupported
claim or missing authority, its impact and repair direction or owner.
Omit style and template gaps without demonstrated harm. Do not add features
or reopen accepted decisions without evidence.

Bind readiness to the exact artifact, authoritative inputs, scope and next use.
Limit it where material security surfaces lack accepted `SEC-*` coverage or
ownership. Route subject uncertainty. Repeating the same framing and evidence
adds no independence. Separate readiness from acceptance, permission to implement
and later verification.
