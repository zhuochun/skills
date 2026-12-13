# Overlapping work and interrupted effects

Trace one operation from selection to the last observable effect. Identify
the unit of work, owner, ordering guarantee and durable record of completion.

- Interleave two callers just after both see the same initial state. Locate
  the atomic decision that prevents conflicting writes or duplicate work.
  A read followed by an unconditional write leaves a race. Check whether
  protection spans the actual workers, processes or replicas.
- For a stale plan, recheck target, policy and version at apply time. Use the
  existing atomic guard. Reconcile intervening changes before retrying.
- Compare failure before an effect, lost acknowledgement after success and
  retry after restart. Check how retries identify the same operation, how
  partial progress is reconciled and who can compensate irreversible effects.
- For shared work, check that distinct keys can progress independently.
  Follow failure, timeout and cancellation through cleanup. One cancelled
  waiter may still have peers relying on the same work.

Prefer a controlled interleaving or existing trace to sleep-based timing.
Observe final state and downstream effect count as well as the caller result.
Preserve execution authority and avoid replay against live targets.
