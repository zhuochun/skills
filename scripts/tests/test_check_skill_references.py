import tempfile
import unittest
from pathlib import Path

from scripts.check_skill_references import check, check_docs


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
        self.write("engineering-learning/references/environment/renewal.md", "@no-op@")
        self.write("source-skill/references/guide.md", "@no-op@")
        errors, _ = check(self.skills)
        self.assertEqual(len(errors), 1)
        self.assertIn("source-skill/references/guide.md:1", errors[0])

    def test_guide_must_ship_in_the_same_package(self):
        self.write("source-skill/references/guide.md",
                   "[local](../SKILL.md) [missing](gone.md) "
                   "[neighbor](../../disposable-prototyping/SKILL.md)")
        errors, _ = check(self.skills)
        self.assertEqual(len(errors), 2)
        self.assertIn("gone.md", errors[0])
        self.assertIn("disposable-prototyping", errors[1])

    def test_frontmatter_and_directory_must_agree(self):
        self.write("source-skill/SKILL.md", "---\nname: wrong-skill\n---\n")
        errors, _ = check(self.skills)
        self.assertEqual(len(errors), 1)
        self.assertIn("frontmatter name must match directory 'source-skill'", errors[0])


class DocumentationReferenceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.write("skills/disposable-prototyping/SKILL.md", "")
        self.write("skills/source-skill/SKILL.md", "")

    def write(self, relative, contents):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(contents.replace("@", chr(96)), encoding="utf-8")

    def test_readme_link_and_codex_text_example(self):
        self.write("README.md", "Start with [@source-skill@](skills/source-skill/).")
        self.write("docs/examples.md",
                   "@@@text\nUse $bicrement:disposable-prototyping.\n@@@")
        self.assertEqual(check_docs(self.root), ([], 2))

    def test_old_prose_name_and_example_are_rejected(self):
        self.write("docs/examples.md",
                   "Use @prototype-to-learn@.\n"
                   "@@@text\nUse $bicrement:prototype-to-learn.\n@@@")
        errors, _ = check_docs(self.root)
        self.assertEqual(len(errors), 2)
        self.assertIn("docs/examples.md:1: unknown skill reference", errors[0])
        self.assertIn("docs/examples.md:3: unknown skill invocation", errors[1])

    def test_wrong_target_and_missing_link_are_rejected(self):
        self.write("README.md",
                   "[@source-skill@](skills/disposable-prototyping/)\n"
                   "[Old skill](skills/prototype-to-learn/)\n")
        errors, _ = check_docs(self.root)
        self.assertEqual(len(errors), 2)
        self.assertIn("points to 'disposable-prototyping'", errors[0])
        self.assertIn("missing local link target", errors[1])

    def test_unrelated_namespace_and_historical_eval_markdown(self):
        self.write("README.md", "Use @$other:disposable-prototyping@.")
        self.write("evals/report.md", "@prototype-to-learn@")
        errors, _ = check_docs(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("$other:disposable-prototyping", errors[0])
