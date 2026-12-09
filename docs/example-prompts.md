# Example prompts

Pick one, then replace the subject, evidence, and limits with your own. Say
whether you want a read-only result or an authorized change. If installed
through the Codex plugin, use the `bicrement` namespace as in the first example.

## Orient to a service

```text
Use $bicrement:software-system-mapping to trace one merchant order from
submission to fulfillment. Show the key files, data and service boundaries,
and one failure path. Separate confirmed behavior from gaps. Do not edit files.
```

## Examine a risk before a handover

```text
Use $software-risk-assessment to assess whether the new on-call team can detect
and contain a backlog before users are affected. Trace the operating and
recovery paths, call out what the current evidence cannot prove, and name one
check and its owner. Do not treat this as handover approval.
```

## Diagnose then fix a regression

```text
Use $autonomous-delivery to fix duplicate saves in this repo. Reproduce or
otherwise establish the cause before editing. Keep this repair within the
existing save contract. Add a check that fails on duplicate writes, run it
through the actual save path, and tell me what remains unverified. Do not deploy.
```

## Test an idea without committing to production behavior

```text
Use $disposable-prototyping to test whether users can recover a lost edit.
Build the smallest runnable prototype that exercises edit, failure, retry,
and reset. Give me one way to run it and tell me what the result cannot prove.
Leave production behavior alone.
```

## Improve the repo's agent workflow

```text
Use $agentic-environment-engineering to retrofit the path for a small bug fix.
Start with one recent example. Find where an agent missed a source of truth
or got weak feedback. Make the smallest supported improvement, then walk the
same path again. Keep other setup and workflows unchanged.
```

## Independently challenge a proposed change

```text
Use $specification-review on the attached import specification. Find ambiguity
around retries, duplicates, and partial failure. Give each finding a concrete
case that two implementers might handle differently. Do not rewrite or
approve the specification.
```

See the [catalog](catalog.md) for other starting points or the
[composition guide](composition-guide.md) for multi-skill work.
