# Python Data Toolkit

[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-blue)](https://www.python.org/)
[![Storage: SQLite](https://img.shields.io/badge/storage-SQLite-lightgrey)](https://www.sqlite.org/)
[![Tests: 6 passing](https://img.shields.io/badge/tests-6%20passing-brightgreen)](#testing)

Three small Python tools that pull data from an API and from files into SQLite — and draw a chart from it. No frameworks, no API keys, no config.

![Student test scores bar chart](examples/scores_chart.png)

## What it is

Built to practise the unglamorous, real part of data work: fetch data, store it somewhere queryable, and check what you got. Each tool does one job and prints what it did at every step, so you can see the data moving. Everything except the chart image uses only the Python standard library.

## Quick start

```bash
git clone https://github.com/vinod-codes/python-data-toolkit.git
cd python-data-toolkit
python3 scores_chart.py
```

That one command works with no install and no internet: if the scores URL is unreachable, the tool falls back to the bundled sample file. To run everything, use `python3 run_all.py`. For the chart image, install the one optional dependency first: `pip install -r requirements.txt` (matplotlib only — without it, you get a text bar chart instead). `books_api.py` needs internet; it calls the Open Library API, which needs no key.
