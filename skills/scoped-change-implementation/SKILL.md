---
name: scoped-change-implementation
description: Implement a ready, authorized, bounded feature, enhancement, integration, configuration change, or causally supported fix in coherent vertical slices while preserving conventions, unrelated work, behavior, and controls. Fix authority does not establish cause; route unexplained failures to software-failure-diagnosis, pure structure to behavior-preserving-refactoring, and disposable learning to disposable-prototyping.
---

# Scoped Change Implementation

Turn an understood change into maintained software through small steps that exercise meaningful behavior boundaries.

## Preserve scope and authority

- Confirm that implementation is authorized. Treat requests to discuss, diagnose, assess, review, or plan as read-only.
- Treat authorization, bounded scope, and causal readiness as separate gates. Route even a small fix with an unexplained symptom to `software-failure-diagnosis` first.
- Route a disposable behavior, state, UI, or interaction artifact to `disposable-prototyping`; do not harden exploratory code accidentally.
- Be the sole primary executor for a behavior-changing slice. Route pure structure to `behavior-preserving-refactoring`; for mixed work, follow the nominated executor and borrow only necessary neighboring checks.
- Consume accepted scope, claims, design, assurance, and valid evidence. Reopen only the affected decision when new evidence undermines the approach's fit to the outcome or operating constraints, or blocks authorized behavior. Preserve accepted behavior until an authorized revision.
- Read repository instructions, local conventions, relevant decisions, tests, and the current worktree before editing. Preserve unrelated and partially completed user work.
- State the outcome, supported behavior, non-goals, hard constraints, and consequential assumptions. Do not enlarge a local change into an architecture migration.
- Consume supplied `CHG-*` claims, labels, evidence, non-goals, and unresolved decisions; reconcile contradictions rather than rewriting them. A local reversible change may use a compact inline contract.
- A supplied design or plan is intent and decision context, not permission to ignore contradictory code, runtime, data, or consumer evidence.
- Do not perform production experiments, releases, external writes, destructive operations, or irreversible migrations without explicit authority and safeguards.

## Implementation workflow

1. **Trace the current behavior.** Follow the user or caller path through entry point, decisions, state, effects, dependencies, and observable outcome. Identify the smallest public or operational seam that can prove the requested difference.
2. **Consume or define the contract.** Use supplied claims or owner decisions; apply the reopening rule above when new evidence or an uncovered case requires reconsideration. Otherwise name changed behavior, preserved invariants, consumers, compatibility, controls, evidence, and non-goals. Reconcile code, tests, docs, data, and expectations. Preserve supplied `SEC-*` requirements and threat boundaries. Stop when conflict requires an unauthorized behavior, compatibility, state, security, data, or recovery decision; name competing outcomes and route to `software-change-specification`, `software-security-design`, or the narrower owner. Preserve existing claim keys and labels.
   - Prove each requested behavioral distinction is executable from information at its decision seam. Name the observable input, state, event, or capability separating outcomes that must differ.
   - If required states are indistinguishable there, stop and identify the missing signal, contract rule, or owner decision. Do not invent a heuristic, broaden acceptance, or weaken an invariant.
   - Keep moving on routine implementation choices whose outcomes remain inside the accepted contract; lack of a prescribed code shape is not behavioral ambiguity.
   - Recover the purpose separately from the requested mechanism using available decisions and user examples. A precise ticket can still omit that relationship. Ask only when the missing purpose could materially change the implementation or acceptance claim; do not invent a replacement goal.
3. **Select a vertical slice.** Prefer one user-visible action or business activity exercised end to end. Include only needed input, decision, state, effect, output, and interface changes. Surgical means minimal coupling and ownership ambiguity, not line count.
   - Check the candidate against relevant workload and resource constraints before committing to it. Recover data bounds, request frequency, concurrency, deployment limits, and user-visible targets from the affected path and available evidence. Repository size and project labels are context clues, not workload measurements.
   - When costs could affect the choice, estimate the dominant end-to-end terms at representative and credible upper-bound workloads: acquisition, processing, retained data or copies, fanout, and repeated work. Label estimates and unsupported bounds; use local baselines where available. Measure when uncertainty could reverse the choice; route consequential capacity or verification-method decisions to `service-capacity-engineering` or `software-verification`.
   - Keep a simple bounded approach when it fits. Neither asymptotic complexity nor a fixed item-count threshold establishes practical adequacy; ordinary changes need no mandatory benchmark or capacity plan.
4. **Choose feedback.** Use test-driven development for a stable, valuable deterministic loop; otherwise choose the cheapest credible named check. A failure-path check must reject unexpected success, distinguish promised system failure from a test assertion or sentinel, and assert required error, state, and effects. Do not freeze implementation shape.
5. **Implement through current owners.** Follow repository patterns until evidence justifies change. Give each rule, mutable representation, resource, and effect one owner. Avoid speculative abstractions; local duplication may preserve variation, but never duplicate security, financial, compliance, protocol, or domain invariants whose divergence is unsafe.
   - Encode repeated important obligations in types, schemas, tests, boundaries, defaults, or guardrails rather than reviewer memory.
   - At each changed trust boundary, identify who controls the input, the parser or interpreter it reaches, the output context, and the protected effect. Use repository or framework safe APIs and defaults; validate before interpretation or costly allocation, parameterize or encode for the destination, and authorize actor, action, resource, and context at the effect-owning boundary.
   - Keep secrets and protected data out of source, prompts, logs, errors, fixtures, and client-visible configuration. Use approved maintained cryptography; treat changed dependencies, build scripts, privileged configuration, and security-control bypasses as reviewed surfaces.
   - Apply only relevant secure-coding checks. A checklist does not replace an accepted threat model or authorize a new control policy.
6. **Keep dangerous decisions inspectable.** Separate target selection and policy from irreversible effects when this enables dry-run, review, testing, idempotency, or stale-plan protection. Recheck stale target, policy, and safety assumptions at apply time. Preserve authorization, rollback, compensation, and stop controls required by the change contract.
7. **Verify each slice.** Reuse evidence for unaffected claims and run the narrowest meaningful new check first. Prose-only edits normally need document checks; rerun runtime checks for changed claims or executable inputs, suspect evidence, required repository gates, or explicitly fresh verification. Preserve known failures and evidence limits. Continue only from green evidence; otherwise repair or revert before expanding. Add affected integration, contract, static, build, security, and repository checks. Trace material `SEC-*` requirements to executed negative or abuse-path evidence; route broader method and oracle design to `software-verification`. Record execution; planned or skipped checks are not evidence.
8. **Respond to design mismatch.** Apply this check when grounding, implementation, or user feedback exposes an unmet need, consequential workaround, unexpected cost, or limitation, even when the code satisfies the literal ticket cheaply and correctly. For a wrong domain assumption, boundary, public contract, transition state, or safety model, stop expanding the affected slice.
   - For feedback phrased as a solution, recover the observed difficulty, intended task, and success example before selecting another mechanism. Reuse known rationale; distinguish a hypothesis about the user's need from a confirmed need. Prior specification review establishes accepted behavior, not proof of usefulness; new evidence can reopen fit without automatically reopening the whole specification.
   - State the new evidence, its user or operating consequence, and the assumption it challenges. Probe a concrete case where the mechanism works but the outcome fails; when cost is the concern, compare a credible simpler alternative under the same workload and constraints. Friction is a diagnostic signal, not proof that the request or design is wrong.
   - Continue with a suitable approach within the accepted contract and implementation authority. If resolution changes accepted behavior or a mandated design, preserve the current safe state and route the smallest unresolved question to `software-change-specification` or the narrower design owner. Use `decision-facilitation` for consequential or contested tradeoffs, not every workaround. Continue independent work; do not silently substitute a preferred outcome or impose a redesign.
9. **Complete ownership and cleanup.** Remove superseded paths, temporary instrumentation, obsolete tests, dead configuration, and migration scaffolding when their exit condition is satisfied and removal is authorized. Do not leave old and new implementations simultaneously authoritative by accident.
10. **Report the implemented change.** Lead with the delivered behavior. List material files or surfaces changed, evidence executed and its limits, deviations from the original design, remaining uncertainty, and any release, operational, or human decision still required.

Read [references/change-execution.md](references/change-execution.md) only when no accepted specification exists and a compact contract is needed, or when a slice record, deviation record, or completion ledger materially improves execution, handoff, or re-entry.

## Quality gates

- Change stays within outcome and non-goals; every edit advances end-to-end behavior, preservation, evidence, cleanup, or named risk retirement.
- The diff follows ownership and conventions or explains deviation.
- A reviewer can recover the behavioral reason for each material edit without unrelated archaeology.
- Checks observe supported behavior or contracts and trace to an executed environment.
- If completion includes a running system, verify its actual revision, configuration,
  and relevant contract versions through the requested consumer path. Use only
  authorized operational actions; otherwise report the unverified runtime outcome.
- Assess consequence, irreversibility, uncertainty, and novelty before closure.
  Use independent `code-review` when these leave material risk beyond builder
  checks, or the user or repository requires it. Small reversible work with
  adequate evidence can close directly when no review requirement applies.
- When independent review is required, resolve applicable actionable findings and
  obtain focused independent confirmation after material fixes before closure.
- Failure-path checks reject unexpected success and distinguish the promised system failure from test-generated failure.
- Every required behavior branch has an available discriminating signal, or the change stops with the missing information or decision named.
- Changed trust boundaries preserve accepted `SEC-*` requirements, secure defaults, authorization, sensitive-data handling, dependency controls, and explicit exceptions where applicable.
- Temporary paths and controls have owners and exits; one authoritative behavior path remains.

## Reject weak implementation

- Short diffs can still create costly exceptions; avoid unrelated rewrites, broad renames, upgrades, and frameworks. Deliver one end-to-end behavior before horizontal layers.
- Reject pass-through abstractions and hypothetical configurability.
- Do not hide behavior changes or claim success from compilation, one convenient test, or confidence alone.
