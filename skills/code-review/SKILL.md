---
name: code-review
description: Review a diff, pull request or fixed specification, assess handover or latent risks, design service ownership models or verify claims with discriminating evidence. Stay read-only for reviews. Require separate authority for mutating checks. Route software design to software-system-design and implementation to scoped-change-implementation.
---

# Code Review

## Choose the judgment

Keep reviews read-only. Inspect only the supplied scope. Require separate
authority for any state-changing verification. Preserve independence and
report evidence limits. Never approve release or accept risk on the owner's behalf.

When the requested result matches a row below, open its guide before investigation.
Use that procedure and its output criteria. The rest of this file applies to
diffs. A draft mentioned as the contract for a diff needs no separate review.

- Challenge a fixed draft, acceptance criteria or change specification → [specification review](references/spec/guide.md).
- Design or execute a check of a stated claim, or judge evidence sufficiency → [verification](references/evidence/guide.md).
- Assess a risk scenario or search for latent risks without a diff → [risk assessment](references/risk/guide.md).
- Design a service ownership model or assess whether a team can accept operational responsibility → [operational readiness](references/handover/guide.md).

For a diff, continue below. When the complete change is supplied inline and
no repository inspection is requested, use only that evidence and the skill
references. Skip repository discovery, Git commands and directory scans.

## Establish scope and independence

- Work read-only. Editing, resolving findings, staging, publishing comments, approving, merging and releasing each require separate authority.
- Identify the requested range and exact base and head when available. Read the complete diff, including generated code, configuration, migrations and tests. Identify omissions and limit the verdict if coverage is incomplete.
- Recover intent, accepted scope, non-goals, assurance requirements, repository instructions and prior evidence. Challenge any substitution of an easier proxy for the requested outcome.
- Exercise fresh judgment with authority to reject. Trace consequential paths and seek evidence or criteria independent of the producer. Repeating producer commands alone cannot establish independence.
- Inspect before asking. Batch independent questions and serialize dependent or sensitive ones. Keep unanswered material questions visible. When challenged, deepen counterexample search without negotiating findings or coaching the author.

## Trace changed behavior

Compare base and candidate under the same conditions. When a filter or guard
changes, check both directions even after finding one regression. Evaluate
the old and new condition on values accepted only before and only after.
Trace each reachable difference to its public effect and report both when
material. If a direction is impossible, use the invariant that rules it out.

Follow inputs through decisions, state, dependencies, outputs, effects and cleanup. Inspect enough
surrounding code, history and consumers to test the claim. Stay within the
change. Route broader scenarios to [risk assessment](references/risk/guide.md).

## Select checks from observed behavior

Before judging an affected path, read each matching reference. Recheck after
tracing the path and whenever new evidence changes which conditions apply.
Skip unrelated checks. A reference never expands the task or permissions.

- Existing records, absence versus explicit values, changed defaults, public formats or mixed versions → [contracts](references/shared/contracts.md).
- Overlapping writes, retries, cancellation or interrupted effects → [effects](references/shared/effects.md).
- Growing data, fanout, repeated work or latency concerns → [workload](references/shared/workload.md).
- Changed input handling, identity, sensitive output, privileges, dependencies or security controls → [trust](references/shared/trust.md).
- Failure promises, control claims or checks that could pass despite a defect → [verification](references/shared/verification.md).

## Test both judgments

1. **Contract fit.** Compare behavior with acceptance examples, constraints and supported edge cases. Identify omitted outcomes, accidental changes and nominal compliance that leaves the user's task unsolved.
2. **Engineering integrity.** Check ownership, invariants, error handling, runtime signals and recovery. Trace how the next realistic change would propagate through names, flags, helpers, tests and consumers. Show the cost of duplicated authority, unsafe repeated rules or hidden dependencies. Prefer durable enforcement for recurring obligations.
3. **Evidence.** For each behavioral promise and SEC-* requirement, identify a realistic wrong variant and the observation that rejects it. Check revision, environment and actual execution. Demonstrate an uncovered example before claiming a gap. Use safe read-only checks. Expand or involve [verification](references/evidence/guide.md) only when evidence is inadequate.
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
