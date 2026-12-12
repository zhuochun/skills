---
name: software-contract-evolution
description: Design compatibility, versioning, translation, deprecation and retirement for APIs, events, schemas, protocols, libraries, commands or integrations. Use when producers, consumers or stored state evolve independently. Determine actual support promises and adoption evidence before removal. Leave transition execution to its owner.
---

# Software Contract Evolution

Preserve independent adoption across the contract lifecycle.

## Preserve authority and trust

- Design by default; do not change interfaces, publish versions, announce deprecations, contact consumers, or remove support without authorization.
- Identify contract, producer, consumer, data, support-policy, and retirement owners. Do not assign migration work or shorten support promises.
- Treat public, external, generated, copied, cached, or unobservable consumers as distinct risk; runtime silence proves nothing.
- Make security, privacy, legal, regulatory, and urgent correctness constraints explicit. Compatible growth is a preference, not permission to preserve an unsafe behavior indefinitely.
- For `discuss`, `review`, `assess`, `design`, or `plan`, remain read-only and return the contract decision and unresolved evidence.

## Evolution workflow

1. **Frame the decision.** Name surface, producer, consumers, authoritative facts, current and proposed behavior, driver, support promise, deadline, and incompatibility cost. Separate internal coordination from public commitment.
2. **Recover the actual contract.** Inspect declarations, docs, clients, tests, calls, stored forms, runtime use, support history, and workarounds. Record syntax, meaning, invariants, defaults, errors, order, delivery, idempotency, timing, authorization, and performance. Mark reliance declared, observed, inferred, or unknown.
3. **Classify change.** Separate additions, relaxed inputs, new names, semantic reinterpretation, tighter validation, new errors/states, altered order/delivery, representation changes, and removal. Compatibility requires named dimensions and populations.
4. **Build the compatibility matrix.** For supported producer, consumer, state, and executor versions, state what each combination reads, writes, ignores, rejects, retries, or misinterprets. Include delay, replay, rollback, stale workers, caches, and infrequent consumers when relevant.
5. **Resolve meaning and translation.** When neighboring systems use different meanings, decide whether to share a published language, conform deliberately, or translate at an anti-corruption boundary. Define the mapping owner, loss, defaults, unknown values, validation, error behavior, reversibility, and tests. Use `domain-modeling` when the semantic model itself is disputed; do not disguise a meaning change as field renaming.
6. **Prefer compatible growth.** Favor additive optional capability, relaxed acceptance, and explicit new names whose meaning can remain stable. Preserve old readers and writers long enough for independent adoption. Reject in-place reinterpretation merely because the wire shape remains parseable.
7. **Design deprecation as migration.** Provide replacement, block new adoption, segment consumers, assign ownership, supply needed docs/tools, define feedback/support, and state window, exceptions, and escalation. Notice plus deadline is insufficient.
8. **Define transition obligations.** At the contract level, state the supported producer-consumer-state-executor combinations, compatibility invariants, semantic authority rules, and conditions needed for adoption and retirement. Do not expand these obligations into a second executable transition-state model. Route technical movement states, operational authority transfer, cutover, retreat or compensation, and cleanup sequencing to `migration-planning`; route multi-workstream adoption flow and dependency steering to `technical-program-orchestration`.
9. **Define evidence obligations.** Give consequential claims stable keys and labels. Include an actual consumer or representative historical payload where relevant. Check what survives a read, edit and rewrite across versions. State learning, represented population and lifecycle, and uncertainty. Route signals to `observability-design` and methods, oracles, limits and renewal to `software-verification`.
10. **Gate retirement by risk.** Match evidence to remaining obligations: consumer drainage for compatibility, old/new comparison for behavior, reconciliation/invariants for state, and leases/fencing for stale executors. Observe a meaningful lifecycle, remove in dependency order, and leave residual risk to its owner.
11. **Close the lifecycle.** Remove obsolete versions, adapters, flags, writes, schemas, documentation, telemetry, permissions, and support procedures only after their exit criteria pass. Record intentional residual compatibility and its owner instead of calling permanent temporary machinery complete.

## Compose without losing ownership

- `domain-modeling` owns disputed meaning; `service-boundary-design` owns responsibility, data, deployment, and team boundaries.
- `migration-planning` owns executable transition and cleanup; this skill supplies compatibility, support, consumer, and retirement obligations.
- `technical-program-orchestration` owns adoption workstreams; `controlled-release-design` owns exposure.
- `observability-design` owns measurement; `software-verification` owns methods,
  fixed oracles, and claim execution.
- `software-risk-assessment` independently challenges consequential scenarios.

Keep composed work in the existing flow. Reference contract claims by key and plain-language label rather than creating a mandatory handoff document.

## Decide whether compatibility can end

Return authority, support promise, options and policy. For material relationships
use one self-contained matrix or equivalent covering current, proposed, mixed
and retired producer, consumer, state and executor combinations. Mark preserved
and broken dimensions. Distinguish declared, observed, inferred, unknown and
unobservable reliance.

- Try an additive value against strict, generated and storage-coupled readers.
  Check meaning, defaults, ordering, authority and effects even when parsing succeeds.
  Preserve local meaning through owned translation or record the decision to decline it.
- For deprecation require replacement, blocked new adoption, migration ownership and consumer
  feedback. Assign urgency, divergence, support cost, residual risk, temporary
  machinery and exits. Reserve coordinated flag days for accepted risk when
  independent adoption is impossible.
- Require representative risk-specific adoption and retirement evidence.
  Tests sample expectations. Warnings, deadlines and silence cannot establish
  absence. If population, meaning or evidence remains weak, retain compatibility
  or name the next probe. Route outstanding work to canonical owners.
