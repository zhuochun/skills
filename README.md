# Bicrement 2.0

Choose one of [eight workflows](docs/catalog.md) to understand, decide,
design, change, diagnose, review, deliver or learn. Live incident response
and technical writing have dedicated entries. Each installation includes
the specialist guides its workflow can open. No build step is needed.

## Install and try one skill

**One skill across supported agents:**

```sh
npx skills add zhuochun/skills --skill software-system-mapping
```

**The full collection in Codex:**

```sh
codex plugin marketplace add zhuochun/skills
```

Restart Codex, then install **bicrement** from the Plugins Directory. For
packages, project-scoped installation, or live links to a checkout, use the
[installation guide](docs/installation.md).

Try this on a repo you want to understand before touching:

```text
Use $software-system-mapping to trace one checkout request from entry point
to its final state change. Show the key files and dependencies, distinguish
confirmed steps from gaps, and do not modify the repository.
```

For the Codex plugin, invoke the same skill as `$bicrement:software-system-mapping`.
For directly installed skills, use the unprefixed name after the dollar sign.

## Best practices

- **Pick one starting skill.** Check the [catalog](docs/catalog.md) for the
  skill that owns the next decision or output. A small task rarely needs a chain.
- **Give it a boundary and a result.** Say what to inspect, what evidence is
  available, what a useful result looks like, and whether changes are authorized.
- **Verify what matters.** Ask for a check that can fail if the claim is wrong.
  For consequential changes, keep independent review and release decisions separate.

Use [copyable prompts](docs/example-prompts.md) for your first tasks, the
[composition guide](docs/composition-guide.md) when a second skill is needed,
and [skill boundaries](docs/skill-boundaries.md) when two skills look similar.
To contribute, see [CONTRIBUTING.md](CONTRIBUTING.md).
