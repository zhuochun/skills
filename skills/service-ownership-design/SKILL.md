---
name: service-ownership-design
description: Assess whether a team can sustainably own a production service through delivery, operation, support and retirement. Use for handover, on-call changes, fewer handoffs or expanded responsibility. Exclude headcount justification, work dumping and unsafe consolidation of regulated or high-risk duties.
---

# Service Ownership Design

Evaluate the operating system around ownership. Responsibility fails when authority, platform support, feedback, capacity, or specialist stewardship does not move with it.

## Preserve organizational safety

- Assess by default; do not transfer ownership, paging, access, or approval authority without authorization.
- Include builders, operators, support, security, compliance, data, platform, product, and downstream owners proportionately.
- Preserve independent review and separation of duties where safety, regulation, fraud risk, or conflicts of interest require them.
- Treat staffing health and interrupt load as system constraints, not individual commitment problems.

## Handover due diligence

For a bounded transfer question, use the steps below that affect that decision.
Return the relevant readiness findings and conditions directly. Expand to the
full model comparison only when the operating model is open.

1. Reuse available feature, risk, incident, and support evidence or inspect
   the affected duties directly. Identify rare obligations, manual interventions,
   and dependencies on departing people.
2. Rank questions by what becomes difficult to recover after departure.
   Track operational severity separately. Tie each question to evidence,
   a person or team, and the decision their answer changes.
3. Identify what the receiving team needs to obtain or demonstrate. Check
   access, alert routing, authority, and recovery against an actual duty.
   Distinguish reported practice from demonstrated capability. Request a
   walkthrough or evidence where needed. Keep credentials out of the record.
4. Recommend transfer conditions by duty. Identify blockers, temporary cover,
   escalation, exit evidence, and work that can wait with an owner and revisit
   trigger. Mark missing owners and unresolved authority. Leave acceptance
   with the accountable parties. Stop when they can act or the blocker is clear.

## Readiness workflow

1. **Define the service promise and lifecycle.** State customers, critical workflows, service boundary, authoritative data, dependencies, lifecycle stage, and what useful operation means.
2. **Trace ownership.** Follow design through retirement across code, test, release, configuration, infrastructure, observability, paging, support, security, capacity, cost, and dependencies. Record waits and translations.
3. **Find responsibility-authority gaps.** Identify where a team is accountable without access, decision rights, budget, tooling, context, or control—and where authority exists without consequences or feedback.
4. **Assess cognitive and interrupt load.** Consider complexity, technologies, dependencies, novelty, pager and support demand, roadmap load, and concurrent ownership. Team size proves nothing alone.
5. **Assess enabling conditions.** Check deployment safety, test feedback, observability, service metadata, runbooks, incident support, production defaults, self-service infrastructure, specialist access, escalation, and learning loops.
6. **Design specialist interaction.** Choose where expertise should be embedded, offered as enabling help, provided as a platform capability, retained as an independent control, or shared during an explicit transition.
7. **Choose a model.** Compare full-cycle, shared, platform-supported, specialist-operated, or transitional ownership against flow, risk, load, maturity, and capability. Avoid universal rankings.
8. **Plan transition.** Transfer knowledge, access, authority, alerts, dashboards, runbooks, backlogs, capacity, dependencies, and escalation. Shadow and graduate duty before removing old paths.
9. **Verify sustainability.** Define evidence for delivery flow, incident outcomes, handoffs, pager burden, service health, ownership routing, and improvement work. Add retreat or support triggers.

Read [references/service-ownership-readiness.md](references/service-ownership-readiness.md) when assessing pager sustainability or handoff, or when a durable readiness assessment or transition record is needed.

## Test readiness before transfer

Trace one service promise through build and operation. For competing models
compare responsibility, authority, capability, feedback and handoffs in one
self-contained text view. Mark transfer stages, retained controls and unresolved
owners. Shared ownership needs decision rights, escalation and a primary responder.

For full assessments ground load and readiness in cognitive demand and interrupts.
Name decision owners. Secure platform and specialist support before expanding
duties. Retain specialist capacity while its work remains.
Require learning before on-call. Keep duties within capacity. Identify coupling
that reassignment leaves intact. Recommend stages with coexistence, support,
verification, sustainability signals and retreat conditions.
