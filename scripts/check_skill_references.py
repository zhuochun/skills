#!/usr/bin/env python3
"""Check backticked skill references in workflow Markdown and repository guidance."""

import re
from pathlib import Path
from urllib.parse import unquote


SLUG = re.compile(r"\$?[a-z0-9]+(?:-[a-z0-9]+)+", re.IGNORECASE)
INVOCATION = re.compile(r"(?<![\w\\])\$[a-z0-9]+(?:-[a-z0-9]+)+\b", re.IGNORECASE)
CONTRACT_KEY = re.compile(r"[A-Z][A-Z0-9]*-[A-Z]*[0-9][A-Z0-9-]*")
SPAN = re.compile(r"(?<!\x60)(\x60+)(?!\x60)(.+?)(?<!\x60)\1(?!\x60)")
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
DOC_INVOCATION = re.compile(r"(?<![\w\\])\$(?:(?P<namespace>[a-z][a-z0-9-]*):)?(?P<name>[a-z0-9]+(?:-[a-z0-9]+)+)\b", re.IGNORECASE)
LINK = re.compile(r"\[([^]\n]+)\]\(([^()\s]+)\)")
ROOT_DOCS = ("README.md", "CONTRIBUTING.md", "WRITE_SKILL.md")
NAME = re.compile(r"^name:[ \t]*([a-z0-9]+(?:-[a-z0-9]+)*)[ \t]*$", re.MULTILINE)

# External skill explicitly used by the repository authoring workflow.
EXTERNAL_SKILLS = {"skill-creator"}

# Hyphenated non-skill literals allowed only in their owning Markdown file.
LITERALS = {
    "engineering-learning/references/environment/renewal.md": {"no-op", "task-local"},
    "autonomous-delivery/references/exposure/controlled-release-design.md": {"opt-in"},
    "decision-facilitation/references/priorities/guide.md": {"discovery-needed"},
    "technical-writing/references/slop-language-watchlists.md": {
        "cutting-edge", "ever-evolving", "game-changer", "must-visit",
        "state-of-the-art", "world-class",
    },
}


def prose_lines(text, *, text_examples=False):
    """Yield numbered prose lines, excluding frontmatter and optionally including text examples."""
    parts = text.splitlines()
    start = 0
    if parts and parts[0].strip() == "---":
        start = next((i + 1 for i, line in enumerate(parts[1:], 1)
                      if line.strip() == "---"), 0)
    fence = ""
    example = False
    for number, line in enumerate(parts[start:], start + 1):
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = ""
                example = False
            elif example:
                yield number, line, True
            continue
        if marker:
            fence = marker[1]
            example = text_examples and marker[2].strip() == "text"
            continue
        yield number, line, False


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
        for number, line, _ in prose_lines(path.read_text(encoding="utf-8")):
            where = f"skills/{rel}:{number}"
            for _, href in LINK.findall(line):
                target = unquote(href.split("#", 1)[0])
                if not target or target.startswith(("https://", "http://")):
                    continue
                resolved = (path.parent / target).resolve()
                package = (skills / Path(rel).parts[0]).resolve()
                if not resolved.is_relative_to(package) or not resolved.is_file():
                    problems.append(f"{where}: missing or nonlocal skill file '{target}'")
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


def check_docs(root):
    # Current guidance only; do not treat historical evaluation records as guides.
    skills = {entry.parent.name for entry in (root / "skills").glob("*/SKILL.md")}
    packages = {path.stem for path in (root / "install" / "packages").glob("*.txt")}
    targets = {f"{scope}-{host}" for scope in ("user", "project")
               for host in ("agents", "codex", "claude")}
    docs = [root / name for name in ROOT_DOCS if (root / name).is_file()]
    docs += sorted((root / "docs").rglob("*.md"))
    issues, verified = [], 0
    for path in docs:
        rel = path.relative_to(root).as_posix()
        placeholders = {"skill-name"} if rel == "WRITE_SKILL.md" else set()
        literals = {
            "WRITE_SKILL.md": {"talks-and-articles"},
            "docs/installation.md": packages | targets,
        }.get(rel, set())
        for number, line, example in prose_lines(path.read_text(encoding="utf-8"), text_examples=True):
            where = f"{rel}:{number}"
            for inv in DOC_INVOCATION.finditer(line):
                name, namespace = inv["name"], inv["namespace"]
                if namespace not in (None, "bicrement") or name not in skills | EXTERNAL_SKILLS | placeholders:
                    issues.append(f"{where}: unknown skill invocation '{inv[0]}'")
                elif name not in placeholders:
                    verified += 1
            if example:
                continue
            for span in SPAN.finditer(line):
                token = span[2].strip()
                if token.startswith("$") or not SLUG.fullmatch(token) or CONTRACT_KEY.fullmatch(token):
                    continue
                if token in skills | EXTERNAL_SKILLS:
                    verified += 1
                elif token not in literals | placeholders:
                    issues.append(f"{where}: unknown skill reference '{token}'")
            for link in LINK.finditer(line):
                label, href = link.groups()
                target = unquote(href.split("#", 1)[0].split("?", 1)[0])
                if not target or re.match(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|/)", target):
                    continue
                resolved = (path.parent / target).resolve()
                if not resolved.exists():
                    issues.append(f"{where}: missing local link target '{target}'")
                if resolved.is_relative_to(root / "skills") and resolved != root / "skills":
                    owner = resolved.relative_to(root / "skills").parts[0]
                    name = label.strip().strip(chr(96))
                    if name in skills and name != owner:
                        issues.append(f"{where}: skill link '{name}' points to '{owner}'")
    return issues, verified


def main():
    root = Path(__file__).resolve().parents[1]
    problems, count = check(root / "skills")
    doc_problems, doc_count = check_docs(root)
    problems.extend(doc_problems)
    if problems:
        print("\n".join(problems))
        return 1
    print(f"Verified {count} references in skills and {doc_count} in documentation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
