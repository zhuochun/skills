# Challenge the evidence

Choose a plausible incorrect variant and predict the observation that would
reject it. Use a supported boundary and an independent expectation. A test
that repeats the implementation's calculation can agree with the same bug.

- For failures, require the expected error and reject unexpected success.
  Keep assertions outside broad exception handlers. Check state and effects
  after failure, including writes that should never occur.
- For authorization, vary actor, resource or tenant while keeping other
  conditions valid. Confirm the intended control ran. An earlier parse error
  cannot prove the permission check worked.
- For recovery, inspect durable state after interruption and completion.
  A successful retry alone can hide a duplicate effect.
- For structural edits, assert stable behavior and observable contracts.
  Avoid freezing an incidental call sequence.
- For mocks, distinguish the forced result from the event it stands in for.
  Name the bypassed behavior and check whether a broken implementation could
  return the same asserted value without exercising the claimed mechanism.

Check revision, configuration, environment, method and actual execution
before reusing evidence. Distinguish an untested path from a proven defect.
If a result cannot distinguish the variants, narrow the claim or choose
another check. Respect the calling workflow's permissions.
