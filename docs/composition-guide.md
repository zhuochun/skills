# Combine skills when one is not enough

Start with the skill that owns the immediate result. Add a second only when it
answers a separate question or produces evidence the next action depends on.
Use the [catalog](catalog.md) to find an owner and [skill boundaries](skill-boundaries.md)
to distinguish similar requests.

## Ways to work together

- **One skill:** a ready, bounded change can start with `scoped-change-implementation`
  and use the repository's existing checks.
- **Parallel lenses:** ask for separate capacity and ownership judgments about
  the same service when neither depends on the other. Compare the findings; one
  agent applying two lenses is not independent review.
- **Dependent handoff:** pass the accepted decision, supporting evidence, and
  unresolved limits, not the entire prior transcript. Reuse sufficient evidence.
- **One executor:** for an authorized change, `autonomous-delivery` can carry
  the work to completion and bring in specialists as needed. It doesn't take
  over their judgments or approve its own release.

## Examples

**Inherited service.** Ask `software-system-mapping` for a feature inventory
and a representative journey. Give `code-review` the map and unresolved
questions for a handover assessment. Investigate quiet but consequential
paths. The same reviewer can assess risk and ownership, but those judgments
are not independent of one another.

**Ambiguous change.** Use `software-system-design` to settle behavior. Open
the interaction guide only for unresolved user choices. Ask `code-review`
to challenge the fixed draft independently. Pass accepted claims and
remaining limits to `scoped-change-implementation`.

**Regression.** Use `software-failure-diagnosis` to identify a distinguishing
observation. If the repair is already authorized, transfer the cause,
counterevidence and regression check to `scoped-change-implementation`.
Stop after diagnosis for an explanation-only request.

**Delivery.** Use `autonomous-delivery` to keep one accountable executor.
An exposure plan controls who sees a change. A migration plan also needs
evidence that every supported obligation has moved before retirement.

Stop when the requested result is supported. If a necessary decision or
permission is missing, name it and continue only the independent work.
