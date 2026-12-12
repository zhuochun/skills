---
name: product-opportunity-prioritization
description: Prioritize framed product opportunities against outcomes, strategy, capacity, obligations and risk. Use for outcome roadmaps, feature backlogs, competing customer problems or balancing near-term and uncertain bets. Exclude company capital governance, discovery from scratch and delivery sequencing after acceptance.
---

# Product Opportunity Prioritization

Allocate scarce product attention and capacity through inspectable judgment. Prioritize opportunities before solutions, keep unlike bets out of one ranking, and do not let formulas impersonate strategy or authority.

## Preserve authority and the decision boundary

- Facilitate and recommend by default. Identify the product decision owner, affected customer and business owners, contributors, mandatory-risk owners, and delivery and operation owners. Do not silently assign priority, capacity, staffing, deadlines, or risk acceptance.
- Do not write roadmaps, close requests, change budgets, cancel work, or communicate commitments externally unless the request authorizes those effects.
- Require product scope, outcome, strategy boundary, audience, horizon, and capacity. If missing or contested, return the smallest framing or escalation instead of ranking.
- Separate input, recommendation, constraint, decision, execution, and review rights. Scores, votes, customer counts, and agents do not own decisions.
- Keep genuine regulatory, contractual, security, safety, reliability, and end-of-life obligations visible with authority and proportional scope. Do not rank them as optional opportunities or let `mandatory` evade challenge.
- For `discuss`, `review`, `assess`, `prioritize`, or `plan`, stay read-only and return the recommendation, rationale, and unresolved decision needs.

## Prioritization workflow

1. **Frame the decision.** State product boundary, customer and business outcome, strategy constraints, audience, horizon, decision date, capacity, commitments, owner, and cost of delay or error.
2. **Normalize the candidate set.** Separate customer opportunities from proposed solutions. Classify the remaining work as discretionary opportunity bets, mandatory obligations, enabling dependencies, committed carryover, or risk reduction. Split compound entries and deduplicate requests that point to the same underlying opportunity.
3. **Recover evidence and uncertainty.** For opportunities, record importance, circumstance, prevalence confidence, urgency, strategic fit, leverage, current behavior, adoption or commercial evidence, freshness, and unknowns. For other work, state mechanism, authority, deadline, and smallest sufficient scope.
4. **Choose comparable groups.** Separate candidates by decision unit, horizon, ambition, risk class, and evidence maturity. Core improvements, adjacent expansion, and transformational bets may need different evidence, funding protection, metrics, and cadence. Do not force one scale or portfolio ratio.
5. **Expose judgment.** Use relevant impact, confidence, effort, reversibility, option and learning value, time sensitivity, dependencies, and risk. Preserve definitions, assumptions, ranges, and omissions. Scores may organize similar candidates, not decide across strategy, horizons, or constraints. For a proposed core bet, estimate the target delta and units, horizon, plausible contribution range, dominant assumptions, and overlapping contributions. If it cannot plausibly explain a material share, it loses core-bet status; reclassify it using the normalized portfolio roles. A binding obligation or enabling dependency may still deserve priority without becoming the growth thesis.
6. **Build a feasible portfolio.** Reserve or expose capacity for obligations and enablement, then compare opportunity bets against the remainder. Check skills, dependencies, integration, technical risk, operations, and iteration. Neither ease nor difficulty establishes value. Treat effort as a cost or constraint; justify necessary complexity by the outcome it enables, including costs shifted to users, operators, or maintainers.
7. **Compare portfolios and opportunity cost.** Explain intended outcomes, supporting strategy and evidence, horizon protection, displaced work, and reversal assumptions. Include a smaller portfolio and status quo when credible.
8. **Close or escalate.** Surface disagreement about evidence, weights, constraints, and horizon. Apply the decision rule and record `selected`, `deferred`, `discovery-needed`, `incubated`, `rejected`, and `mandatory` work with rationale. If authority, strategy, capacity, or decisive evidence is missing, return a bounded escalation or discovery request.
9. **Attach evidence-matched review.** Give material bets stable keys and labels with hypothesis, evidence window, owner, next decision, and early triggers for disconfirmation, risk, dependency, or constraint change. Review to continue, increase, pivot, incubate, stop, or reallocate.
10. **Route the accepted direction.** Send weak opportunities to `product-opportunity-discovery`; ambiguous accepted changes to `software-change-specification`; multi-workstream outcomes to `technical-program-orchestration`; targets requiring material technical movement, controlled transition states, authority transfer, retireability, and retirement to `migration-planning`; shared-interface changes to `software-contract-evolution`; and clear bounded implementation to `scoped-change-implementation`. Prioritization does not take over those contracts.

## Keep prioritization and discovery connected

Discovery tests opportunities and solutions; prioritization allocates attention among sufficiently framed bets. Fund discovery for material uncertainty and reopen priority when evidence reframes the opportunity. Preserve supplied hypothesis keys and labels. Cite evidence links and limits in the existing surface; require no handoff artifact.

## Stress-test the allocation

Show what the next included bet displaces. Verify obligations and consequences.
Include dependencies, iteration, enablement and operations in capacity.
Challenge rankings driven by votes, sponsors, parity, sales, ease of measurement
or a formula. Give uncertain bets time to learn and a credible stop condition.

Return the bounded frame and authority, normalized candidates, comparable groups,
criteria, evidence quality and uncertainty. Explain cross-group judgments,
feasible options, selected and declined bets, owners, routed work and evidence
that would reverse each material decision. Distinguish a recommendation from
an authorized roadmap. Keep long-range direction open to solution changes.
