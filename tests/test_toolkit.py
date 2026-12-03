"""Tests for the Python Data Toolkit.

Run from the repo root:
    python3 -m unittest discover tests -v

The tests use temporary databases and the bundled sample data, so
they never touch the real books.db / users.db files and need no
internet access (the fetch test points at a dead local URL on
purpose, to check the fallback to the bundled file).
"""

import json
import os
import sqlite3
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import books_api
import csv_import
import scores_chart

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestScores(unittest.TestCase):
    def test_average_score(self):
        scores = [
            {"name": "A", "subject": "Maths", "score": 80},
            {"name": "B", "subject": "Maths", "score": 90},
            {"name": "C", "subject": "Maths", "score": 70},
        ]
        self.assertAlmostEqual(scores_chart.average_score(scores), 80.0)

    def test_average_of_bundled_sample(self):
        with open(os.path.join(ROOT, "data", "students_scores.json")) as f:
            scores = json.load(f)
        self.assertEqual(len(scores), 10)
        self.assertAlmostEqual(scores_chart.average_score(scores), 80.1)

    def test_fetch_falls_back_to_local_file(self):
        scores = scores_chart.fetch_scores("http://localhost:1/nope.json")
        self.assertEqual(len(scores), 10)
        self.assertEqual(scores[0]["name"], "Asha")
