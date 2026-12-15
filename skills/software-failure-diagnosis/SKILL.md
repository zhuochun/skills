---
name: software-failure-diagnosis
description: Diagnose unexplained bugs, regressions, intermittent failures, wrong results, crashes or slowdowns. Use first even when a fix is authorized. Test competing causes against discriminating observations. Once evidence supports a cause, route an authorized bounded repair to scoped-change-implementation.
---

# Software Failure Diagnosis

Distinguish plausible causes before changing behavior.

## Preserve diagnostic integrity and authority

- For diagnosis requests, preserve supported behavior. Run non-mutating checks and create no lasting target changes without authorization.
- If a new symptom arrives with fix authority, diagnose until cause is supported, then route the bounded repair to `scoped-change-implementation`.
- Preserve symptoms, times, environment, versions, inputs, impact, and negative evidence before retries, restarts, or instrumentation overwrite them.
- Respect privacy, secrets, safety, retention, and access controls. Authorize temporary instrumentation, replay, production queries, injection, or mutation explicitly; remove them afterward.
- Separate observed facts, interpretation, hypotheses, and unknowns. State confidence rather than presenting the first plausible story as root cause.

## Select checks from observed behavior

Before searching the checkout, open each reference triggered by the symptom,
even for read-only inspection. Resolve paths relative to this SKILL.md.
Recheck after tracing the path and when new evidence changes the selection.
Skip unrelated checks. A reference never expands the task or permissions.

- Failures tied to historical records, changed defaults, public formats or mixed versions → [contracts](references/shared/contracts.md).
- Overlapping threads, shared work across requests, retries, cancellation or interrupted effects → [effects](references/shared/effects.md).
- Growing data, fanout, repeated work or latency concerns → [workload](references/shared/workload.md).
- When interpreting a test as causal evidence, read [verification](references/shared/verification.md).

Use these checks to predict observations, keeping competing explanations live.
If the cause is already established and only repair is requested, skip
diagnosis and pass the evidence to `scoped-change-implementation`.

## Establish the failure

1. **Define the symptom.** Record expected and observed behavior, population, timing, frequency, environment, version, trigger, impact, and reproduction or resolution criteria. Distinguish defect, unsupported usage, and unclear contract.
2. **Preserve and orient.** Capture logs, traces, errors, screenshots, profiles, dumps, request identifiers, configuration, dependency state, and recent relevant changes. Trace the owning path through entry point, decisions, state, effects, and observable result before collecting broad new telemetry.

## Distinguish causes

1. **Build the tightest safe loop.** Reproduce through a supported seam and minimize without removing the mechanism. Amplify intermittent failures with repetition, controlled scheduling, stress, seeds, or replay. For production-only cases, use bounded comparison; local non-reproduction disproves nothing.
2. **Establish comparison and timeline.** Compare good and bad versions, requests, hosts, cohorts, configurations, data, dependency paths, or time windows. Reconstruct relevant state transitions and causal order; wall-clock proximity alone is not causation in concurrent or distributed systems.
3. **Contrast predictions.** Rank plausible causes with evidence for and against. Include environment, data, dependencies, concurrency, configuration and observer effects where relevant. Find the cheapest safe observation where rivals predict different results.
4. **Choose the measurement view.** Use logs for decisions, traces for paths, state diffs for transitions, profiles for resource attribution, timelines for scheduling, distributions for tails, and outside-in probes for visible latency. Connect the view to the symptom.
5. **Test one distinction.** Before a probe say which result would demote each rival. Use direct inspection, instrumentation, bisection, differential execution or replay. If both predictions fit, keep both live and change the probe. Record observer effects and ranking changes.
6. **Explain causality.** Identify initiating condition, faulty mechanism, enabling conditions, and propagation to impact. State distinguishing evidence, uncertainty, and generalization limits.
7. **Make the failure durable.** Preserve the smallest faithful reproduction, failing input, seed, trace, profile, or query that future work can run. If no durable reproduction is possible, preserve the observation recipe, required environment, confidence limits, and evidence still needed.
8. **Route action without broadening scope.** If a fix is authorized, hand the cause, counterevidence, supported contract, and regression seam to `scoped-change-implementation`. Route missing seams to module design in `software-system-design`, absent telemetry to observability design in `software-system-design`, broader operational learning to incident learning in `engineering-learning`, and systemic architecture assumptions to the appropriate evaluation skill.

Read [references/diagnosis-record.md](references/diagnosis-record.md) only when the investigation needs a durable symptom, hypothesis, or causal record, or non-obvious evidence-loop selection.

## Try to disprove the cause

Vary one factor while preserving timing, distributed state, data and production
conditions that enable the failure.

For multi-component or state divergence compare expected and observed causal
paths and order in one self-contained text view. Mark inference and unknowns.
Explain trigger, enabling conditions, mechanism, propagation and local actions
in context. Include counterevidence and a repeatable repair check. Recent edits,
hot frames, logs or recovery after a restart or retry alone cannot establish cause.
Remove temporary or sensitive state on schedule. Stop before repair for diagnosis alone.
