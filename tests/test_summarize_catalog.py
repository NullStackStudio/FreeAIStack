import unittest
from scripts.summarize_catalog import summarize


class SummaryTests(unittest.TestCase):
    def test_review_status(self):
        result = summarize([{'name': 'A', 'category': 'OCR', 'reviewed': '2026-12-10'}, {'name': 'B', 'category': 'OCR', 'reviewed': None}])
        self.assertEqual(result, {'total': 2, 'categories': {'OCR': 2}, 'pending_reviews': ['B']})

    def test_empty(self):
        self.assertEqual(summarize([]), {'total': 0, 'categories': {}, 'pending_reviews': []})
