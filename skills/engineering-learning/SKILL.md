---
name: engineering-learning
description: Learn from incidents, near misses or recurring operational surprises, revisit architecture decisions, improve agent workflows or coach technical judgment. Use for retrospectives, repeated friction, practice and agent setup. Route active incidents to incident-response-coordination and immediate causal investigations to software-failure-diagnosis.
---

# Learn

Identify whose future behavior should change, the observed surprise and the
available evidence. Keep discussion read-only. Require authorization for
persistent repository changes, external communication and personal records.
Protect sensitive evidence. If recovery is still active, prioritize stabilization.

## Choose the work

Before the first substantive decision, open the guide matching the requested
result. Resolve links relative to this file. When a second question arises,
reuse sufficient evidence and open another guide only for the unresolved
part. Recheck the selection when new facts change the task.

- Reconstruct a recovered incident, near miss or recurring operational surprise → [incident learning](references/incident/guide.md).
- Reopen a completed design in light of later evidence → [architecture retrospective](references/retrospective/guide.md).
- Bootstrap agent workflows or correct repeated repository friction → [agent environment](references/environment/guide.md).
- Explain a concept or help a person develop judgment through practice → [technical coaching](references/coaching/guide.md).

Use the selected guide's evidence and stop conditions. Other skills are
optional. If one is unavailable, identify the missing decision or evidence
and complete the independent work within scope.

## Work to the requested outcome

For a direct explanation, follow the coaching guide and stop after answering.
A transfer check is optional. For an environment bootstrap use its setup
criteria directly. Apply the steps below only when learning from an episode.

1. Reconstruct what was knowable at the time. Separate observations, expectations, constraints and hindsight. Ask for missing context only where it changes the interpretation.
2. Test the proposed explanation against an alternative. Avoid inferring individual fault from the outcome.
3. Select the smallest useful correction, experiment or practice step. Identify who owns it and how to observe whether it helps. Preserve accepted behavior until revision is authorized.
4. Test transfer on a different task or state that improvement remains unverified. For persistent agent guidance, check a contrasting case for overreach. Keep proposals separate from executed changes.

Route an immediate product fix to `scoped-change-implementation`. An
accepted lesson alone confers no authority to change production behavior.
