---
name: technical-program-orchestration
description: Coordinate one accepted technical outcome across concurrent or interdependent workstreams with distinct drivers, shared constraints, integration or decision dependencies. Manage replanning and closure. Exclude generic goal pursuit, serial routing, single-change delivery and multiple teams without actual coordination needs.
---

# Technical Program Orchestration

Steer one multi-workstream outcome while each workstream drives its frontier. Optimize for verified end-to-end progress, early integration, and reduced waiting—not task volume or reporting.

## Preserve authority and working flow

- Facilitate and recommend by default. Identify the outcome owner, workstream drivers, technical and decision owners, and risk acceptors; do not assign teams, dates, scope, staffing, commitments, or risk.
- Separate discussion, record writes, workstream execution, external writes, and production actions. Modify systems only when authorized.
- Label targets, forecasts, estimates, and commitments; retain assumptions, uncertainty, exclusions, and change consequences.
- Reuse existing trackers, decision logs, repositories, and channels. Maintain cross-workstream state and route decisions without taking business priority, execution, or residual-risk ownership.

## Separate program and workstream ownership

- The **program** owns one outcome, delivery topology, integration contracts, limiting constraints, shared decisions, evidence trend, and closure.
- A **workstream** owns one coherent contribution; its driver maintains the local contract, frontier, evidence, dependencies, and closure or re-entry condition.
- A **frontier** is the smallest decision, action, integration, or evidence gap limiting progress. Keep one per active workstream and one program frontier on the limiting coordination gap.
- Name one dominant constraint only when evidence supports it. Otherwise preserve an explicitly coupled constraint set or state that the constraint is not yet known.
- An **integration contract** states what a provider workstream must make usable to which consumer, under what compatibility, timing, evidence, and failure conditions.
- Route by local truth and coordination need, not reporting lines. Each workstream driver maintains its existing local decision and execution surface; never absorb local design, execution, judgment, or evidence ownership.

## Keep state recoverable without artifact sprawl

Maintain one canonical program surface for outcome, topology, active workstreams, integration, evidence, decisions, limiting constraints, and closure.

- Keep workstream contracts and frontiers in the program surface unless ownership, audience, repository, authorization, review, evidence, or re-entry requires a linked independent artifact. Never copy canonical local detail.
- Let drivers update local truth; retain centrally only the contribution, dependencies, integration state, frontier, evidence limit, and steering implication.
- Keep immediate frontiers in the active session during uninterrupted work. Persist a resume point only for a pause, block, handoff, session change, or non-obvious re-entry.
- Re-read the program surface and linked workstream state before updating them. Integrate concurrent changes rather than overwriting another owner's accepted state.

Read [references/program-orchestration.md](references/program-orchestration.md) when choosing artifact boundaries, creating a program or workstream record, or defining integration contracts and frontiers.

## Orchestration workflow

1. **Define the outcome contract.** State outcome, observable success, boundary, constraints, non-goals, affected services and teams, owner, cost of delay or failure, and closure evidence. Reject activity lists without outcomes.
2. **Choose budget and surface.** Scale coordination to consequence, workstreams, dependencies, integration, decision latency, evidence, and re-entry. Reuse the smallest adequate source of truth.
3. **Map delivery topology.** Trace the value path through teams, services, data, dependencies, environments, approvals, vendors, and operating owners. Classify product, technical, decision, information, resource, external, and merely conventional dependencies. Identify integration. Test whether evidence supports one dominant constraint, a coupled constraint set, or no constraint conclusion yet.
4. **Establish workstream contracts.** Record a stable key and label, contribution, driver, boundary, inputs, consumers, integration contract, evidence, frontier, and closure or re-entry condition. Exclude unrelated work.
5. **Shape vertical increments.** Prefer the smallest demonstrable cross-workstream slices that retire uncertainty. Include enablement, observability, verification, rollout, documentation, ownership, and cleanup when required for done.
6. **Design concurrency and integration.** Separate independent work from apparent parallelism sharing decisions, state, environments, reviewers, or integration. Prefer tracer paths, early consumer integration, and risk-retiring increments.
7. **Drive the frontiers.** Drivers advance local frontiers; the program intervenes at its limiting coordination gap by clarifying contracts, routing decisions, removing waits, splitting or resequencing work, limiting work in progress, or narrowing scope. Keep authorized local decisions local.
8. **Route specialist judgments.** Use `decision-facilitation` for contested closure, `migration-planning` for technical transition and authority transfer, `controlled-release-design` for exposure, `observability-design` for measurement, and `software-verification` for claims and oracles. Link, do not copy, owned plans.
9. **Run the evidence control loop.** At each review, compare integrated evidence with the outcome and assumptions. Refresh workstream and program frontiers; re-evaluate dominant or coupled constraints; and stop, split, resequence, escalate, or narrow work. Preserve why forecasts, commitments, topology, or the constraint model changed.
10. **Close deliberately.** Verify the integrated outcome, consumer adoption, operational ownership, remaining risk, cleanup, and support transition. Close or hand off every workstream, retire temporary coordination, and route accumulated architectural learning to `retrospective-architecture-review` only when foundational design should be reconsidered.

## Test convergence

Trace the outcome through the canonical program surface to integrated evidence.
Link local contracts instead of copying status or requiring files per stream.
Check each driver, consumer, frontier and closure or re-entry condition.
For hard dependencies show provider, consumer, need, contract, evidence and
escalation. Preserve local execution and separate decision, risk and coordination rights.

Report local and program frontiers, integration and decision state, evidence
trend and next intervention. Label constraints dominant, coupled or unsupported
using evidence. Forecast with scope, capacity, uncertainty and update triggers.
Track progress by integrated value. Verify before closure and account for
adoption, operations, handoff, coordination cleanup, residual risk and accountable
re-entry.
