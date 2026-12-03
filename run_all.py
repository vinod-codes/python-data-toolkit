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
    for cmd, output in TOOLS:
        print("=" * 70, flush=True)
        print("Running:", " ".join(cmd), flush=True)
        print("=" * 70, flush=True)
        subprocess.run(cmd)


if __name__ == "__main__":
    main()
