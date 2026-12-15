---
name: scoped-change-implementation
description: Implement one authorized change, repair a confirmed cause, refactor without changing behavior or build an explicitly disposable prototype. Keep production and experimental work separate. Diagnose unexplained symptoms with software-failure-diagnosis first. Leave unresolved product meaning to software-system-design and independent evaluation to code-review.
---

# Scoped Change Implementation

Choose one execution mode. Confirm edit authority first. For the following
requests open the linked guide before inspecting implementation options and
follow its workflow and stop conditions instead of the maintained change steps.

- Improve structure while keeping observable behavior fixed → [refactoring](references/refactor/guide.md).
- Build an isolated throwaway experiment to answer a question → [disposable prototype](references/prototype/guide.md).

Keep prototypes isolated and disposable. Do not promote one without separate
authorization. Refactoring preserves supported behavior. For a mixed change
keep one primary executor and use only the relevant preservation checks.
For a bounded behavior change or known repair, continue below.

## Establish the authorized change

- Confirm authorization before editing. Discussion, planning, assessment, diagnosis or review alone is read-only. An explicit skill invocation does not grant edit authority.
- Own one bounded implementation. Diagnose unexplained symptoms through `software-failure-diagnosis` first.
- Inspect local instructions, existing work, tests, supplied decisions and user examples. Preserve unrelated work, non-goals, CHG-* and SEC-* keys, labels and open decisions.
- Recover the user's task separately from the requested mechanism. State the observable difference, preserved behavior and consequential assumptions. Ask only when missing intent can change implementation or acceptance.
- Keep routine choices moving. Obtain explicit authority and safeguards before external writes, production experiments, releases, destructive actions or irreversible migrations.

## Trace one slice

Follow one user or caller action through inputs, decisions, state, consumers,
effects and outcome. Find the smallest boundary where the requested difference
can be observed. Identify the signal that distinguishes outcomes that must
differ. If inputs cannot distinguish them, stop that part and name the missing
signal. Never guess or weaken an invariant.

Preserve accepted behavior. Route unresolved product, compatibility, data or
recovery decisions to change specification in `software-system-design` and missing security
policy to security design in `software-system-design`. Continue independent authorized work.

## Select checks from observed behavior

Before implementing an affected path, read each matching reference. Recheck after
tracing the path and whenever new evidence changes which conditions apply.
Skip unrelated checks. A reference never expands the task or permissions.

- Existing records, changed defaults, public formats or mixed versions → [contracts](references/shared/contracts.md).
- Overlapping writes, retries, cancellation or interrupted effects → [effects](references/shared/effects.md).
- Growing data, fanout, repeated work or latency concerns → [workload](references/shared/workload.md).
- Changed input handling, identity, sensitive output, privileges, dependencies or security controls → [trust](references/shared/trust.md).
- Failure promises, control claims or checks that could pass despite a defect → [verification](references/shared/verification.md).

## Implement and verify

1. Choose the simplest solution that fits the actual workload and accepted constraints. Use existing owners for rules, state and effects. Encode important recurring obligations in types, boundaries or tests. Avoid parallel sources of authority.
2. Select a check that would fail for a plausible wrong implementation. Prefer a deterministic failing test when practical. For failure cases reject unexpected success and check the promised error, final state and effects.
3. Implement through existing repository conventions. Preserve authorization, preview, version guards, recovery and stop controls. Keep secrets out of code and output.
4. Run the narrow check, then affected integration, build, static and required repository checks. For material SEC-* requirements execute a corresponding negative or abuse case, or mark that claim unverified and identify the blocker. Reuse evidence only while its subject and conditions match. Repair or safely revert your failing slice before expanding. Route unresolved assurance methods to verification in `code-review`.
5. If evidence or feedback reveals an unmet need, workaround or unexpected cost, pause affected expansion and investigate. Show where the implementation can pass while the user's task fails. Compare simpler alternatives under identical constraints. Reopen only the contradicted decision. Preserve accepted semantics pending authorized revision. Use `decision-facilitation` for contested tradeoffs.
6. Remove temporary instrumentation and superseded paths when authorized and their exit conditions hold. Account for material edits and deviations.

Read [references/change-execution.md](references/change-execution.md) only when no accepted specification exists and a compact contract is needed, or when a slice record, deviation record, or completion ledger materially improves execution, handoff, or re-entry.

## Close against the outcome

Report behavior, executed checks, skipped checks, remaining uncertainty and
owner decisions. For running outcomes confirm the actual revision, configuration
and contracts through the consumer path or state the limit. Obtain independent
`code-review` when requested, mandated or material risk remains due to novelty,
uncertainty, consequence or irreversibility. Resolve actionable findings and
obtain independent confirmation of material fixes. Local proof grants no release authority.
