# Architecture Improvement Assessment Playbook

## Scope

- Portfolio decision: which structural investments deserve attention first
- Assessment posture: evolutionary / counterview / comparative
- Portfolio reassessment delta: changed evidence, context, scope, horizon, or posture
- Business or engineering goal:
- Architecture subject: module/service/subsystem/platform/codebase/capability/estate
- Portfolio, value stream, dependency region, or other scope boundary:
- Change-history window:
- Included runtime and data dependencies:
- Constraints and ADRs:
- Exclusions and known blind spots:
- Preselected completed design: none; if present with a material knowledge delta, route to architecture retrospective in `engineering-learning`

## Evidence surfaces

Use available sources proportionately:

- version-control hotspots and coordinated changes;
- issue, defect, incident, and support clusters;
- module, package, service, database, and deployment structure;
- runtime graphs, traces, queues, retries, and failure propagation;
- public contracts, events, schemas, and compatibility policy;
- test architecture, feedback duration, flakes, and hard-to-reproduce behavior;
- ownership, on-call, review, release, and cross-team handoffs;
- domain vocabulary and recurring model friction.

## Candidate card

- **Title and recommendation strength:** Strong / Worth exploring / Speculative
- **Evidence:** Files, changes, incidents, runtime behavior, or handoffs
- **Mechanism:** Why the current structure creates recurring cost or risk
- **Target responsibility and seam:** What becomes local and who owns it
- **Interface and behavior:** What callers gain and stop knowing
- **Benefits:** Change locality, leverage, testability, operability, comprehension
- **Migration:** Tracer step, compatibility, coexistence, rollback, cleanup
- **Risks and tradeoffs:** New complexity, coupling, ownership, or platform needs
- **Conflicts:** Standards or ADRs that must be respected or reopened
- **Posture sensitivity:** Whether evolutionary or counterview analysis changes the candidate's rank, and why
- **Unknowns:** Evidence required before implementation

## Ranking rubric

Use qualitative judgments with evidence. Do not sum weak guesses into a precise score.

| Dimension | Low | Medium | High |
| --- | --- | --- | --- |
| Change frequency | Rare | Periodic | Frequent/hotspot |
| Consequence | Local inconvenience | Team/product impact | Customer, data, security, or reliability risk |
| Reach | One caller/team | Several modules/teams | Broad platform or value stream |
| Evidence strength | Hypothesis | Multiple code/history signals | Code plus runtime/incident/ownership evidence |
| Migration risk | Reversible/local | Coordinated | Stateful, public, or cross-organization |
| Option value | Isolated cleanup | Enables adjacent work | Opens several high-value changes |

## Report structure

1. Executive outcome and top recommendation, or evidence-backed no-investment conclusion
2. Scope, constraints, posture, reassessment delta, and evidence used
3. Current architecture views at the declared scope
4. Ranked candidate cards for supported opportunities; none when no investment is justified
5. Posture convergence or disagreement, with dependencies and sequencing when applicable
6. Areas intentionally left unchanged
7. Unknowns and proposed validation
8. Selection question when supported candidates remain unselected
