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


def show_users(db_file):
    """Print every user stored in the database."""
    conn = sqlite3.connect(db_file)
    cur = conn.cursor()
    rows = cur.execute(
        "SELECT id, name, email FROM users ORDER BY id"
    ).fetchall()
    conn.close()
    print(f"\n{'ID':<4}{'Name':<20}{'Email'}")
    print("-" * 50)
    for row in rows:
        print(f"{row[0]:<4}{row[1]:<20}{row[2]}")
    print(f"\nTotal users stored: {len(rows)}")


def main():
    parser = argparse.ArgumentParser(
        description="Import users from a CSV file into SQLite."
    )
    parser.add_argument("--csv", default=DEFAULT_CSV,
                        help="CSV file to read (default: data/users.csv)")
    parser.add_argument("--db", default="users.db",
                        help="SQLite file to write (default: users.db)")
    args = parser.parse_args()

    users = read_users(args.csv)
    print(f"Read {len(users)} users from {args.csv}.")
    new_rows = save_users(users, args.db)
    print(f"Inserted {new_rows} new rows into {args.db} "
          "(0 means all were already stored).")
    show_users(args.db)


if __name__ == "__main__":
    main()
