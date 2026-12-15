# Retrospective architecture review

Use this reference to reconsider one selected completed design after a material knowledge delta, without turning the reasoning into a user-maintained handoff artifact. For a broad search and ranking of architecture opportunities, use architecture prioritization in `decision-facilitation` instead.

Use these prompts proportionately to system lifetime, consequence, and available evidence; they are not universal thresholds.

## Pressure diagnosis

Treat incidents and ordinary workarounds as model-revision evidence; do not blame local adaptations or delete them as mere mess.

| Observed pressure | Essential, accidental, or mixed | Evidence | What would improve if removed? | What would remain? |
| --- | --- | --- | --- | --- |

Examples of useful signals include repeated cross-cutting changes, recurring exceptions, concepts that change at different rates but share one boundary, tacit operational workarounds, overloaded names, duplicate representations, obsolete compatibility, slow feedback, and ownership that exists only in people's memory.

## Learning and commitment ledger

Do not copy every historical detail. Record only facts that can change the target, route, or proof burden.

| Learned outcome, invariant, or behavior | Declared, tested, observed, inferred, or disputed | Evidence and confidence | Current carrier | Target disposition: preserve, retire by decision, or unresolved | Decision owner |
| --- | --- | --- | --- | --- | --- |

Use the ledger to separate durable commitments from inherited implementation choices. Current modules, names, representations, and control flow may change; contractual behavior, user expectations, failure semantics, and support policy require evidence and authority. If sources disagree, preserve the contradiction and identify the smallest probe or decision that resolves it.

Treat code as removable only when no required contract, real consumer, runtime discovery path, supported operational use, or unresolved support-policy question depends on it. Tests alone prove neither that code is live nor that it is dead.

## Candidate comparison

Compare the current or minimally consolidated design with materially different candidates when the decision warrants it.

When an optional mechanism has continuing cost but no demonstrated outcome contribution, include a credible disabled, quarantined, or removed candidate. This is a comparison obligation, not a presumption that deletion is safe.

| Candidate | Learning encoded | Commitments preserved or changed | Meaning and change locality | Failure and operating consequences | Reversibility and migration | Debt left behind |
| --- | --- | --- | --- | --- | --- | --- |

Reject an option eliminated by a hard constraint before weighting preferences. Name the evidence that would change the comparison.

## Route comparison

| Route | Use when | Required reasoning | Typical follow-up |
| --- | --- | --- | --- |
| **Retain** | The current structure remains justified, evidence is too weak, remaining lifetime is short, or redesign would not repay its migration and proof cost | State what learning is already encoded, what friction remains, and what signal would trigger reconsideration | No design project; optionally add a focused test, rationale, or operational probe |
| **Quarantine** | Disorder contains valuable or poorly understood behavior and full consolidation is currently too risky or expensive | Define the stable boundary, ownership, allowed leakage, evidence to collect, and exit trigger | module design in `software-system-design` for the boundary; verification in `code-review` for characterization when needed |
| **Prune** | Ownership, model, interfaces, state, and flow substantially converge with the learned target | Demonstrate which concepts, paths, layers, or compatibility obligations are obsolete and which protections remain | Scoped implementation with proportionate repository verification |
| **Reshape** | The learned model agrees on outcomes but bounded ownership, interfaces, state, or flow differ | Identify stable seams, incremental slices, compatibility, temporary complexity, and retirement | domain modeling in `software-system-design`, module design in `software-system-design`, or service boundaries in `software-system-design`; add migration planning in `autonomous-delivery` when an accepted replacement requires material technical movement, controlled transition states, authority transfer, retireability, and retirement |
| **Rebuild** | The foundational model differs, adaptation would preserve excessive accidental complexity, and durable commitments can judge a replacement | Compare replacement economics, externalized commitments, equivalence limits, dual-system cost, cutover, and rollback or fail-forward | Fresh risk assessment in `code-review`, `decision-facilitation` where closure is contested, migration planning in `autonomous-delivery`, and verification in `code-review`; add controlled release in `autonomous-delivery` when exposure must be governed |

Local exceptions may be reported without changing the primary route. A clean diagram is not evidence for rebuild.

## Consequence routing

Stronger independent challenge and verification are normally warranted for public-contract or support-policy change, durable-data migration, cross-service coordination, security or financial effect, large blast radius, irreversible behavior, or material operating-model change.

Route gaps by their actual type:

- domain meaning or invariant gap → domain modeling in `software-system-design`;
- module ownership, interface, or state gap → module design in `software-system-design`;
- deployable, data, failure, or team boundary gap → service boundaries in `software-system-design`;
- systemic quality or assumption risk → risk assessment in `code-review`;
- contested alternative or risk acceptance → `decision-facilitation`;
- accepted replacement-state movement, authority transfer, cutover, retreat, retireability, or retirement → migration planning in `autonomous-delivery`;
- feature exposure, cohorts, promotion, or kill controls → controlled release in `autonomous-delivery`;
- missing prospective telemetry contract → observability design in `software-system-design`;
- missing claim, oracle, or evidence portfolio → verification in `code-review`.

## Report format

1. **Selected review unit, scale, route, confidence, and decisive uncertainty**
2. **Knowledge delta, pressure diagnosis, and why retrospective reconsideration is justified**
3. **Learned commitments and contradictions**
4. **Candidate designs and current-design baseline**
5. **Convergence, divergence, and structural learning to encode**
6. **Route economics, reversibility, and proof burden**
7. **Support-policy and accountable human decisions**
8. **Selected follow-up skills and stop conditions**

Measure structural reduction using concepts, owners, interfaces, states, branches, representations, modules, and test seams. Treat line-count reduction as secondary evidence.
