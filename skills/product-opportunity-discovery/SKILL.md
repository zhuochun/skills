---
name: product-opportunity-discovery
description: Test which customer problem and solution direction merit investment. Use for feature requests with uncertain value, conflicting customer evidence, opportunity models, assumptions, prototypes or experiments. Recommend learn, narrow, pivot, stop or proceed. Exclude roadmap allocation and implementation of accepted work.
---

# Product Opportunity Discovery

Reduce uncertainty about the customer, problem, behavior, value mechanism, and solution direction before commitment becomes expensive. Discovery is a decision loop, not validation for a favored idea.

## Preserve authority and evidence integrity

- Analyze and recommend by default. Do not contact customers, recruit participants, run experiments, expose prototypes, change production telemetry, or promise delivery without explicit authorization.
- Identify the product decision owner and smallest relevant cross-functional group. Consultation is not consensus authority.
- Respect privacy, consent, accessibility, fairness, security, regulatory, and research-governance constraints. Bound customer and production exposure before running a probe.
- Separate observation, interpretation, hypothesis, and decision. Mark population, bias, recency, disagreement, and missing evidence; anecdotes do not establish prevalence.
- Preserve the existing strategy, product outcome, and mandatory constraints as inputs. Surface their absence or conflict instead of inventing strategy through a discovery exercise.
- For `discuss`, `review`, `assess`, `design`, or `plan`, stay read-only and return the discovery decision and next learning move.

## Choose execution depth

For a narrow customer-context, feasibility, or evidence-interpretation question,
use a compact pass. Frame the question, examine relevant evidence and counterevidence,
and return its limits, a conditional disposition, and the next useful probe if needed.
Compare alternatives when a solution choice is at issue. Do not require an
opportunity tree, hypothesis keys, or an experiment plan for an inline answer.

Use the full workflow when commitment, conflicting evidence, experiment design,
or reuse requires a broader opportunity model or evidence contract. Apply the
relevant steps; an advisory result does not require building or running a probe.

## Full discovery workflow

1. **Frame the decision.** State customer and business outcome, product boundary, audience and circumstance, decision, runway, cost of error, current commitment, owner, and deliberate exclusions.
2. **Recover evidence for the question.** Start from supplied evidence, constraints, prior decisions, and the current customer uncertainty. Use a provisional opportunity or competing hypotheses to select further observation, interviews, support, analytics, experiments, market evidence, or abandoned attempts. Seek counterevidence; stop collecting when another source cannot change the disposition, confidence, or next learning move. Distinguish observation, preference, behavioral measure, inference, and unknown; preserve contradictions, sampling limits, and freshness.
3. **Recover the opportunity from proposed solutions.** Translate requested features, screens, automations, technologies, and competitor copies into the customer job, need, pain, desire, or outcome they might address. Keep real contractual, legal, safety, reliability, or platform constraints explicit without letting one implementation become the problem definition.
4. **Map the opportunity space.** Connect the outcome to customer segments and circumstances, candidate opportunities, evidence, prevalence confidence, urgency, and strategic relevance. Keep opportunity choice distinct from solution comparison; use `product-opportunity-prioritization` when framed opportunities compete.
5. **Write inspectable hypotheses.** Give material claims stable keys and labels. State audience, change or mechanism, expected behavior or outcome, direction or magnitude, evidence window, and assumptions about value, usability, feasibility, ethics, adoption, and business fit.
6. **Generate real alternatives.** Develop materially different interventions, including plausible no-build, service, process, communication, policy, or operational options. Use customer, design, engineering, data, commercial, and outside perspectives instead of polishing the first idea.
7. **Retire the decisive uncertainty.** Match the assumption most likely to change the decision with evidence: observation for context, representative research for prevalence, prototypes for coherence and usability, spikes for feasibility, concierge or Wizard-of-Oz work for value, smoke tests for demand, betas for cohort fit, or production experiments only when safer evidence is insufficient. When direct evidence is unavailable, let a consequential proxy steer only the next bounded bet. State what it omits, how it can be gamed, when validity is rechecked, and which stronger evidence retires it.
8. **Preserve the tested mechanism.** Define the smallest artifact that exercises the value-producing behavior, decision, or interaction. Route authorized local software construction to `disposable-prototyping`. State omissions and why they do not invalidate the learning; polish cannot replace behavior.
9. **Define the evidence contract.** Specify population, recruitment or assignment, observation boundary, metric semantics, qualitative interpretation, volume, comparison, confounders, guardrails, duration, success, disconfirmation, inconclusive result, and stop conditions. Route production measurement to `observability-design` and exposure to `controlled-release-design`.
10. **Run and update when authorized.** Preserve method, context, deviations, raw evidence location, and counterexamples. Compare results without moving thresholds after observation. Update the opportunity model as well as the solution; a failed solution can expose a badly framed opportunity.
11. **Make a bounded disposition.** Recommend learn more, narrow, reframe, compare another solution, pivot, stop, seek prioritization, or proceed to an accountable investment decision. State what the evidence supports, what it cannot establish, and what changed from the prior view. Do not call a direction validated or proven merely because one probe was encouraging.

Read [references/experiment-inference.md](references/experiment-inference.md) when designing or interpreting a quantitative product experiment. Keep interviews, small usability probes, and feasibility questions on their own evidence paths.

## Compose without losing ownership

- `product-opportunity-prioritization` owns allocation; discovery supplies evidence and reopens weak bets.
- `software-system-mapping` aligns an accepted or proposed experience path with operational, domain, system, and interface views; discovery retains customer need, value, adoption, and opportunity hypotheses.
- `disposable-prototyping` builds an authorized disposable software artifact; discovery owns the customer, value, adoption, and solution hypothesis that the artifact informs.
- `experience-design-specification` owns the reviewable experience proposal,
  including flows, hierarchy, interaction states, and feedback. Discovery keeps
  the usability hypothesis and research evidence; proposal completeness is not
  validation of that hypothesis.
- `domain-modeling` owns business meaning and invariants; desirability does not determine the software model.
- `technical-program-orchestration` owns accepted multi-workstream delivery; discovery creates no delivery commitment.
- `controlled-release-design` owns exposure and cleanup; `observability-design` owns deployed signals.
- `software-verification` owns engineering evidence; discovery owns customer opportunity, value, usability, adoption, and solution hypotheses.
- Send a fixed PRD, RFC, or other product proposal to `specification-review`
  for independent artifact-integrity review. Discovery retains customer
  opportunity, product evidence, and solution-direction judgment.

Keep the discovery state in the team's existing product, research, or decision surface when authorized. Otherwise return a compact result that can be applied there; do not create a mandatory handoff document.

## Decide what the evidence permits

Before a probe fix success, disconfirmation, inconclusive outcomes, safety stops
and limits. For solution comparisons test the value mechanism against a real alternative. Avoid
building for an A/B test when a cheaper probe resolves the uncertainty.

Keep requests and preferences distinct from behavior. Do not infer prevalence
from interviews without adequate sampling or measurement. Intent cannot establish adoption. Bound metrics by
population, behavior, denominator, window, gaps and decision use.

Return the owner, audience, outcome, question, evidence limits, disposition
and next probe or owner. For full discovery include relevant opportunities,
constraints, hypotheses, alternatives, test design or result, counterevidence
and routed work. Distinguish learning from investment or delivery authority.
