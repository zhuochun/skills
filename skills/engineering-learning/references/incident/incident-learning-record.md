# Incident Learning Record

## Review frame

- Incident or near miss:
- Customer/business impact:
- Detection, response, and recovery window:
- Review purpose and audience:
- Facilitator and note-taker:
- Evidence available and missing:
- Confidentiality or reporting constraints:

## Evidence timeline

| Time | Observable event | Representation/source | Participant interpretation | Action/result | Confidence |
| --- | --- | --- | --- | --- | --- |

Keep uncertain ordering visible. Link primary artifacts where policy permits.

## Perspective prompts

Choose questions by purpose and governing constraints. Use open questions to recover the participant's model and local reasoning; use direct or closed questions when a known material gap, governing process, or adversarial risk requires a boundary. Revisit a sensitive earlier detail only when it serves the current review and recall, confidentiality, power, and participant risk have been checked.

- What did you think was happening?
- What cues or representations supported that view?
- What were you trying to protect or accomplish?
- Which options appeared available, unsafe, or unauthorized?
- What did you do next, and what result did you expect?
- When did your model change?
- What made escalation or help-seeking easier or harder?

## Learning surfaces

### Surprise and model gaps

- Expected behavior:
- Observed behavior:
- Misleading or missing representation:
- Hidden dependency or assumption:

### Conditions and drift

- Normal adaptations or workarounds:
- Goal conflicts and delivery pressure:
- Latent conditions activated by this event:
- Protective control that amplified or obscured failure:
- Ownership, authority, or handoff gap:

### What prevented a worse outcome

- Expertise or local knowledge:
- Slack, redundancy, or isolation:
- Effective tool, procedure, or communication:
- Improvisation worth making repeatable:

## Improvement portfolio

| Finding | Intervention options | Selected change | Expected risk reduction | Verification signal | Owner/date |
| --- | --- | --- | --- | --- | --- |

Balance quick containment, deeper prevention, detection, recovery, and preservation of successful capacity. Record rejected interventions and their tradeoffs.

## Route by learned gap

| Learned gap | Smallest likely route |
| --- | --- |
| Detection, diagnosis, paging, or ownership routing | Audit mode of observability design in `software-system-design` |
| Missing or misleading signal contract | Design mode of observability design in `software-system-design` |
| Escaped invariant, behavior, or evidence layer | verification in `code-review` strategy and execution modes |
| Ambiguous business meaning or policy | domain modeling in `software-system-design` |
| Local interface, state, seam, or change-locality problem | module design in `software-system-design` or architecture prioritization in `decision-facilitation` |
| Deployable, data, failure, or ownership boundary | service boundaries in `software-system-design` or risk assessment in `code-review` |
| Queueing, overload, retry, headroom, or recovery capacity | capacity engineering in `software-system-design` |
| Exposure assignment, staged rollout, flags, canaries, or kill controls | controlled release in `autonomous-delivery` |
| Technical movement, controlled transition states, authority transfer, cutover, retreat, retireability, or retirement | migration planning in `autonomous-delivery` |
| Responsibility, authority, access, escalation, or specialist support | operational readiness in `code-review` or `decision-facilitation` |
| Stale runbook or fragile manual procedure | Update and exercise the runbook or local automation directly |
| Repeated manual work that deserves shared capability | platform capability design in `software-system-design` |
| Accumulated learning invalidates the foundational design | [architecture retrospective](../retrospective/guide.md) at the appropriate module, service, system, or estate scale |

One incident can create several independent branches. Do not route every finding through architecture consolidation, create an approval gate, or convert a systemic condition into individual coaching by default.

## Follow-through

- Changes promoted into tests, platform defaults, or readiness checks:
- Runbook, telemetry, architecture, staffing, or training updates:
- Recurring pattern or related incidents to review:
- Review date and closure evidence:
