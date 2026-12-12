---
name: platform-capability-design
description: Design or review an internal platform capability for repeated engineering work, duplicated tooling or ticket queues. Define self-service paths, APIs, templates, defaults, guardrails and escape hatches. Exclude vendor selection, team topology and centralization without demonstrated user need.
---

# Platform Capability Design

Preserve runtime, cost, failure, quota, ownership and compliance semantics in self-service.

## Platform capability workflow

1. **Identify repeated work.** Name users, jobs, delays, errors, cognitive load, support demand, and workarounds. Prefer observed evidence.
2. **Define the capability boundary.** State the outcome the platform owns, what remains with users, the underlying services it composes, and where lower-level access remains legitimate.
3. **Segment variation.** Group recurring exceptions by unmet need. Test whether one supported operation removes several workarounds. Preserve escapes for domain-specific, expert, high-risk, legacy and exploratory needs where standardization adds burden.
4. **Design around intent.** Use stable organization and domain language. Keep consequential cost, latency, quotas, failure, retries, consistency, location, and traceability visible.
5. **Design self-service.** Cover discovery, provisioning, configuration, policy feedback, deployment, observation, support, change, and retirement. Remove routine platform-team work.
6. **Layer controls.** Prefer explainable guidance and early feedback; use safe defaults and templates for repeated learning; reserve hard guardrails for unacceptable risk. Give every block a reason and remediation path.
7. **Provide escape and escalation.** Define controlled expert paths and accountable review for high-risk exceptions. Record ownership, evidence, and expiry; repeated escape signals poor fit.
8. **Establish the operating contract.** Name capability ownership, availability and support expectations, compatibility policy, dependency responsibilities, incident path, metadata, and lifecycle obligations.
9. **Plan adoption and evolution.** Define a thin usable slice, representative design partners, migration support, success and burden measures, feedback channels, and retirement of replaced paths.

For a capability that adds a technology or supported exception, compare the
best existing-stack path and its concrete limitations with the lasting cost
of deployment, observation, security, upgrades, recovery, training, and support.
Name who inherits that work after the initiating team moves on. A new option
can win; familiarity is not proof of fit. Define a bounded trial, retreat, and
replacement or justified coexistence for overlapping paths. Do not impose a
fixed technology budget or expand a capability review into vendor selection.

Read the relevant section of [references/platform-capability-design.md](references/platform-capability-design.md)
when an unresolved exception, operating, or adoption commitment needs its probes,
or a durable proposal or review record is needed. Reuse sufficient accepted contracts;
adding a technology alone does not require the full worksheet.

## Walk the self-service path

Show repeated work or risk across contexts. For changed multi-step paths compare
current and proposed work in one self-contained text view. Follow a user through
the ordinary path without a ticket, then a limit through remediation or escalation.
Expose hidden operations, controls, escapes, exclusions and unresolved ownership.

Return the capability boundary, interface, safe composition of provider primitives,
operating contract through retirement and thin adoption slice. Show consequential
quotas, failures, latency, consistency, cost, compatibility and support risks.
Demonstrate user benefit against platform burden before requiring migration.
Propose team changes only where evidence warrants them.
