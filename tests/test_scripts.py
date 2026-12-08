import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import refresh  # noqa: E402

ROW = {"name": "x", "kind": "github", "url": "https://github.com/a/b", "category": "c", "what_it_does": "what it does for people", "caveat": "caveat long enough"}


def repo(**over):
    base = {"full_name": "a/b", "license": {"spdx_id": "MIT"}, "language": "Python", "pushed_at": "2026-01-01T00:00:00Z", "created_at": "2026-01-01T00:00:00Z",
            "stargazers_count": 1, "archived": False, "description": "", "html_url": "https://github.com/a/b"}
    base.update(over)
    return base


class Collect(unittest.TestCase):
    def run_collect(self, row, response):
        orig = refresh.api
        refresh.api = lambda path, auth: response
        try:
            return refresh.collect([row], None)
        finally:
            refresh.api = orig

    def test_licence_note_replaces_custom(self):
        entries, _ = self.run_collect({**ROW, "licence_note": "PolyForm Noncommercial 1.0.0"}, (200, repo(license={"spdx_id": "NOASSERTION"})))
        self.assertEqual(entries[0]["licence"], "PolyForm Noncommercial 1.0.0")

    def test_noassertion_without_a_note_reads_custom(self):
        entries, _ = self.run_collect(ROW, (200, repo(license={"spdx_id": "NOASSERTION"})))
        self.assertEqual(entries[0]["licence"], "custom")

    def test_no_licence_is_stated_plainly(self):
        entries, _ = self.run_collect(ROW, (200, repo(license=None)))
        self.assertEqual(entries[0]["licence"], "none declared")

    def test_licence_note_ignored_when_the_api_knows(self):
        entries, _ = self.run_collect({**ROW, "licence_note": "CC BY 4.0"}, (200, repo()))
        self.assertEqual(entries[0]["licence"], "MIT")

    def test_renamed_repository_is_flagged(self):
        entries, _ = self.run_collect(ROW, (200, repo(full_name="a/renamed")))
        self.assertTrue(entries[0]["moved"])

    def test_case_difference_is_not_a_move(self):
        entries, _ = self.run_collect({**ROW, "url": "https://github.com/A/B"}, (200, repo(full_name="a/b")))
        self.assertFalse(entries[0]["moved"])

    def test_missing_repository_is_reported(self):
        entries, missing = self.run_collect(ROW, (404, {"message": "Not Found"}))
        self.assertEqual(len(entries), 0)
        self.assertEqual(missing[0]["status"], "error 404")


class Links(unittest.TestCase):
    def test_a_dead_link_is_reported_and_a_working_one_is_listed(self):
        orig = refresh.fetch_status
        try:
            refresh.fetch_status = lambda url: 404
            entries, missing = refresh.collect([{**ROW, "kind": "link", "url": "https://example.org/x"}], None)
            self.assertEqual((len(entries), missing[0]["status"]), (0, "error 404"))
            refresh.fetch_status = lambda url: 200
            entries, missing = refresh.collect([{**ROW, "kind": "link", "url": "https://example.org/x"}], None)
            self.assertEqual((entries[0]["status"], len(missing)), ("listed", 0))
        finally:
            refresh.fetch_status = orig


class Staleness(unittest.TestCase):
    def test_threshold(self):
        self.assertTrue(refresh.is_stale("2024-12-01", "2026-11-25"))
        self.assertFalse(refresh.is_stale("2026-01-01", "2026-11-25"))
        self.assertFalse(refresh.is_stale("", "2026-11-25"))


class Rendering(unittest.TestCase):
    def test_anchor_matches_github(self):
        self.assertEqual(refresh.anchor("Computational design: Grasshopper, Dynamo and Speckle"), "computational-design-grasshopper-dynamo-and-speckle")
        self.assertEqual(refresh.anchor("Open BIM and IFC"), "open-bim-and-ifc")

    def test_archived_and_stale_are_marked_and_links_show_na(self):
        cat = refresh.CATEGORY_ORDER[0]
        entries = [
            {**ROW, "category": cat, "name": "old", "status": "verified", "licence": "MIT", "language": "C", "last_commit": "2020-01-01", "stars": 5, "archived": False},
            {**ROW, "category": cat, "name": "gone", "status": "verified", "licence": "MIT", "language": "C", "last_commit": "2026-01-01", "stars": 9, "archived": True},
            {**ROW, "category": cat, "name": "site", "kind": "link", "status": "listed", "licence": "", "language": "", "last_commit": "", "stars": None, "archived": None},
        ]
        text = refresh.render(entries, [], "2026-12-08")
        self.assertIn("*(no commits in 12+ months)*", text)
        self.assertIn("*(archived)*", text)
        self.assertIn("| n/a | n/a | n/a |", text)
        self.assertLess(text.index("[gone]"), text.index("[old]"))  # more stars first
        self.assertLess(text.index("[old]"), text.index("[site]"))  # links after repositories


class Abort(unittest.TestCase):
    def test_rate_limit_writes_nothing(self):
        orig_api, orig_load, orig_index = refresh.api, refresh.load_sources, refresh.INDEX
        tmp = Path(tempfile.mkdtemp()) / "projects.json"
        refresh.api = lambda path, auth: (403, {"message": "rate limit"})
        refresh.load_sources = lambda: [ROW]
        refresh.INDEX = tmp
        try:
            self.assertEqual(refresh.main([]), 2)
        finally:
            refresh.api, refresh.load_sources, refresh.INDEX = orig_api, orig_load, orig_index
        self.assertFalse(tmp.exists())


if __name__ == "__main__":
    unittest.main()
