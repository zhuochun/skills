---
name: service-capacity-engineering
description: Model, design, or review end-to-end service capacity and behavior near or beyond saturation across online, asynchronous, batch, storage, or shared workloads. Use for peak readiness, nonlinear latency, queue growth, retries, fan-out, noisy neighbors, failover headroom, load tests, admission control, backpressure, or shedding. Exclude complete cloud-cost optimization and financial forecasting.
---

# Service Capacity Engineering

Treat capacity as an end-to-end service property. Component benchmarks or average utilization do not prove useful completion within the service promise.

## Bound analysis and execution

- Analyze and recommend by default. A capacity review does not authorize production changes, traffic replay, fault injection, or expensive load.
- Execute tests only within existing task authorization or adopted policy, with a fixed verification contract, resource limits, isolation, stop controls, and cleanup.
- Use `software-verification` for unresolved methods, oracles, execution controls, or an independent verdict. Reuse sufficient contracts and matching evidence; do not repeat their design merely because the capacity model consumes them.

## Capacity review workflow

1. **Define useful completion.** State the service boundary, demand units, workload classes, populations, correctness conditions, latency or freshness objectives, and the point where work is actually complete.
2. **Describe demand.** Quantify arrival, concurrency, size, read-write mix, skew, fan-out, bursts, seasonality, retries, and caller feedback behavior.
3. **Build the end-to-end model.** Trace queues, pools, locks, CPUs, memory, storage, networks, dependencies, control planes, and human operations. Identify serial, parallel, coordinated, and shared-resource sections.
4. **Find constraints.** Use throughput, latency distributions, queue age, saturation, service time, concurrency, rejection, and work in progress. Look for knees and coordination costs, not linearity.
5. **Challenge the model.** Identify load and fault conditions across realistic mix, skew, bursts, dependencies, duration, and useful completion that could falsify its assumptions. Compare prediction with available or authorized test evidence and revise. Keep unexecuted conditions and method gaps explicit.
6. **Set limits and headroom.** Define normal operating envelope, reserve purpose, failover demand, elasticity lag, recovery demand, and uncertainty. Do not count the same reserve twice.
7. **Design overload semantics.** Layer quotas, concurrency or capacity tokens, admission control, bounded queues, backpressure, priority, degradation, and shedding at boundaries that can preserve intent.
8. **Protect recovery.** Check retries, drains, replay, autoscaling, cache refill, failover, operator access, and control paths. A system that survives load but cannot recover safely is not protected.
9. **Make operation inspectable.** Tie signals, thresholds, owners, playbooks, and recalibration triggers to user-visible completion and protective mechanisms.

Read [references/capacity-overload-review.md](references/capacity-overload-review.md) only when a durable capacity model, operating envelope, overload findings report, or review worksheet is needed.

## Quality gates

- Demand and capacity share units and boundary.
- The model includes relevant queues, dependencies, fan-out, coordination, and completion.
- Planned or executed tests challenge assumptions; unexecuted evidence remains explicit. Headroom covers named failure and recovery needs.
- Overload controls define accepted, delayed, degraded, rejected, or shed work.
- Actionable backpressure crosses boundaries.
- Signals distinguish demand, slowdown, blocked drain, and control activation.

## Reject weak reviews

- Reject CPU-only models, averages hiding tails, benchmark maxima as safe limits, and unbounded queues that merely defer rejection.
- Retries need budgets, deadlines, jitter, and overload interaction.
- Autoscaling is neither instant nor independent of control-plane saturation.
- Load tests need realistic skew, dependencies, correctness, and recovery.

## Completion

Return the demand and completion contract, end-to-end model, candidate constraints, planned or executed prediction-versus-test evidence, operating envelope and reserve policy, overload behavior by workload class, recovery risks, signals, actions, owners, and uncertainty.
Distinguish a proposed envelope from one supported by representative tests. Report resource cost only as an observed constraint or tradeoff; do not claim a complete cost-economic model.
