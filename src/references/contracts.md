# Readers, writers and existing state

Find the supported versions, defaults and consumers at the changed boundary.
Look beyond the nearest caller to persisted jobs, exports, configuration and
external clients. Separate known consumers from unknown coverage.

- Compare old and new readers against old and new writes wherever versions
  can coexist, including during rollback. Check rejected inputs and silent
  reinterpretation. Reverting code may leave incompatible writes behind.
- Trace missing, null, default and unknown values through parsing, storage
  and output. When absence uses a distinct internal marker, evaluate the
  marker and a stored null separately. Check for both leaked internal values
  and discarded valid data.
- Find the historical signal that distinguishes states with different
  obligations. If it is unavailable, identify the missing rule or evidence.
  Preserve established behavior pending an accountable decision.
- For backfills check concurrent writes, partial batches, retry safety,
  verification of the final population and recovery. Require evidence that
  old readers and writers have retired before removing support.

Test the smallest relevant version pair with a representative existing
record and a fresh one. Report which combinations remain unverified.
A local schema check alone cannot establish compatibility for external users.
