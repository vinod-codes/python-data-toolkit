#!/usr/bin/env python3
"""Student scores: average and bar chart.

Fetches a dataset of students' test scores, calculates the
average score, and draws a bar chart of the scores.

Note on the data source: no free public API publishes student
test scores, so this tool fetches a small sample scores file over
HTTP from a public URL, with a bundled copy as a fallback. The
file shape is: [{"name": ..., "subject": ..., "score": ...}].
Swap --url for any endpoint that returns the same shape.

Usage:
    python3 scores_chart.py
    python3 scores_chart.py --output my_chart.png
    python3 scores_chart.py --url https://example.com/scores.json

Uses only the Python standard library, except matplotlib for the
chart image. Without matplotlib, a text bar chart is printed
instead.
"""

import argparse
import json
import os
import urllib.request

DEFAULT_URL = (
    "https://raw.githubusercontent.com/vinod-codes/"
    "python-data-toolkit/main/data/students_scores.json"
)
LOCAL_FILE = os.path.join("data", "students_scores.json")


def fetch_scores(url):
    """Fetch the scores over HTTP; fall back to the bundled file."""
    try:
        print("Fetching scores from:", url)
        with urllib.request.urlopen(url, timeout=30) as response:
            data = json.loads(response.read().decode("utf-8"))
        print("Source: public URL.")
        return data
    except Exception as e:
        print(f"Could not fetch from the URL ({e}).")
        print("Source: local file", LOCAL_FILE)
        with open(LOCAL_FILE, encoding="utf-8") as f:
            return json.load(f)


def average_score(scores):
    """Return the average of all scores."""
    total = sum(item["score"] for item in scores)
    return total / len(scores)


def text_chart(scores):
    """Print a simple text bar chart (used when matplotlib is missing)."""
    print("\nBar chart (text):")
    for item in scores:
        bar = "#" * (item["score"] // 2)
        print(f"{item['name']:<10} | {bar} {item['score']}")


def image_chart(scores, output):
    """Save a bar chart image with matplotlib. Returns True on success."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return False
    names = [item["name"] for item in scores]
    values = [item["score"] for item in scores]
    plt.figure()
    plt.bar(names, values)
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.title("Student Test Scores")
    plt.tight_layout()
    plt.savefig(output)
    plt.close()
    print(f"Bar chart saved to {output}.")
    return True


def main():
    parser = argparse.ArgumentParser(
        description="Average student test scores and draw a bar chart."
    )
    parser.add_argument("--url", default=DEFAULT_URL,
                        help="URL of the scores JSON file")
    parser.add_argument("--output", default="scores_chart.png",
                        help="where to save the chart (default: scores_chart.png)")
    args = parser.parse_args()

    scores = fetch_scores(args.url)
    print(f"\n{len(scores)} students loaded.")
    for item in scores:
        print(f"  {item['name']:<10} {item['subject']:<12} {item['score']}")
    avg = average_score(scores)
    print(f"\nAverage score: {avg:.1f} out of 100")
    if not image_chart(scores, args.output):
        print("matplotlib is not installed, so no image chart.")
        text_chart(scores)


if __name__ == "__main__":
    main()
