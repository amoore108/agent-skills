import tempfile
import unittest
from pathlib import Path

from skills.council.scripts.ranking import archive, ballot, labels, results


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

    def critique(self, author, order):
        text = "Checked the evidence."
        if order:
            text += "\nFINAL RANKING: " + ", ".join(order)
        ballot(text, author, [p.stem for p in (self.run / "stage1").glob("*.md")])
        (self.run / "stage2" / f"{author}.md").write_text(text)

    def test_five_reviewers(self):
        authors = labels(5)
        self.assertCountEqual(authors, "ABCDE")
        self.reviews(authors)
        for author in authors:
            self.critique(author, "ABCDE".replace(author, ""))
        self.assertEqual(results(self.run)["scores"],
                         {"A": 10, "B": 7.5, "C": 5, "D": 2.5, "E": 0})

    def test_two_reviews_keep_critiques_without_scores(self):
        self.reviews("AB")
        for author in "AB":
            self.critique(author, "")
        self.assertEqual(results(self.run), {"total": 2, "scores": {}})

    def test_failed_reviewer_does_not_count(self):
        self.reviews("ACD")
        self.critique("A", "CD")
        self.critique("C", "DA")
        self.critique("D", "AC")
        self.assertEqual(results(self.run), {"total": 3, "scores": dict.fromkeys("ACD", 5)})

    def test_bad_ballots_excluded_and_retry_accepted(self):
        self.reviews("ABC")
        for order in ("BB", "BA", "BD", "B", ""):
            with self.subTest(order=order), self.assertRaises(ValueError):
                self.critique("A", order)
        self.assertEqual(results(self.run)["scores"], {})
        self.critique("A", "BC")
        self.assertEqual(results(self.run)["scores"], {"A": None, "B": 10, "C": 0})

    def test_chair_failure_preserves_originals_without_a_score(self):
        self.reviews("AB")
        self.critique("A", "")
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
