---
name: behavior-preserving-refactoring
description: Restructure software while preserving supported behavior, compatibility and operational semantics. Use for authorized redesign, legacy seams, abstraction changes, ownership transfer or coupling reduction. Route intentional behavior changes to scoped-change-implementation and undecided redesign of a completed architecture to retrospective-architecture-review.
---

# Behavior-Preserving Refactoring

Transfer ownership in small green steps. Keep support decisions visible.

## Preserve behavior and authority

- Confirm that structural implementation is authorized. For discuss, assess, or redesign requests, remain read-only and route to the relevant design skill.
- Be the sole primary executor for an authorized structural slice; do not wrap it in `scoped-change-implementation`, which owns intentional behavior change.
- Classify the requested effect rather than trusting words such as cleanup, compatibility, simplification, or refactor. A change to accepted inputs, returned values, errors or fallbacks, ordering or precedence, state transitions, data meaning, compatibility or support, or operational semantics is not behavior-preserving.
- Route an accepted semantic change to `scoped-change-implementation`; route unresolved behavior or support policy to `software-change-specification` or its accountable owner. Split mixed work so the structural slice has an explicit preservation boundary.
- Consume accepted scope, design, commitments, assurance, and valid evidence; recheck only contradictions or facts blocking equivalence.
- Define observable behavior and compatibility before editing. Declared, tested, observed, and inferred evidence may disagree.
- Owners decide intentional retirements or behavior changes; split them into an explicit `scoped-change-implementation` contract.
- Preserve unrelated work, repository conventions, data, public interfaces, failure semantics, performance obligations, and operational controls unless the authorized scope says otherwise.
- Do not treat existing tests as complete support policy or existing implementation details as automatically contractual.

## Refactoring workflow

1. **Frame the pressure.** Name repeated change, leaked knowledge, ownership confusion, meaning-search, test pain, or consolidation need. State the improvement and stable behavior.
2. **Build the commitment set.** Use accepted specifications or owner decisions unless evidence exposes an uncovered case or contradiction. Reconcile docs, interfaces, consumers, tests, production, incidents, and code. Mark behavior **preserve**, **explicit retirement decision required**, or **unresolved**. Stop only for an unauthorized consequential support or compatibility choice; name competing outcomes and the smallest decision without encoding either.
3. **Establish a trusted baseline.** Reuse snapshot-matched evidence or run the fastest credible behavior check. Without seams characterize the broadest owned boundary exercising valuable behavior. For risky replacements compare old and new on identical histories in isolation. Control only incidental nondeterminism. Investigate divergence against commitments before treating either output as correct.
4. **Choose the next seam.** Consume `deep-module-design` when available; otherwise bound one hidden decision, coherent behavior, state owner, resource, or effect. Do not extract interfaces merely around classes, phases, or mocks. Inline a wrong abstraction and observe variation before re-extracting genuinely shared knowledge.
5. **Refactor green to green.** Make one structural move, run the narrow trusted signal, and keep green or undo. Prefer reviewable, reversible rename, move, inline, extract, value, redirection, or interface narrowing.
6. **Transfer ownership.** Move behavior, state, representation, and lifecycle together when they form one decision boundary. For coexistence, name the authority, synchronization/comparison rule, and exit. Never leave two decision owners.
7. **Evolve evidence.** Reuse evidence for unaffected claims after prose-only edits; changed claims or executable inputs, suspect evidence, required repository gates, or explicitly fresh verification can require runtime checks. Preserve known failures and evidence limits. Keep durable tests on behavior and public contracts. As seams appear, move confidence from broad characterization to faster unit, component, contract, or integration evidence. Remove implementation-coupled tests that protect only a superseded seam after interface-level evidence covers the same behavior. Retain broad cases that protect independent integration or end-to-end risk. Do not layer duplicate suites around old and new ownership.
8. **Check nonfunctional equivalence proportionately.** Inspect performance, concurrency, ordering, resource lifecycle, failure handling, observability, data shape, and operational procedures when callers or operators rely on them. Use `software-verification` for consequential equivalence claims or separately authored evidence.
9. **Remove superseded structure.** After callers move and exit evidence passes, remove old implementations, pass-throughs, adapters, obsolete mocks, duplicate state, flags, and scaffolding. Wrapping old authority is incomplete.
10. **Report preserved and changed structure.** Lead with the new ownership and interface shape. State behavior evidence, intentional differences, unresolved commitments, removed paths, remaining temporary machinery, and the limits of equivalence demonstrated.

Read [references/refactoring-control.md](references/refactoring-control.md) only when a durable commitment set, green-step plan, evidence-migration record, or equivalence record is useful.

## Check equivalence before closing

- Separate schema migrations, dependency replacements and support reductions.
  Reject abstractions that leave representation knowledge with callers.
- For material moves show one self-contained text comparison of old and new
  owners, interfaces, state or dependencies. Mark preserved commitments and exits.
  Name exercised dimensions. Unit tests alone cannot establish consumer, data,
  concurrency, performance, failure or operational equivalence.
- For a running outcome verify actual revision, configuration and contract
  versions through the requested consumer path. Without operational authority
  report the unverified runtime outcome.
- Require independent `code-review` when requested, mandated or when consequence,
  irreversibility, uncertainty or novelty leaves material risk beyond builder checks.
  Resolve actionable findings and obtain independent confirmation of material fixes.
  Small reversible work with sufficient evidence and no review requirement can close directly.
