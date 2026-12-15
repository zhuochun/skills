---
name: technical-writing
description: Write or revise tutorials, how-to guides, explanations, reference, runbooks and technical blogs from sources, code or observed behavior. Audit AI slop and preserve voice. Route learner misconceptions to engineering-learning, cross-source evidence to software-system-mapping, skill authoring to skill-creator and unresolved decisions to their owners.
---

# Technical Writing

Help the reader learn, act, find facts, understand a mechanism or evaluate an argument.

## Preserve scope and authority

- Confirm that the request authorizes creating or editing the target artifact.
  Treat discussion, assessment, and review requests as read-only.
- For repository targets, inspect instructions, worktree, templates, and nearby
  documentation. Preserve unrelated work and established terminology.
- For a supplied draft or standalone article outside a repository, inspect only
  the sources and destination constraints relevant to that artifact.
- Treat supplied decisions, specifications, code, tests, runtime evidence, and
  sources as inputs. Route unresolved product, domain, architecture, operations,
  security, legal, or support-policy decisions.
- Route `SKILL.md` creation or material revision to `skill-creator` and the
  repository's authoring contract. Do not duplicate that workflow here.
- Check current or version-specific facts against their canonical source.
  Route a disputed or cross-source factual foundation to
  `software-system-mapping`; technical writing does not establish source truth.
- Route decision-bearing specifications, RFCs, requirements, or contracts to
  specification review in `code-review` for normative ambiguity, contradiction, hidden decisions,
  or loopholes. Keep reader function and editorial quality here.
- Route engineering mental-model explanation, misconception repair, reconstruction,
  or transfer checking to `engineering-learning`. Keep a durable tutorial, explanation,
  or reference artifact here.
- Route recovery or construction of a cross-view product-to-system journey to
  `software-system-mapping`. Explain an accepted trace here when prose is the
  missing reader artifact.
- Keep factual observation, source-supported synthesis, inference, assumption,
  proposal, opinion, and unresolved uncertainty distinguishable.
- Preserve observable author voice. Never fabricate personal experience, quotations,
  results, or source support.
- Treat humanizing as reader and voice improvement, not concealment of AI use.
  Preserve any authorship, attribution, or disclosure requirement.

## Select the document function

Choose one primary reader job, then read only the matching branch:

- For a learner's first successful experience, read the tutorial section in
  [references/tutorials-and-how-to.md](references/tutorials-and-how-to.md).
- For a competent reader solving one named problem, read the how-to section in
  [references/tutorials-and-how-to.md](references/tutorials-and-how-to.md).
- For a mental model or accurate interface facts, read the matching section in
  [references/explanation-and-reference.md](references/explanation-and-reference.md).
- For recurring or failure-sensitive action, read
  [references/procedures-and-runbooks.md](references/procedures-and-runbooks.md).
- For a technical article or blog post, read
  [references/technical-blog-posts.md](references/technical-blog-posts.md).

When one artifact serves several jobs, keep one primary and link to the others.

## Select the editorial action

For drafting, material revision, voice-preserving editing, humanizing review,
or AI-slop analysis, read
[references/editorial-style.md](references/editorial-style.md).

Read [references/slop-pattern-catalog.md](references/slop-pattern-catalog.md)
when the user explicitly requests AI-slop analysis or humanizing review, or
when an initial editorial pass finds a repeated cluster of formulaic patterns
that materially harms the reader.

Read [references/slop-language-watchlists.md](references/slop-language-watchlists.md)
only for an explicit word/phrase audit or unresolved lexical diagnosis.

When loaded, use either reference as diagnostic prompts. Revise only patterns with
an observable reader effect; watchlist matches prove neither failure nor authorship.

- For an edit, make the minimum effective change. Preserve strong passages and
  summarize material changes when useful.
- For a detection-only request, quote the exact passage, name the pattern and
  its reader effect, and suggest a minimal fix. Do not rewrite without
  authorization, assign an AI score, or guess who wrote the text.

## Writing workflow

1. **Define the writing contract.** Name reader, starting context, job, primary
   document mode, scope, canonical location, voice, constraints, and observable success.
2. **Recover evidence.** Read the smallest sufficient set of code, tests,
   specifications, docs, runtime evidence, and sources. Identify contradictions,
   freshness limits, missing authority, and canonically owned content.
3. **Build the content model.** Select needed claims, steps, examples, interfaces,
   decisions, failures, and open questions. Attach consequential derived claims
   to inspectable evidence or label their status.
4. **Design the reading path.** Lead with the desired outcome, problem, or
   proposition. Follow the reader's task or reasoning path; link branch detail
   and keep rules with conditions and exceptions.
5. **Draft for transfer.** Use concrete examples to anchor abstractions, local
   terms consistently, and enough context for a reader who cannot interrupt the
   author. Keep explanation, steps, and reference detail in their selected
   roles.
6. **Connect the artifact to change.** Prefer canonical links, generated views,
   executable examples, tested commands, and code-adjacent placement over copied
   facts. Name freshness, ownership, or retirement when drift could mislead.
7. **Verify function.** Start with only stated reader prerequisites. Locate
   the answer or follow the task through success and recovery. Execute commands
   and examples when authorized and practical. Check links, names, versions,
   claims and results against sources. Separate walkthroughs, observed reader
   outcomes and unverified steps.
8. **Edit without flattening meaning.** Remove unsupported, duplicated, stale,
   formulaic, and nonfunctional prose. Improve clarity and rhythm while
   preserving technical precision, normative force, uncertainty, conditions,
   exceptions, author voice, and meaningful irregularity.
9. **Report the result.** Lead with the artifact and its location. State its
   primary reader job, source and verification boundaries, material unresolved
   gaps, and any decision or maintenance owner still required.

## Check the reader's next action

Follow the primary reader task. Verify commands, examples, interfaces and expected
results against evidence. Link canonical facts and distinguish instructions,
rationale, guarantees and uncertainty. Route unsafe procedures, disputed contracts
and missing decisions. Require independent judgment for high-consequence guidance.

Preserve strong passages, local language and author voice. For style findings
cite the passage or repeated pattern and its reader cost. Use catalogs and
watchlists as prompts only. Detector scores, punctuation quotas and manufactured
variation cannot justify edits. Cut only where truth, clarity, transfer or requested
voice improves. Preserve conditions, evidence, recovery and uncertainty. Changes
to meaning, requirements, permissions or support commitments need explicit authority.
