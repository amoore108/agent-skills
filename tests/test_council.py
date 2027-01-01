import tempfile
import unittest
from pathlib import Path

from skills.council.scripts.transcript import archive, labels


class CouncilTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.run = Path(folder.name)
        for stage in ("stage1", "stage2"):
            (self.run / stage).mkdir()

    def reviews(self, authors):
        for author in authors:
            (self.run / "stage1" / f"{author}.md").write_bytes(
                f"## Findings\r\nEvidence {author} — keep this.\r\n".encode()
            )

    def critique(self, author):
        (self.run / "stage2" / f"{author}.md").write_text("## Confirmed\nNone")

    def test_labels_are_unique_letters(self):
        for count in range(2, 6):
            with self.subTest(count=count):
                self.assertCountEqual(labels(count), "ABCDE"[:count])

    def test_archive_rejects_unexpected_files(self):
        self.reviews("AB")
        (self.run / "stage1" / "gemini.md").write_text("Named after its model")
        with self.assertRaises(ValueError):
            archive(self.run, self.run)

    def test_chair_failure_preserves_originals_without_a_score(self):
        self.reviews("AB")
        self.critique("A")
        scratch = self.run / "transcript"
        scratch.mkdir()
        archive(self.run, scratch, "Chair timed out twice.")
        report = (scratch / "verdict.md").read_bytes()
        self.assertTrue(report.startswith(b"# No chair verdict\n"))
        self.assertNotIn(b"/10", report)
        for name in ("stage1/A.md", "stage1/B.md", "stage2/A.md"):
            original = (self.run / name).read_bytes()
            self.assertEqual((scratch / name).read_bytes(), original)
            if name.startswith("stage1"):
                self.assertIn(original, report)
