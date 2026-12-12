---
name: observability-design
description: Design signals, dashboards, alerts, SLOs and correlation for operating or releasing software. Audit representative runtime evidence to learn whether responders can detect, diagnose, route and recover. Distinguish customer outcomes from infrastructure health. Exclude live incident command and verification verdicts.
---

# Observability Design

Design measurement contracts or test operational decisions against runtime evidence.

## Preserve authority and data safety

- Recommend by default; do not change production instrumentation, alerts, sampling, retention, routing, or access without authorization.
- Identify personal, customer, security, financial, and regulated data before
  proposing, querying, copying, retaining, or reporting telemetry. During audit
  and output, apply local access, minimization, retention, and redaction
  requirements.
- Name signal and response owners; telemetry without an owned decision is unfinished.
- Treat current dashboards and conventions as evidence, not requirements.

## Design prospective observability

1. **Define promise and decisions.** State the user or caller outcome, important populations, service expectations, and supported decisions: release, diagnosis, capacity, recovery, or product intervention.
2. **Map the execution paths.** Trace representative success, degraded, and failure paths across entry points, services, queues, jobs, stores, third parties, and control planes. Include partial completion and asynchronous delay.
3. **Write measurement contracts.** Give each signal a stable key and label; define owner, unit, population, event boundary, success and failure, window, aggregation, dimensions, expected volume, and missing-data meaning. Cite by key and label.
4. **Layer the signals.** Separate feature or business outcome, service health, dependency behavior, resource or saturation evidence, and control-path health. Do not use infrastructure health as a proxy for customer success.
5. **Choose views by question.** Select metrics, distributions, traces, structured events, logs, profiles, topology, or audits for the uncertainty they resolve; state what they cannot prove.
6. **Design correlation.** Propagate stable request, trace, job, message, tenant, release, version, and feature-exposure context where needed to reconstruct behavior. Preserve context across retries, fanout, queues, and scheduled work.
7. **Design navigation.** Start with a small customer-proximate health surface, then drill into affected slices, dependencies, recent changes, traces, logs, and owners.
8. **Design interruption and control.** Page only on user or service risk with an authorized recipient and plausible action. Route lower-urgency evidence elsewhere. Ensure observation, communication, credentials, disablement, and recovery controls survive the failure they govern.
9. **Supply release evidence.** Name signals and missing-data rules for baseline, cohorts, correctness, business, service, load, and flag retirement. Route exposure decisions to `controlled-release-design` and methods and oracles to `software-verification`.
10. **Plan lifecycle.** Specify tests for instrumentation, semantics, privacy, cardinality, routing, and dashboards; name renewal triggers and retirement criteria.

Read [references/observability-design.md](references/observability-design.md) only for multi-service or workload-specific signal patterns, or when producing a durable observability design.

## Audit operational feedback

Use audit mode only after representative operation or when current telemetry,
paging, diagnosis, routing, or recovery behavior is the subject.

1. **Recover the promise and contract.** Reconstruct intended signal identity,
   unit, population, window, success and failure, missing volume, aggregation,
   dimensions, decision, and owner. Missing contracts are findings; do not
   invent and certify replacements inside the audit.
2. **Test health orientation.** Replay a representative symptom from the customer
   view without revealing the diagnosis. Can an unfamiliar responder find
   affected slices, dependencies, changes, evidence and owners? Distinguish
   an analyst walkthrough from observed responder success.
3. **Compare deployed and observed meaning.** Preserve runtime counterexamples,
   stale topology, hidden asynchronous delay, retry or fanout behavior, and
   collapsed cohorts. Distinguish intended, deployed, observed, and inferred
   semantics.
4. **Audit interruption and routing.** Require each page to represent current
   user or service risk, an authorized recipient, a useful diagnostic region,
   and a plausible first action. Route lower urgency elsewhere.
5. **Test control-path independence.** Check whether observation, identity,
   communication, credentials, disablement, recovery, cleanup, and ownership
   routing survive the failures they govern.
6. **Close the learning loop.** Determine whether incidents and near misses
   revise contracts, alerts, service metadata, dashboards, runbooks, defaults,
   verification cases, architecture, or readiness checks.
7. **Return owned deltas.** Prioritize contract defects, runtime
   counterexamples, misleading signals to retire, design changes, owners, and
   verification needs. Audit findings do not approve their own replacement.

Read
[references/operational-feedback-audit.md](references/operational-feedback-audit.md)
for system-specific health shapes, signal conformance, human-alarm checks,
runtime reconstruction, or a formal audit report.

## Test what a responder can decide

For multi-component paths give one self-contained text view linking outcomes,
services, dependencies, infrastructure, controls, signals and owners. Mark
proposals and unknowns. Reconstruct ordinary, degraded, failed and mixed-release
paths. Check control availability outside the failure domain.

Trace decisions by key and label to population, denominator, window, missing
volume and owner. Reject unbounded metric labels. Keep permitted correlation
IDs in traces or structured logs. Require cost, retention, sampling,
safety, rollout, verification and retirement ownership. Alerts need impact,
uncertainty, owner and first action without assuming cause.

Claim live effectiveness only after representative audit. Preserve absent
contracts and runtime counterexamples. Route accepted changes to design,
verification or operations.
