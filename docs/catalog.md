# Choose a workflow

Describe the result you need. In Codex, call **Deliver**, **Respond** and
**Write** explicitly. The other seven skills also allow automatic selection.
Use the [examples](example-prompts.md) to try one or compare
[neighboring responsibilities](skill-boundaries.md). For saved prompts,
see the [2.0 migration table](upgrading.md).

| Result | Skill | When to use it |
| --- | --- | --- |
| Understand | [`software-system-mapping`](../skills/software-system-mapping/) | Trace behavior, inventory a service, reconcile sources or investigate a customer need. |
| Decide | [`decision-facilitation`](../skills/decision-facilitation/) | Compare options, rank product bets or prioritize structural improvements. |
| Design | [`software-system-design`](../skills/software-system-design/) | Specify behavior, interaction, domain rules, architecture and operating constraints. |
| Change | [`scoped-change-implementation`](../skills/scoped-change-implementation/) | Implement a bounded change, preserve behavior during refactoring or isolate a prototype. |
| Diagnose | [`software-failure-diagnosis`](../skills/software-failure-diagnosis/) | Explain unexplained failure with evidence that distinguishes rival causes. |
| Review | [`code-review`](../skills/code-review/) | Challenge code or specifications, assess risk and ownership, or verify a claim. |
| Deliver | [`autonomous-delivery`](../skills/autonomous-delivery/) | Integrate a change, coordinate workstreams, plan migrations and control exposure. |
| Learn | [`engineering-learning`](../skills/engineering-learning/) | Learn from incidents or earlier designs, improve agent environments or coach a learner. |
| Respond | [`incident-response-coordination`](../skills/incident-response-coordination/) | Support a human commander during a live incident. |
| Write | [`technical-writing`](../skills/technical-writing/) | Write or revise documentation, tutorials and technical articles. |

## Specialist guides

Each guide belongs to one installed skill. Select the parent skill and name
the question in ordinary language. No separate installation is needed.

- **Understand** includes [system map](../skills/software-system-mapping/references/mapping/guide.md), [research synthesis](../skills/software-system-mapping/references/research/guide.md), [product discovery](../skills/software-system-mapping/references/discovery/guide.md).
- **Decide** includes [decision facilitation](../skills/decision-facilitation/references/choice/guide.md), [product prioritization](../skills/decision-facilitation/references/priorities/guide.md), [architecture prioritization](../skills/decision-facilitation/references/improvements/guide.md).
- **Design** includes [change specification](../skills/software-system-design/references/specification/guide.md), [interaction design](../skills/software-system-design/references/experience/guide.md), [domain modeling](../skills/software-system-design/references/domain/guide.md), [system design](../skills/software-system-design/references/system/guide.md), [module design](../skills/software-system-design/references/module/guide.md), [service boundaries](../skills/software-system-design/references/service/guide.md), [platform capability design](../skills/software-system-design/references/platform/guide.md), [contract evolution](../skills/software-system-design/references/evolution/guide.md), [security design](../skills/software-system-design/references/security/guide.md), [capacity engineering](../skills/software-system-design/references/capacity/guide.md), [observability design](../skills/software-system-design/references/signals/guide.md).
- **Change** includes [refactoring](../skills/scoped-change-implementation/references/refactor/guide.md), [disposable prototype](../skills/scoped-change-implementation/references/prototype/guide.md).
- **Review** includes [specification review](../skills/code-review/references/spec/guide.md), [verification](../skills/code-review/references/evidence/guide.md), [risk assessment](../skills/code-review/references/risk/guide.md), [operational readiness](../skills/code-review/references/handover/guide.md).
- **Deliver** includes [delivery execution](../skills/autonomous-delivery/references/delivery/guide.md), [program coordination](../skills/autonomous-delivery/references/program/guide.md), [controlled release](../skills/autonomous-delivery/references/exposure/guide.md), [migration planning](../skills/autonomous-delivery/references/migration/guide.md).
- **Learn** includes [incident learning](../skills/engineering-learning/references/incident/guide.md), [architecture retrospective](../skills/engineering-learning/references/retrospective/guide.md), [agent environment](../skills/engineering-learning/references/environment/guide.md), [technical coaching](../skills/engineering-learning/references/coaching/guide.md).

For a small installation, the [core profile](installation.md) includes
Change, Diagnose and Review. A guide can point out where another judgment
is needed. It cannot approve that decision on behalf of its owner.
