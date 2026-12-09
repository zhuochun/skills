---
name: software-risk-assessment
description: Assess software risks by evaluating architecture against quality scenarios or discovering latent failures in existing behavior. Use for design reviews, modernization, technology choices, service handovers, or changing operating assumptions. Rank consequences, tradeoffs, and evidence needs. Route observed failure diagnosis, structural investment priorities, and verification to their owners.
---

# Software Risk Assessment

Identify which conditions threaten a promised outcome and what evidence would
change the decision. Work read-only. Use either entry point or combine them.

- **Architecture risk assessment.** Start with stakeholder drivers, a proposal,
  an ADR, or a vague quality claim. Apply the scenario workflow below. Compare
  credible alternatives under the same conditions when a choice is open.
- **Latent risk discovery.** When failure scenarios are unclear, read
  [latent risk discovery](references/latent-risk-discovery.md). Recover assumptions
  from current paths and find conditions that could expose them. Feed credible
  scenarios into the same workflow. A proposed change or incident is optional.

For a simple reversible choice, trace just the deciding assumption. Stop when
further investigation cannot change the ranking, decision, or next check.

## Preserve decision ownership

- Leave acceptance, release, and transfer decisions with accountable humans. Seek independent challenge as consequence, uncertainty, or irreversibility increases.
- Include affected product, engineering, operations, security, data, compliance, support, and platform perspectives proportionately. Record absences and contested priorities.

## Clarify and challenge with scenarios

- Inspect architecture, decisions, operating evidence, and constraints first. Expose material ambiguity, assumptions, failure paths, sensitivities, and evidence gaps even without stakeholder access.
- Clarify interactively when requested or when owner-controlled drivers or risk tolerance block assessment. Ask only decision-changing questions; batch independent ones and serialize dependent, sensitive, or gated ones.
- Establish drivers and constraints before testing consequential scenarios, counter-assumptions, failure and recovery, and credible alternatives. Route accountable closure to `decision-facilitation`.

## Assessment workflow

1. **Frame the decision.** State the system boundary, lifecycle stage, decision owner, business drivers, constraints, alternatives, and reversibility.
2. **Connect stakeholders and qualities.** Tie availability, modifiability, performance, security, interoperability, cost, and operability to stakeholder outcomes.
3. **Write scenarios.** Specify source, stimulus, environment, affected artifact, expected response, and measure. Include use, growth, change, failure, recovery, and exploration.
4. **Prioritize.** Rank by stakeholder importance and risk to the required response. For architecture choices, identify uncertain or hard-to-reverse commitments. Where applicable, weigh exposure within the decision horizon and difficulty of detection or recovery. Explain uncertainty separately.
5. **Describe the architecture.** Make elements, relationships, scope, data ownership, and deployment meaning traceable.
6. **Trace scenarios.** Follow each high-priority scenario through modules, services, connectors, processes, data, infrastructure, controls, teams, and operational procedures.
7. **Identify findings.** Record risks, non-risks, sensitivity points, tradeoff points, assumptions, and unknowns. Explain which architectural parameter controls the response.
8. **Compare options.** When options exist, weight consequences by current drivers. Use available models or prototype evidence to narrow them.
9. **Plan evidence and decisions.** Name evidence that could falsify material scenario judgments and assign evidence owners. Record consequential decisions and accepted consequences.

Route unresolved methods and oracles to `software-verification`, deployed signal
semantics to `observability-design`, and exposure controls to `controlled-release-design`.
Reuse sufficient accepted contracts without repeating their design. An evidence
plan does not establish an executed result or authorize release.

Route an unexplained symptom to `software-failure-diagnosis`, structural
investment ranking to `architecture-improvement-assessment`, capacity modeling to
`service-capacity-engineering`, and security control design to
`software-security-design`. For transfer conditions use `service-ownership-design`.

## Classify findings

- **Risk:** A decision or assumption may prevent the required response.
- **Non-risk:** Evidence supports the response under named assumptions.
- **Sensitivity:** A small parameter change strongly alters the response.
- **Tradeoff:** A parameter improves one quality while worsening another.
- **Unknown:** Evidence cannot yet classify the response.

## Quality gates

- Prioritized qualities tie to stakeholder drivers and refutable observable scenarios.
- Traces cross software and operating models.
- Structural claims include the smallest self-contained text view needed: scope, elements, relationships, data or ownership meaning, and evidence status. Do not require a renderer.
- Findings name sensitivities and tradeoffs, separating facts, assumptions, and questions.
- High-consequence findings have evidence or mitigation owners.
- Cite evidence and counterevidence for each material judgment. Record dates or
  versions when available. Flag unknown freshness and limit conclusions accordingly.
  State what remains assumed, disputed, or outside inspection. Keep unsupported
  hypotheses conditional. Report a partial result when access or authority limits it.
- Record actual acceptance with its owner and revisit signal. Mark pending decisions.

## Reject weak assessments

- Quality adjectives are not scenarios; diagrams need semantics.
- Reject universal rankings, heavyweight assessment for ordinary choices, and voting that hides missing participants or constraints.
- Qualitative assessment is not permanent proof; require later evidence.
