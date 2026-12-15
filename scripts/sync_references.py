"""Copy direct links to shared checklists into standalone skill packages."""
import argparse
import re
from pathlib import Path

LINK = re.compile(r"\]\(references/shared/([a-z0-9-]+\.md)\)")


def sync(root, check):
    sources = root / "src/references"
    entries = sorted((root / "skills").glob("*/SKILL.md"))
    if not entries or not sources.is_dir():
        raise ValueError("Missing skill tree or shared source directory")
    expected = {}
    for entry in entries:
        folder = entry.parent / "references/shared"
        if folder.resolve() != folder:
            raise ValueError(f"Linked output directory: {folder}")
        body = entry.read_text(encoding="utf-8")
        names = LINK.findall(body)
        if body.count("references/shared/") != len(names):
            raise ValueError(f"Malformed shared link in {entry}")
        for name in names:
            source = sources / name
            if source.resolve() != source or not source.is_file():
                raise ValueError(f"Missing or linked source: {source}")
            content = source.read_text(encoding="utf-8")
            if not content.strip() or "](" in content:
                raise ValueError(f"Expected standalone prose: {source}")
            expected[folder / name] = content

    existing = set((root / "skills").glob("*/references/shared/*"))
    stale = existing - expected.keys()
    if stale:
        raise ValueError(f"Review obsolete copies before removal: {sorted(stale)}")
    unused = {p.name for p in sources.glob("*.md")} - {p.name for p in expected}
    if unused:
        raise ValueError(f"Unreferenced sources: {sorted(unused)}")
    changed = []
    for path, content in expected.items():
        if path.resolve() != path or path.is_symlink():
            raise ValueError(f"Linked output: {path}")
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            changed.append(path)
    for path in changed:
        print(path.relative_to(root))
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected[path], encoding="utf-8", newline="\n")
    return int(check and bool(changed))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report drift without writing")
    try:
        raise SystemExit(sync(Path(__file__).resolve().parents[1], parser.parse_args().check))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
