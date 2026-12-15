---
name: software-system-design
description: Specify an accepted software change or design its user experience, domain rules, modules, services, platform, security, capacity, telemetry or contract evolution. Use when behavior or structure needs definition. Keep proposals distinct from decisions. Route fixed-draft critique to code-review and authorized implementation to scoped-change-implementation.
---

# Design

Recover the user task, accepted decisions, non-goals, constraints and
examples. Work on the requested design only. Keep code, rollout, risk
acceptance and consequential product choices with their authorized owners.
Reuse sufficient decisions. Reopen only the parts contradicted by evidence.

## Choose the work

Before the first substantive decision, open the guide matching the requested
result. Resolve links relative to this file. When a second question arises,
reuse sufficient evidence and open another guide only for the unresolved
part. Recheck the selection when new facts change the task.

- Turn an accepted but ambiguous change into observable behavior and acceptance criteria → [change specification](references/specification/guide.md).
- Settle screens, states, navigation, accessibility or recovery → [interaction design](references/experience/guide.md).
- Resolve identity, lifecycle, terminology or business invariants → [domain modeling](references/domain/guide.md).
- Connect responsibilities, interfaces and state across an end-to-end design → [system design](references/system/guide.md).
- Evaluate one interface, knowledge boundary or module seam → [module design](references/module/guide.md).
- Split or combine services, data authority or deployable units → [service boundaries](references/service/guide.md).
- Design a shared capability, adoption path or self-service platform → [platform capability design](references/platform/guide.md).
- Support consumers and producers upgrading independently → [contract evolution](references/evolution/guide.md).
- Define trust boundaries, threat scenarios, controls or assurance requirements → [security design](references/security/guide.md).
- Size resources or choose overload, queue and admission policies → [capacity engineering](references/capacity/guide.md).
- Decide which signals expose failures or audit operational feedback → [observability design](references/signals/guide.md).

Use the selected guide's evidence and stop conditions. Other skills are
optional. If one is unavailable, identify the missing decision or evidence
and complete the independent work within scope.

## Work to the requested outcome

1. Follow one realistic action through the affected boundaries. Identify the information available where outcomes diverge. If it cannot distinguish required states, expose the missing signal or decision.
2. Compare the current path with the smallest candidate that meets the goal. Show ownership, state and changed interactions in one text view when structure matters. Mark proposed elements explicitly.
3. Challenge the design with a failure, historical record or incompatible caller. Preserve supplied claim identifiers, constraints and evidence obligations. Include an observable example that would reject the wrong design.
4. Return the requested artifact with acceptance conditions, remaining uncertainty and blocked decisions. Continue independent portions. Never certify your own design or silently adopt unresolved meaning.

Use `autonomous-delivery` for transition and exposure plans. If a runnable
experiment is authorized, `scoped-change-implementation` can isolate a
prototype without adopting it as maintained behavior.
