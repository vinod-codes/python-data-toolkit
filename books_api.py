#!/usr/bin/env python3
"""Books API to SQLite.

Fetches a list of books from the Open Library public REST API
(no key needed), stores them in a local SQLite database, and
prints the stored rows back out.

Usage:
    python3 books_api.py
    python3 books_api.py --query "machine learning" --limit 5
    python3 books_api.py --query "history" --db history.db

Uses only the Python standard library.
"""

import argparse
import json
import sqlite3
import urllib.parse
import urllib.request

API_BASE = "https://openlibrary.org/search.json"


def fetch_books(query, limit):
    """Fetch books from the API. Returns a list of dicts."""
    params = urllib.parse.urlencode({"q": query, "limit": limit})
    url = f"{API_BASE}?{params}"
    print("Fetching books from:", url)
    with urllib.request.urlopen(url, timeout=30) as response:
        data = json.loads(response.read().decode("utf-8"))
    books = []
    for doc in data.get("docs", []):
        title = doc.get("title", "Unknown title")
        authors = doc.get("author_name") or ["Unknown author"]
        year = doc.get("first_publish_year")  # may be missing
        books.append({"title": title, "author": authors[0], "year": year})
    return books


def save_books(books, db_file):
    """Store the books in a local SQLite database.

    The table is rebuilt on every run, so re-running never makes
    duplicate rows.
    """
    conn = sqlite3.connect(db_file)
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS books")
    cur.execute(
        "CREATE TABLE books ("
        "  id INTEGER PRIMARY KEY AUTOINCREMENT,"
        "  title TEXT NOT NULL,"
        "  author TEXT NOT NULL,"
        "  year INTEGER"
        ")"
    )
    for book in books:
        cur.execute(
            "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
            (book["title"], book["author"], book["year"]),
        )
    conn.commit()
    conn.close()
    print(f"Saved {len(books)} books to {db_file}.")
