---
name: incident-learning
description: Facilitate postmortems and debriefs after incidents, near misses or recurring operational surprises. Reconstruct local reasoning, successful adaptations and interacting control gaps. Assess follow-up actions for durable risk reduction. Leave live stabilization to incident-response-coordination.
---

# Incident Learning

Reconstruct system and organizational behavior from what was knowable at the time. Produce a richer operating model and durable follow-through, not a morality story.

## Protect participants and evidence

- Clarify confidentiality, legal, regulatory, and reporting constraints before broad sharing.
- Preserve original logs, timelines, chat, tickets, dashboards, traces, and decisions; separate observation from inference.
- Avoid assigning misconduct, disciplinary consequences, or legal liability. Escalate those questions to the responsible process.
- Recognize that psychological risk is uneven across role, seniority, identity, employment status, and geography.

## Facilitation workflow

1. **Frame the review.** State the event, impact, review purpose, participants, evidence window, and known limitations. Separate restoration status from learning status.
2. **Build an evidence timeline.** Record observable events, alerts, changes, communications, decisions, and recovery. Preserve conflicting accounts until reconciled.
3. **Recover perspectives.** Ask what participants saw, expected, knew, attempted, communicated, and used as cues. Explain local rationality before judging outcomes.
4. **Identify critical junctures.** Examine where information, authority, time, tooling, or coordination could have changed the path. Avoid a single linear cause chain.
5. **Locate surprise and representation gaps.** Compare the system model responders relied on with what later evidence showed. Include dashboards that stayed green, hidden dependencies, stale runbooks, and misleading ownership.
6. **Study what went right.** Identify expertise, redundancy, improvisation, escalation, tooling, or slack that kept the outcome from becoming worse. Preserve that capacity deliberately.
7. **Examine systemic conditions.** Look for drift, competing goals, normal workarounds, latent conditions, protective controls that became failure paths, and organizational handoffs.
8. **Separate learning from remediation.** Generate multiple intervention options only after the account is sufficiently rich. Consider effectiveness, new complexity, ownership, and verification.
9. **Create branching follow-through.** Classify gaps, then route feedback, signal, verification, design, capacity, release, ownership, and decision work to their owners; route accumulated foundational mismatch to `retrospective-architecture-review`. Use local remedies when sufficient. Assign owners and review dates.

Read [references/incident-learning-record.md](references/incident-learning-record.md) only when facilitating a multi-participant review, reconstructing a detailed timeline, selecting follow-up by learned gap, or recording durable follow-through.

## Challenge the explanation

Separate facts, recollections and analysis. Name missing perspectives.
For multi-component divergence compare expected and observed paths, controls
and owners in one self-contained text view. Preserve evidence status, surprises
and successful adaptations. Test alternatives using information and authority
available then. Trace conditions beyond the triggering action.

For each proposed control identify who verifies risk reduction and why a narrower
response falls short. Justify attention and coordination costs even for alarms
and checklists. Judge follow-up by effect, regardless of action count.
