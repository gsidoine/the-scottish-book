"""Dependency-free checks for the research catalogue.

Run: python -m unittest discover -s tests -v
"""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from generate_catalog import (generate, dossier_views, README, BROWSER_DATA,  # noqa: E402
                              BROWSER_CURATION, public_summary_views, render_readme_summary)


class CatalogueTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data" / "problems.json").read_text(encoding="utf-8"))
        cls.problems = cls.data["problems"]

    def test_consecutive_unique_ids(self):
        ids = [r["id"] for r in self.problems]
        self.assertEqual(ids, [f"P{i:03d}" for i in range(1, len(ids) + 1)])
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(ids), 25, "Previously catalogued problem IDs must be preserved")

    def test_every_problem_has_a_dossier_and_sources(self):
        required = {"id", "title", "area", "file", "question", "status",
                    "novelty", "result", "verification", "sources"}
        for r in self.problems:
            with self.subTest(problem=r["id"]):
                self.assertTrue(required.issubset(r))
                self.assertTrue((ROOT / r["file"]).is_file())
                self.assertNotIn("priority", r)
                self.assertNotIn("portfolio_tier", r)
                self.assertGreater(len(r["question"]), 20)
                self.assertGreaterEqual(len(r["sources"]), 1)
                self.assertEqual(
                    sorted(s["name"] for s in r["sources"]),
                    sorted(set(s["name"] for s in r["sources"])))
                for source in r["sources"]:
                    self.assertRegex(source["url"], r"^https://")

    def test_explicit_quality_statuses(self):
        allowed = {"candidate", "reframe", "needs specification", "proved internally", "known result", "disproved"}
        for r in self.problems:
            self.assertIn(r["status"], allowed)

    def test_generated_views_current(self):
        readme, browser, curation = generate()
        self.assertEqual(README.read_text(encoding="utf-8"), readme)
        self.assertEqual(BROWSER_DATA.read_text(encoding="utf-8"), browser)
        self.assertEqual(BROWSER_CURATION.read_text(encoding="utf-8"), curation)

    def test_public_summary_views_current(self):
        for path, generated in public_summary_views(self.problems):
            with self.subTest(path=str(path)):
                self.assertEqual(path.read_text(encoding="utf-8"), generated)

    def test_public_summaries_follow_new_entry_and_status_change(self):
        records = [dict(p) for p in self.problems]
        n = len(records) + 1
        last = f"P{n:03d}"
        candidate = next(p for p in records if p["status"] == "candidate")
        candidate["status"] = "proved internally"
        records.append({"id": last, "status": "proved internally"})
        proved = sum(p["status"] == "proved internally" for p in records)
        readme = render_readme_summary(README.read_text(encoding="utf-8"), records)
        self.assertIn(f"**{n} numbered research entries (P001–{last})**", readme)
        self.assertIn(f"all {n} entries**", readme)
        self.assertIn(f"| Proved internally | {proved} (", readme)
        proof_row = next(line for line in readme.splitlines()
                         if line.startswith("| Proved internally |"))
        self.assertIn(candidate["id"], proof_row)
        self.assertIn(last, proof_row)
        views = {path.relative_to(ROOT).as_posix(): content
                 for path, content in public_summary_views(records)}
        self.assertIn(f"**{n} current research entries**", views["docs/README.md"])
        self.assertIn(f"P001–{last}", views["docs/index.html"])
        for relative in ("audits/README.md", "literature-audits/README.md"):
            self.assertIn(f"{n} numbered entries", views[relative])
        self.assertIn("P001–P046", views["audits/README.md"])

    def test_every_dossier_summary_matches_canonical_data(self):
        views = list(dossier_views())
        self.assertEqual(len(views), len(self.problems))
        for path, generated in views:
            with self.subTest(dossier=str(path)):
                self.assertEqual(path.read_text(encoding="utf-8"), generated)

    def test_current_public_links_use_renamed_repository(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertTrue(readme.startswith("# The Scottish Book"))
        for path in [ROOT / "docs" / "index.html", ROOT / "docs" / "README.md"]:
            text = path.read_text(encoding="utf-8")
            self.assertIn("the-scottish-book", text)
            self.assertNotIn("meta-erdos", text)

    def test_single_contiguous_table(self):
        readme = README.read_text(encoding="utf-8")
        marker = readme.split("<!-- CATALOG:START -->", 1)[1].split(
            "<!-- CATALOG:END -->", 1)[0]
        rows = [ln for ln in marker.splitlines() if ln.startswith("|")]
        self.assertEqual(len(rows), len(self.problems) + 2)
        self.assertEqual(sum(1 for ln in rows if re.match(r"^\| \[P\d{3}\]", ln)), len(self.problems))


if __name__ == "__main__":
    unittest.main()
