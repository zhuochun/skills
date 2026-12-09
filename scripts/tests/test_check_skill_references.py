import tempfile
import unittest
from pathlib import Path

from scripts.check_skill_references import check


class SkillReferenceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.skills = Path(temp.name)
        for name in ("source-skill", "disposable-prototyping"):
            self.write(f"{name}/SKILL.md", f"---\nname: {name}\n---\n")

    def write(self, relative, contents):
        path = self.skills / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(contents.replace("@", chr(96)), encoding="utf-8")

    def test_known_and_external_names(self):
        self.write("source-skill/references/guide.md",
                   "Route to @disposable-prototyping@ or @skill-creator@; preserve @JNY-B01@.")
        self.assertEqual(check(self.skills), ([], 2))

    def test_stale_typo_and_dollar_fail_with_line_number(self):
        self.write("source-skill/references/guide.md",
                   "Route to @prototype-to-learn@.\n"
                   "Also @disposible-prototyping@ or @$disposable-prototyping@.")
        errors, count = check(self.skills)
        self.assertEqual(count, 0)
        self.assertEqual(len(errors), 3)
        self.assertIn("guide.md:1: unknown skill reference 'prototype-to-learn'", errors[0])
        self.assertIn("guide.md:2: unknown skill reference 'disposible-prototyping'", errors[2])
        self.assertIn("guide.md:2: '$disposable-prototyping' uses $ in prose", errors[1])

    def test_dollar_marker_outside_backticks_also_fails(self):
        self.write("source-skill/references/guide.md", "Route to $disposable-prototyping.")
        errors, _ = check(self.skills)
        self.assertEqual(len(errors), 1)
        self.assertIn("guide.md:1: '$disposable-prototyping' uses $ in prose", errors[0])

    def test_code_fences_are_not_prose(self):
        self.write("source-skill/references/guide.md",
                   "@@@text\n@prototype-to-learn@\n@@@\n"
                   "~~~\n@$disposable-prototyping@\n~~~\n"
                   "Route to @@disposable-prototyping@@.")
        self.assertEqual(check(self.skills), ([], 1))

    def test_literal_exception_is_scoped(self):
        self.write("agentic-environment-engineering/references/renewal.md", "@no-op@")
        self.write("source-skill/references/guide.md", "@no-op@")
        errors, _ = check(self.skills)
        self.assertEqual(len(errors), 1)
        self.assertIn("source-skill/references/guide.md:1", errors[0])

    def test_frontmatter_and_directory_must_agree(self):
        self.write("source-skill/SKILL.md", "---\nname: wrong-skill\n---\n")
        errors, _ = check(self.skills)
        self.assertEqual(len(errors), 1)
        self.assertIn("frontmatter name must match directory 'source-skill'", errors[0])
