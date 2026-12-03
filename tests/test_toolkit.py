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


class TestCsvImport(unittest.TestCase):
    def test_read_users(self):
        users = csv_import.read_users(os.path.join(ROOT, "data", "users.csv"))
        self.assertEqual(len(users), 5)
        self.assertEqual(users[0], ("Asha Verma", "asha.verma@example.com"))

    def test_save_is_idempotent(self):
        users = csv_import.read_users(os.path.join(ROOT, "data", "users.csv"))
        with tempfile.TemporaryDirectory() as tmp:
            db = os.path.join(tmp, "test.db")
            first = csv_import.save_users(users, db)
            second = csv_import.save_users(users, db)
            self.assertEqual(first, 5)
            self.assertEqual(second, 0)
            conn = sqlite3.connect(db)
            count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
            conn.close()
            self.assertEqual(count, 5)


class TestBooksApi(unittest.TestCase):
    def test_save_and_read_back(self):
        books = [
            {"title": "Test Book One", "author": "Author A", "year": 2020},
            {"title": "Test Book Two", "author": "Author B", "year": None},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            db = os.path.join(tmp, "test.db")
            books_api.save_books(books, db)
            conn = sqlite3.connect(db)
            rows = conn.execute(
                "SELECT title, author, year FROM books ORDER BY id"
            ).fetchall()
            conn.close()
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[0], ("Test Book One", "Author A", 2020))
            self.assertEqual(rows[1][2], None)


if __name__ == "__main__":
    unittest.main()
