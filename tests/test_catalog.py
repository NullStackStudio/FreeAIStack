"""Regression tests for the resource catalog. Run: python3 -m unittest discover -s tests."""
import copy
import json
import unittest
from pathlib import Path
from scripts.validate import validate

CATALOG = json.loads((Path(__file__).resolve().parents[1] / "data" / "resources.json").read_text(encoding="utf-8"))

class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.row = copy.deepcopy(CATALOG[0])

    def test_real_catalog(self):
        self.assertEqual(validate(CATALOG), len(CATALOG))

    def test_empty_catalog(self):
        with self.assertRaises(ValueError):
            validate([])

    def test_duplicate_names(self):
        duplicate = dict(self.row, name=self.row["name"].upper())
        with self.assertRaises(ValueError):
            validate([self.row, duplicate])

    def test_missing_required_fields(self):
        for key in ("name", "category", "description", "source", "license", "access", "limits", "reviewed"):
            with self.subTest(key=key):
                row = dict(self.row)
                del row[key]
                with self.assertRaises(ValueError):
                    validate([row])

    def test_unsafe_sources(self):
        for source in ("http://example.org", "javascript:alert(1)", "https://user:pass@example.org", "https:///missing"):
            with self.subTest(source=source):
                with self.assertRaises(ValueError):
                    validate([dict(self.row, source=source)])

    def test_missing_license_evidence(self):
        row = dict(self.row)
        row.pop("license_source", None)
        with self.assertRaises(ValueError):
            validate([row])
        with self.assertRaises(ValueError):
            validate([dict(self.row, license_source="https://example.org/LICENSE")])

    def test_review_dates(self):
        self.assertEqual(validate([dict(self.row, reviewed=None)]), 1)
        self.assertEqual(validate([dict(self.row, reviewed="2026-12-09")]), 1)
        with self.assertRaises(ValueError):
            validate([dict(self.row, reviewed="2026-02-30")])

if __name__ == "__main__":
    unittest.main()
