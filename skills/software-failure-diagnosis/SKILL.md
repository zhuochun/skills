---
name: software-failure-diagnosis
description: Diagnose unexplained bugs, regressions, intermittent failures, wrong results, crashes or slowdowns. Use first even when a fix is authorized. Test competing causes against discriminating observations. Once evidence supports a cause, route an authorized bounded repair to scoped-change-implementation.
---

# Software Failure Diagnosis

Reduce uncertainty before changing behavior. Build the smallest safe evidence loop that distinguishes plausible causes; distributed, temporal, or production-only failures may resist local reproduction.

## Preserve diagnostic integrity and authority

- For diagnosis requests, preserve supported behavior. Run non-mutating checks and create no lasting target changes without authorization.
- If a new symptom arrives with fix authority, diagnose until cause is supported, then route the bounded repair to `scoped-change-implementation`.
- Preserve symptoms, times, environment, versions, inputs, impact, and negative evidence before retries, restarts, or instrumentation overwrite them.
- Respect privacy, secrets, safety, retention, and access controls. Authorize temporary instrumentation, replay, production queries, injection, or mutation explicitly; remove them afterward.
- Separate observed facts, interpretation, hypotheses, and unknowns. State confidence rather than presenting the first plausible story as root cause.

## Diagnosis workflow

1. **Define the symptom.** Record expected and observed behavior, population, timing, frequency, environment, version, trigger, impact, and reproduction or resolution criteria. Distinguish defect, unsupported usage, and unclear contract.
2. **Preserve and orient.** Capture logs, traces, errors, screenshots, profiles, dumps, request identifiers, configuration, dependency state, and recent relevant changes. Trace the owning path through entry point, decisions, state, effects, and observable result before collecting broad new telemetry.
3. **Build the tightest safe loop.** Reproduce through a supported seam and minimize without removing the mechanism. Amplify intermittent failures with repetition, controlled scheduling, stress, seeds, or replay. For production-only cases, use bounded comparison; local non-reproduction disproves nothing.
4. **Establish comparison and timeline.** Compare good and bad versions, requests, hosts, cohorts, configurations, data, dependency paths, or time windows. Reconstruct relevant state transitions and causal order; wall-clock proximity alone is not causation in concurrent or distributed systems.
5. **Write competing hypotheses.** Rank a small set; for each state a discriminating prediction, evidence for and against, and cheapest safe rank-changing observation. Include environmental, data, dependency, concurrency, configuration, and observer effects when plausible.
6. **Choose the measurement view.** Use logs for decisions, traces for paths, state diffs for transitions, profiles for resource attribution, timelines for scheduling, distributions for tails, and outside-in probes for visible latency. Connect the view to the symptom.
7. **Test one discrimination at a time.** Prefer direct state inspection, targeted instrumentation, bisection, differential execution, replay, or focused experiments over broad logging. Record hypothesis updates and observer effects.
8. **Explain causality.** Identify initiating condition, faulty mechanism, enabling conditions, and propagation to impact. State distinguishing evidence, uncertainty, and generalization limits.
9. **Make the failure durable.** Preserve the smallest faithful reproduction, failing input, seed, trace, profile, or query that future work can run. If no durable reproduction is possible, preserve the observation recipe, required environment, confidence limits, and evidence still needed.
10. **Route action without broadening scope.** If a fix is authorized, hand the cause, counterevidence, supported contract, and regression seam to `scoped-change-implementation`. Route missing seams to `deep-module-design`, absent telemetry to `observability-design`, broader operational learning to `incident-learning`, and systemic architecture assumptions to the appropriate evaluation skill.

Read [references/diagnosis-record.md](references/diagnosis-record.md) only when the investigation needs a durable symptom, hypothesis, or causal record, or non-obvious evidence-loop selection.

## Try to disprove the cause

Name the observation that separates rival explanations before collecting more
telemetry. Vary one discriminating factor at a time. Preserve timing, distributed
state, data and production conditions. A local non-reproduction cannot rule them out.

For multi-component or state divergence compare expected and observed causal
paths and order in one self-contained text view. Mark inference and unknowns.
Explain trigger, enabling conditions, mechanism, propagation and local actions
in context. Include counterevidence and a repeatable repair check. Recent edits,
hot frames, logs or recovery after a restart or retry alone cannot establish cause.
Remove temporary or sensitive state on schedule. Stop before repair for diagnosis alone.
