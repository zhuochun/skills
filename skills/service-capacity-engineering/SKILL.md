---
name: service-capacity-engineering
description: Model service capacity and overload for online, queued, batch, storage or shared workloads. Use for peak readiness, tail latency, retries, fan-out, noisy neighbors, failover headroom, load tests, admission control, backpressure or shedding. Exclude financial forecasting and full cost optimization.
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

## Challenge the operating envelope

Trace demand to completion in matching units across queues, dependencies and
coordination. Test skew, tails, correctness and recovery. Account for retry
budgets, deadlines, jitter, scaling delays and control-plane saturation.
CPU averages, benchmark peaks and unbounded buffering cannot establish safety.

Return constraints, predictions versus results, uncertainty and reserve for named
failures and recovery. Label unrun tests and proposed limits. For each workload
class show accepted, delayed, degraded, rejected or shed work and who acts on
backpressure across boundaries. Distinguish demand, slowdown, blocked drain
and control activation. Bound cost claims to observed tradeoffs.
