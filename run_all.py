#!/usr/bin/env python3
"""Run every tool in the toolkit, one after another, and show a summary.

This is the demo: one command that proves the whole toolkit works
end to end — fetch, store, chart, import.

Usage:
    python3 run_all.py
"""

import os
import subprocess
import sys

TOOLS = [
    (["python3", "books_api.py"], "books.db"),
    (["python3", "scores_chart.py"], "scores_chart.png"),
    (["python3", "csv_import.py"], "users.db"),
]


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    os.chdir(root)
    ok = True
    for cmd, output in TOOLS:
        print("=" * 70, flush=True)
        print("Running:", " ".join(cmd), flush=True)
        print("=" * 70, flush=True)
        result = subprocess.run(cmd)
        if result.returncode != 0 or not os.path.exists(output):
            print(f"FAILED: {' '.join(cmd)} (no {output} produced)", flush=True)
            ok = False
    print("=" * 70, flush=True)
    if ok:
        print("Demo done. Outputs: books.db, scores_chart.png, users.db", flush=True)
        print("Query the databases with: sqlite3 books.db \"SELECT * FROM books;\"", flush=True)
    else:
        print("Demo finished with errors — see above.", flush=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
