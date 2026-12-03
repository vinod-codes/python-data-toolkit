#!/usr/bin/env python3
"""CSV import to SQLite.

Reads user information (name, email) from a CSV file and inserts
it into a local SQLite database. Running it twice does not create
duplicate rows: email is unique, so a second run skips rows that
are already stored.

Usage:
    python3 csv_import.py
    python3 csv_import.py --csv data/users.csv --db users.db

Uses only the Python standard library.
"""

import argparse
import csv
import os
import sqlite3

DEFAULT_CSV = os.path.join("data", "users.csv")


def read_users(csv_file):
    """Read users from the CSV file. Returns a list of (name, email)."""
    users = []
    with open(csv_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip()
            if name and email:
                users.append((name, email))
    return users


def save_users(users, db_file):
    """Insert the users into SQLite. Returns the number of new rows."""
    conn = sqlite3.connect(db_file)
    cur = conn.cursor()
    cur.execute(
        "CREATE TABLE IF NOT EXISTS users ("
        "  id INTEGER PRIMARY KEY AUTOINCREMENT,"
        "  name TEXT NOT NULL,"
        "  email TEXT NOT NULL UNIQUE"
        ")"
    )
    new_rows = 0
    for name, email in users:
        cur.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            (name, email),
        )
        new_rows += cur.rowcount
    conn.commit()
    conn.close()
    return new_rows
