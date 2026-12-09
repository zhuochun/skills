#!/usr/bin/env python3
"""Check backticked skill references in the skill catalog's Markdown prose."""

import re
from pathlib import Path


SLUG = re.compile(r"\$?[a-z0-9]+(?:-[a-z0-9]+)+", re.IGNORECASE)
INVOCATION = re.compile(r"(?<![\w\\])\$[a-z0-9]+(?:-[a-z0-9]+)+\b", re.IGNORECASE)
CONTRACT_KEY = re.compile(r"[A-Z][A-Z0-9]*-[A-Z]*[0-9][A-Z0-9-]*")
SPAN = re.compile(r"(?<!\x60)(\x60+)(?!\x60)(.+?)(?<!\x60)\1(?!\x60)")
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
NAME = re.compile(r"^name:[ \t]*([a-z0-9]+(?:-[a-z0-9]+)*)[ \t]*$", re.MULTILINE)

# External skill explicitly used by the repository authoring workflow.
EXTERNAL_SKILLS = {"skill-creator"}

# Hyphenated non-skill literals allowed only in their owning Markdown file.
LITERALS = {
    "agentic-environment-engineering/references/renewal.md": {"no-op", "task-local"},
    "controlled-release-design/references/controlled-release-design.md": {"opt-in"},
    "product-opportunity-prioritization/SKILL.md": {"discovery-needed"},
    "technical-writing/references/slop-language-watchlists.md": {
        "cutting-edge", "ever-evolving", "game-changer", "must-visit",
        "state-of-the-art", "world-class",
    },
}


def prose_lines(text):
    """Yield numbered prose lines, excluding leading frontmatter and code fences."""
    parts = text.splitlines()
    start = 0
    if parts and parts[0].strip() == "---":
        start = next((i + 1 for i, line in enumerate(parts[1:], 1)
                      if line.strip() == "---"), 0)
    fence = ""
    for number, line in enumerate(parts[start:], start + 1):
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = ""
            continue
        if marker:
            fence = marker[1]
            continue
        yield number, line


def check(skills):
    """Return problems and the number of verified repository or external references."""
    problems, verified = [], 0
    catalog = set()
    entries = sorted(skills.glob("*/SKILL.md"))
    if not entries:
        return ["skills: no SKILL.md entries found"], 0
    for entry in entries:
        source = entry.read_text(encoding="utf-8")
        fields = source.split("---", 2)
        match = NAME.search(fields[1]) if len(fields) == 3 and fields[0] == "" else None
        name = entry.parent.name
        if not match or match[1] != name:
            problems.append(f"skills/{name}/SKILL.md: frontmatter name must match directory '{name}'")
        else:
            catalog.add(name)
    for path in sorted(skills.rglob("*.md")):
        rel = path.relative_to(skills).as_posix()
        for number, line in prose_lines(path.read_text(encoding="utf-8")):
            where = f"skills/{rel}:{number}"
            for invocation in INVOCATION.finditer(line):
                problems.append(f"{where}: '{invocation[0]}' uses $ in prose; cite the skill without $")
            for span in SPAN.finditer(line):
                token = span[2].strip()
                if token.startswith("$") or not SLUG.fullmatch(token) or CONTRACT_KEY.fullmatch(token):
                    continue
                if token in catalog or token in EXTERNAL_SKILLS:
                    verified += 1
                elif token not in LITERALS.get(rel, ()):
                    problems.append(f"{where}: unknown skill reference '{token}'")
    return problems, verified


def main():
    root = Path(__file__).resolve().parents[1]
    problems, count = check(root / "skills")
    if problems:
        print("\n".join(problems))
        return 1
    print(f"Verified {count} skill references in Markdown prose.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
