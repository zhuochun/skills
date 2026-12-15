---
name: autonomous-delivery
description: Integrate an authorized outcome, coordinate dependent workstreams, plan a migration or design controlled rollout. Use for ownership of completion, cross-team dependencies, cutover, exposure and retirement. For one bounded edit use scoped-change-implementation. Keep proposal, execution and release authority distinct. Live stabilization belongs to incident-response-coordination.
---

# Deliver

Identify the requested result, accountable owners, accepted obligations and
actual authority. Planning and coordination alone authorize no mutations.
Reuse current approvals within scope. Require explicit authority before
publication, external commitments, production actions or irreversible steps.

## Choose the work

Before the first substantive decision, open the guide matching the requested
result. Resolve links relative to this file. When a second question arises,
reuse sufficient evidence and open another guide only for the unresolved
part. Recheck the selection when new facts change the task.

- Integrate one authorized outcome through implementation, checks and cleanup → [delivery execution](references/delivery/guide.md).
- Coordinate interdependent workstreams, milestones or cross-team commitments → [program coordination](references/program/guide.md).
- Plan staged exposure, promotion, abort or removal of flags → [controlled release](references/exposure/guide.md).
- Move obligations between old and new states and determine retirement readiness → [migration planning](references/migration/guide.md).

Use the selected guide's evidence and stop conditions. Other skills are
optional. If one is unavailable, identify the missing decision or evidence
and complete the independent work within scope.

## Work to the requested outcome

1. Identify the next blocking dependency and the smallest independently useful work. Maintain one executor per change. Preserve unrelated state.
2. Use accepted contracts and current evidence. Stop the affected action for consequential missing meaning, access, risk ownership or recovery authority. Continue safe independent work.
3. Check integration through the consumer path, including intermediate states and recovery. For migrations separate code rollback from restoring data. For rollout distinguish deployment from exposure.
4. Report what was proposed, executed, verified and still pending. Identify the evidence and owner for the next transition. A successful build cannot establish deployment or grant release approval.

Use `code-review` for independent challenge and `software-failure-diagnosis`
for an unexplained regression. Neither a handoff nor a plan proves completion.
