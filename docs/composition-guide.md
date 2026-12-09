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

## Common routes

| Situation | Start here | Add only if needed |
| --- | --- | --- |
| Unsure which customer problem to solve | `product-opportunity-discovery` | `product-opportunity-prioritization` when competing bets need allocation. |
| Understand an unfamiliar service | `software-system-mapping` | `software-risk-assessment` for a concrete risk question; `service-ownership-design` before accepting an operating handover. |
| Accepted change, unclear behavior | `software-change-specification` | `domain-modeling` for disputed rules, `experience-design-specification` for unsettled user interaction, or `specification-review` to challenge a fixed draft. |
| Test a design idea before committing | `disposable-prototyping` | Return the observation to the decision owner; use `scoped-change-implementation` only after maintained behavior is accepted. |
| Unexplained bug or regression | `software-failure-diagnosis` | `scoped-change-implementation` once the cause is supported and repair is authorized; `software-verification` for a consequential claim. |
| Several possible structural improvements | `architecture-improvement-assessment` | `software-system-design` for the selected end-to-end design, or `deep-module-design` for a single seam. |
| Need to deploy a change gradually | `controlled-release-design` | `migration-planning` if obligations must move and the old state must become retireable; `software-contract-evolution` if consumers move at different rates. |
| Need evidence before accepting a change | `code-review` for the diff | `software-verification` to design or execute a discriminating check. Keep the verdict independent when risk warrants it. |
| Production incident or its aftermath | `incident-response-coordination` while active | `incident-learning` after recovery; `agentic-environment-engineering` to trial a reusable repo change from accepted evidence. |

A small task should stop when its evidence answers the question. A larger task
can keep moving on safe, independent work while an accountable owner decides an
unresolved, consequential question. Do not convert a proposed decision into an
accepted contract just to keep the workflow moving.
