---
name: software-system-mapping
description: Map a system, trace a feature, investigate customer problems or synthesize research across sources. Use for onboarding, handover inventories, current behavior and opportunity discovery. Separate observed facts from hypotheses. Leave risk judgments to code-review, unexplained failures to software-failure-diagnosis and choice among alternatives to decision-facilitation.
---

# Understand

Identify what the reader needs to do next and what evidence can support it.
Stay read-only unless the user requests an artifact. Respect the allowed source
boundary. If sources disagree, preserve both accounts until evidence resolves them.

## Choose the work

If one file, owner, command, symbol, test or call path answers the question,
perform only that lookup and stop. Skip the guides and broader mapping steps.

Before the first substantive decision, open the guide matching the requested
result. Resolve links relative to this file. When a second question arises,
reuse sufficient evidence and open another guide only for the unresolved
part. Recheck the selection when new facts change the task.

- Trace a request, feature inventory, dependency or inherited service → [system map](references/mapping/guide.md).
- Reconcile claims across papers, talks, reports or supplied sources → [research synthesis](references/research/guide.md).
- Investigate customer pain, demand or an untested opportunity before selecting a solution → [product discovery](references/discovery/guide.md).

Use the selected guide's evidence and stop conditions. Other skills are
optional. If one is unavailable, identify the missing decision or evidence
and complete the independent work within scope.

## Work to the requested outcome

1. Sample the available scope before following the most familiar path. Identify omissions that could reverse the answer.
2. Trace a representative example to its observable result. For a repository, include concrete files, state owners and consumers. For research, connect each material claim to the underlying evidence and limitations.
3. Seek an exception, competing explanation or neglected population. Distinguish an infrequent path from an obsolete one.
4. Return the smallest useful map or synthesis. Mark confirmed facts, inferences and gaps. Give the next discriminating check where evidence runs out.

A feature inventory cannot certify handover readiness. Pass that question to
`code-review`. Keep research findings separate from decisions to invest.
