import tempfile
import unittest
from pathlib import Path

from scripts.sync_references import sync


class SharedReferenceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.source = self.root / "src/references/state.md"
        self.source.parent.mkdir(parents=True)
        self.source.write_text("Check old records.\n", encoding="utf-8", newline="\n")
        self.entry = self.root / "skills/example/SKILL.md"
        self.entry.parent.mkdir(parents=True)
        self.link = "[state](references/shared/state.md)"
        self.entry.write_text(self.link, encoding="utf-8")
        self.copy = self.entry.parent / "references/shared/state.md"

    def test_drift_and_standalone_copy(self):
        self.assertEqual(sync(self.root, True), 1)
        self.assertFalse(self.copy.exists())
        self.assertEqual(sync(self.root, False), 0)
        self.assertEqual(self.source.read_bytes(), self.copy.read_bytes())
        self.assertEqual(sync(self.root, True), 0)
        self.copy.write_text("local changes", encoding="utf-8")
        self.assertEqual(sync(self.root, True), 1)
        self.assertEqual(self.copy.read_text(encoding="utf-8"), "local changes")

    def test_validate_before_writing(self):
        for target in ("absent.md", "../escape.md"):
            with self.subTest(target=target):
                self.entry.write_text(self.link + self.link.replace("state.md", target), encoding="utf-8")
                with self.assertRaises(ValueError):
                    sync(self.root, False)
                self.assertFalse(self.copy.exists())

    def test_no_silent_removal(self):
        sync(self.root, False)
        self.entry.write_text("No references", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "obsolete"):
            sync(self.root, False)
        self.assertTrue(self.copy.is_file())

    def test_repository_copies_are_current(self):
        self.assertEqual(sync(Path(__file__).resolve().parents[2], True), 0)
