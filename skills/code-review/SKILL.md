---
name: code-review
description: Review a working tree, commit, branch, pull request or proposed diff read-only for contract fit, correctness, evidence and maintenance cost. Include generated code, migrations and configuration. Route architecture scenarios to software-risk-assessment and portfolio diagnosis to architecture-improvement-assessment.
---

# Code Review

Find consequential, actionable disagreements between intent and changed behavior.

## Establish scope and independence

- Work read-only. Editing, resolving findings, staging, publishing comments, approving, merging and releasing each require separate authority.
- When the user supplies the entire change inline without a checkout, review that artifact directly. State the evidence limit and avoid searching unrelated directories.
- Identify the requested range and exact base and head when available. Read the complete diff, including generated code, configuration, migrations and tests. Identify omissions and limit the verdict if coverage is incomplete.
- Recover intent, accepted scope, non-goals, assurance requirements, repository instructions and prior evidence. Challenge any substitution of an easier proxy for the requested outcome.
- Exercise fresh judgment with authority to reject. Trace consequential paths and seek evidence or criteria independent of the producer. Repeating producer commands alone cannot establish independence.
- Inspect before asking. Batch independent questions and serialize dependent or sensitive ones. Keep unanswered material questions visible. When challenged, deepen counterexample search without negotiating findings or coaching the author.

## Trace changed behavior

Compare base and candidate under the same conditions. Follow inputs through
decisions, state, dependencies, outputs, effects and cleanup. Inspect enough
surrounding code, history and consumers to test the claim. Stay within the
change. Route broader scenarios to `software-risk-assessment`.

## Select checks from observed behavior

Before judging an affected path, read each matching reference. Recheck after
tracing the path and whenever new evidence changes which conditions apply.
Skip unrelated checks. A reference never expands the task or permissions.

- Existing records, changed defaults, public formats or mixed versions → [contracts](references/shared/contracts.md).
- Overlapping writes, retries, cancellation or interrupted effects → [effects](references/shared/effects.md).
- Growing data, fanout, repeated work or latency concerns → [workload](references/shared/workload.md).
- Changed input handling, identity, sensitive output, privileges, dependencies or security controls → [trust](references/shared/trust.md).
- Failure promises, control claims or checks that could pass despite a defect → [verification](references/shared/verification.md).

## Test both judgments

1. **Contract fit.** Compare behavior with acceptance examples, constraints and supported edge cases. Identify omitted outcomes, accidental changes and nominal compliance that leaves the user's task unsolved.
2. **Engineering integrity.** Check ownership, invariants, error handling, runtime signals and recovery. Trace how the next realistic change would propagate through names, flags, helpers, tests and consumers. Show the cost of duplicated authority, unsafe repeated rules or hidden dependencies. Prefer durable enforcement for recurring obligations.
3. **Evidence.** For each behavioral promise and SEC-* requirement, identify a realistic wrong variant and the observation that rejects it. Check revision, environment and actual execution. Demonstrate an uncovered example before claiming a gap. Use safe read-only checks. Expand or involve `software-verification` only when evidence is inadequate.
4. **Refutation.** Try the smallest triggering input or history. Check upstream guards, downstream recovery and conflicting evidence. Drop unreachable, pre-existing or speculative issues and matters of taste. Separate missing policy from demonstrated defects.

Report both judgments together. Rank findings by consequence, reach,
reversibility and confidence. If none qualify, say so within the inspected
scope. State assumptions, checks and residual risks.

## Calibrate and structure findings

- **Critical:** Credible severe user, data, money, security, compliance, or availability harm; merge or release should stop pending accountable resolution.
- **High:** Material incorrect behavior, contract break, data risk, unsafe failure, or broad realistic regression.
- **Medium:** Bounded defect or structural decision likely to impose meaningful maintenance, reliability, or compatibility cost.
- **Low:** Local issue worth fixing but unlikely to affect important behavior or change economics.
- Lower confidence instead of inflating severity. A high-consequence question without a demonstrated path is residual risk or an evidence gap, not automatically critical.
- Include severity, confidence, tightest file and line, changed behavior or assumption, evidence or counterexample, impact, why current evidence misses it, and the smallest repair direction.
- Separate evidence the reviewer executed from checks merely claimed and not independently run.
