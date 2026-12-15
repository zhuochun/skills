# Workload and cost

Recover bounds from the affected operation. Separate measured values,
estimates and unknowns. Repository size says little about request volume.

1. Identify the unit of demand and the user-visible limit. Check ordinary and
   credible peak cardinality, request frequency, concurrency and dependency
   limits. Distinguish cold and warm paths.
2. Follow work across the whole request. Count fetched records, transferred
   bytes, retained copies, fanout, retries and repeated calls. Returning one
   page can still require fetching every record.
3. Compare the simplest viable choices under the same ordering, consistency
   and access constraints. Sorting a small bounded list locally may be fine.
   Sorting one page cannot guarantee global ordering.
4. Measure only when uncertainty can change the choice or a claim needs
   validation. Compare like inputs, environment and cache state. For latency,
   separate queue time, downstream waits and local work. A hot frame alone
   cannot establish the cause of a slow request.

Keep the bounded solution when adequate. State what workload would invalidate
the conclusion. Route consequential capacity decisions to
capacity engineering in `software-system-design`.
