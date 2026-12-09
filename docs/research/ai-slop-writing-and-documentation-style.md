# Editing technical documentation

Use this checklist when revising developer documentation. It preserves the
editorial decision from the July 2026 research; it is not a test of who or what
wrote a document.

## Choose the document's job

Use the [Google developer documentation style guide](https://developers.google.com/style)
as the prose default. It fits technical procedures, reference, code, links,
accessibility, and global readers. Use [Diátaxis](https://diataxis.fr/) to decide
whether the reader needs a tutorial, a how-to, a reference, or an explanation.
Use the project's terminology and constraints when they are more specific.

## Edit in this order

1. **Protect the facts.** Keep exact names, commands, identifiers, qualifiers,
   and source attribution. Distinguish observation, inference, and decision.
   Do not add unsupported examples, claims of importance, or author opinions.
2. **Put the reader's task first.** State the result and prerequisites, then
   give the shortest workable path. Separate optional context and troubleshooting
   into sections the reader can skip on a first pass.
3. **Cut what doesn't help.** Remove repeated conclusions, vague benefits,
   canned transitions, stock endings, and drafting notes. Replace abstractions
   with an observable consequence when the evidence supports one.
4. **Use a consistent, natural voice.** Prefer familiar words, active voice
   where the actor matters, and headings that help the reader find a task.
   Keep technical terms stable. Work from actual author samples when voice
   matters; do not invent anecdotes or enforce a banned-word list.
5. **Check from a cold start.** Try the commands and links, verify outputs and
   recovery steps, and ask whether a new reader can tell when they succeeded.
   Ask for a representative reader's review when errors are costly.

An AI-detector score does not establish authorship or document quality.
Verify the content directly and preserve required disclosure.

## Source notes

- The [Google style highlights](https://developers.google.com/style/highlights)
  are a quick editorial reference. The [Microsoft Learn style guide](https://learn.microsoft.com/en-us/contribute/content/style-quick-start)
  and [Red Hat guide](https://redhat-documentation.github.io/supplementary-style-guide/)
  are useful for their own publishing contexts.
- The [Wikipedia symptom catalog](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
  and community examples such as
  [Humanizer](https://github.com/blader/humanizer/blob/main/SKILL.md) and
  [Stop Slop](https://github.com/hardikpandya/stop-slop) help spot patterns,
  not classify individual authors or establish universal writing rules.
- [Sadasivan et al.](https://arxiv.org/abs/2303.11156) and a
  [NAACL evaluation](https://aclanthology.org/2025.findings-naacl.271/)
  document limitations of detector evaluation. They do not replace a reader
  review or a technical check.
