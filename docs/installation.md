# Install Bicrement skills

Choose one installation route per target to avoid duplicate entries.

| You want | Use |
| --- | --- |
| One or a few skills in a supported agent | `npx skills add zhuochun/skills --skill software-system-mapping`. Add `--global` for a user-scoped install; use `--list` to browse. |
| The full collection in Codex | Run `codex plugin marketplace add zhuochun/skills`, restart Codex, then install **bicrement** in the Plugins Directory. To test a local checkout, use `codex plugin marketplace add .` instead. |
| A package, project-specific install, or live links | Clone `https://github.com/zhuochun/skills.git` and use the repository installer below. |

Use explicit invocation for your first task. Standalone installs use the skill
name, such as `$software-system-mapping`; the Codex plugin uses
`$bicrement:software-system-mapping`.

## Repository installer

Clone and enter the checkout first:

```sh
git clone https://github.com/zhuochun/skills.git
cd skills
```

With no arguments, either installer is interactive.

```sh
sh install/install.sh --list
sh install/install.sh --package dev-base-profile --target user-agents
```

```powershell
.\install\install.ps1 -List
.\install\install.ps1 -Package dev-base-profile -Target user-agents
```

Use `--skill` / `-Skill` for one skill, or `--package` / `-Package` for
a package. Use `--dry-run` / `-DryRun` to preview installation or removal.

| Target | Destination |
| --- | --- |
| `user-agents`, `user-codex`, `user-claude` | `$HOME/.agents/skills`, `$HOME/.codex/skills`, `$HOME/.claude/skills` |
| `project-agents`, `project-codex`, `project-claude` | Same subdirectories under an existing project root; pass `--project-root` / `-ProjectRoot`. |
| `custom` | Pass the final skills directory with `--target-dir` / `-TargetDirectory`. |

On Windows, use `-LinkType Junction` if symbolic-link privileges are not available.

## Which package?

| Package | Choose it for |
| --- | --- |
| [`core-profile`](../install/packages/core-profile.txt) | Three entry points for a known change, an unexplained failure or a read-only diff review. Each includes its own checklists. |
| [`dev-base-profile`](../install/packages/dev-base-profile.txt) | Repository setup and routine software change, from diagnosis to verification. |
| [`dev-profile`](../install/packages/dev-profile.txt) | Broader design, delivery, release, and operational feedback. |
| [`product-bundles`](../install/packages/product-bundles.txt) | Product opportunities and domain framing. |
| [`operational-bundles`](../install/packages/operational-bundles.txt) | Service ownership, operations, and incident work. |
| [`leadership-bundles`](../install/packages/leadership-bundles.txt) | Technical leadership, decisions, coordination, and growth. |
| [`security-bundles`](../install/packages/security-bundles.txt) | Secure design, implementation, review and verification. |
| `all` | Every current skill. |

Each skill includes its specialist guides and applicable shared checks.
Keep the entire directory when copying a skill. No build or separate
reference package is required. See the [catalog](catalog.md) for the routes.

## Update, diagnose, or remove

For a published Codex plugin install, refresh the marketplace with
`codex plugin marketplace upgrade bicrement` and reinstall the plugin.
For live links, keep the checkout at a stable location and update it with
`git pull`. Run Doctor on each installed target if a skill name or installation
changes. Doctor is read-only: it reports broken or missing links and shows
how to correct them. Reinstalling a package alone does not remove obsolete links.

```sh
sh install/install.sh doctor --target user-agents
sh install/install.sh uninstall --skill software-system-mapping --target user-agents --dry-run
```

```powershell
.\install\install.ps1 -Action Doctor -Target user-agents
.\install\install.ps1 -Action Uninstall -Skill software-system-mapping -Target user-agents -DryRun
```

Review the preview before removing `--dry-run` / `-DryRun`. The installer
removes only selected links pointing to this checkout; it leaves ordinary files,
directories, and links from other sources untouched. Package uninstall uses the
current manifest; use Doctor's explicit-skill commands for obsolete links.
