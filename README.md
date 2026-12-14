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

## Features

| Tool | What it does |
|---|---|
| `books_api.py` | Fetches books from the Open Library API into `books.db` (SQLite), then prints them as a table |
| `scores_chart.py` | Fetches student scores, prints the average, draws a bar chart (`scores_chart.png`, or a text chart without matplotlib) |
| `csv_import.py` | Imports users from `data/users.csv` into `users.db` — email is unique, so a second run adds 0 rows |
| `run_all.py` | Runs all three tools in order and prints a summary; exits non-zero if any tool fails |
| `tests/test_toolkit.py` | 6 unit tests, no internet needed |

## Example output

Real output from running the tools (3 Dec 2026):

```
$ python3 scores_chart.py
10 students loaded.
Average score: 80.1 out of 100
Bar chart saved to scores_chart.png.

$ python3 csv_import.py
Read 5 users from data/users.csv.
Inserted 5 new rows into users.db (0 means all were already stored).
Total users stored: 5

$ python3 books_api.py --query "python programming" --limit 3
Got 3 books from the API.
Saved 3 books to books.db.
Total books stored: 3
```

The bundled sample is 10 Maths scores averaging 80.1 out of 100. Check the results with plain SQL: `sqlite3 books.db "SELECT title, author, year FROM books LIMIT 3;"`.

## Tech stack

| Layer | Technology | Why |
|---|---|---|
| Language | Python 3.12 | Standard library covers HTTP, CSV, and SQLite |
| Storage | SQLite | Zero setup; the databases are plain files |
| Chart | matplotlib (optional) | Only dependency; text chart is the fallback |
| Tests | unittest | Built in, no extra packages |

## Project structure

```
python-data-toolkit/
├── books_api.py        # Tool 1: Open Library API -> books.db
├── scores_chart.py     # Tool 2: scores -> average + bar chart
├── csv_import.py       # Tool 3: users.csv -> users.db
├── run_all.py          # Demo: runs all three tools in order
├── data/
│   ├── students_scores.json   # Sample scores (fallback for scores_chart.py)
│   └── users.csv              # Sample users for csv_import.py
├── examples/
│   └── scores_chart.png       # Chart produced by scores_chart.py
├── tests/
│   └── test_toolkit.py        # Unit tests (unittest, no internet needed)
├── requirements.txt    # matplotlib only (optional)
├── LICENSE             # MIT
└── README.md
```

## Testing

```bash
python3 -m unittest discover tests -v
```

6 tests, all passing (verified 3 Dec 2026): the average calculation, the bundled sample averaging 80.1, the scores fetch falling back to the local file when the URL is unreachable, the CSV read, the idempotent import (run twice, still 5 rows), and saving books and reading them back.

## Limits

- Runs locally only — it is not deployed anywhere.
- There is no free public API for student test scores, so `scores_chart.py` fetches a small sample file over HTTP with a bundled copy as fallback. The scores are sample data, not real records.
- `books_api.py` rebuilds the books table on every run, so re-running never duplicates rows but also wipes previous results. Only the CSV import is idempotent by design.
- No config files, no logging, and no error recovery beyond the scores fallback.

## Design notes

Notes for a planned extension of this toolkit: a small assistant that answers questions over the data stored here. The extension is designed, not built.

### Where I stand on the ML side (honest self-check)

| Area | Level | Why |
|---|---|---|
| LLM | C | Never built with one or called one in code; only used chat tools as a user. |
| Deep Learning | C | No hands-on work; never trained or run a neural network. |
| AI | C | Never built an AI system. My MCA covered the maths, not the practice. |
| ML | C | Never built or trained a model; theory from my MCA, never applied. |

A = can code independently. B = can code under supervision. C = little or no understanding. I am C on all four — no hands-on work in any of them — and I would rather say that clearly than overclaim.

### Key parts of an LLM chatbot — high level

A chatbot built on an LLM is not just the model. The parts are the **user interface**; **the LLM itself**, which knows nothing about your company unless you give it that information; a **system prompt** ("answer only from the help documents; if you do not know, say so"); **memory** of recent messages so follow-ups work; **retrieval (RAG)** — searching your own documents for the most relevant pages and pasting them into the prompt, so answers come from real documents instead of guesses; **guardrails** that block harmful questions and check answers before they are sent; **tools / function calling** (e.g. checking an order status); and **logging and evaluation** — re-running test questions to check answers stay correct. Build in order: simple Q&A, then retrieval, then memory, then tools — checking test questions by hand at every step, because a chatbot that sounds confident while being wrong is worse than one that says it does not know.

### Vector databases

A normal database finds rows by exact match or keyword. A vector database stores text as a list of numbers (an embedding) that captures what the text *means*, so you can search by meaning: "how do I get my money back" finds the refund page even though it shares no words with the query. That is how the retrieval step of a chatbot works. **Example problem:** a support chatbot for a small company with about 2,000 help pages must find the 3 most relevant pages by meaning and answer from those pages only. **My choice: pgvector** (the vector extension for PostgreSQL) — the company already stores its help pages in Postgres, so there is no second database to run, back up, or secure, and it handles a few thousand pages easily. I compared **Qdrant** (open source, built for vector search — my pick if the data grew to millions of vectors) and **Pinecone** (managed, easiest to start, but paid and the data lives on someone else's servers). For this small problem, pgvector is the simplest correct choice.

## Related work

### Most complex Python code I have written

[scripts/populate-maven-repo.py in jenkins-argocd-gitops-pipeline](https://github.com/vinod-codes/jenkins-argocd-gitops-pipeline/blob/main/scripts/populate-maven-repo.py) — it does the dependency resolution Maven normally does over the network: downloading each POM with curl, following parent POMs and BOM imports, applying Maven's scope rules, resolving version conflicts the way Maven does, and downloading every transitive jar into a local repo so Maven can run offline. The hard part was matching Maven's real behaviour — two different versions of the same library can both be needed at once, and the first version of this script dropped the second one and broke the build.

### Most complex database code I have written

Honest answer: I have not written application-level database code — no SQL queries and no ORM code. The closest database work I have done is infrastructure code that **creates** a database: [modules/aws-rds/main.tf in aws-two-tier-infrastructure-terraform](https://github.com/vinod-codes/aws-two-tier-infrastructure-terraform/blob/main/modules/aws-rds/main.tf), a Terraform module that provisions an Aurora MySQL cluster on AWS (DB subnet group across two private subnets, a writer instance and a read replica, storage encryption at rest, a 7-day backup window). It builds the database; it does not query it.

### Project I am most proud of

[food-delivery-devsecops-pipeline](https://github.com/vinod-codes/food-delivery-devsecops-pipeline) — "FoodFleet", a food delivery demo app with a complete DevSecOps pipeline (Node.js app, Jenkins CI/CD, SonarQube code quality, Trivy vulnerability scanning, Docker, Terraform on AWS). It wires five separate tools into one pipeline, each failing in its own way, and the pipeline blocks the build on security and quality findings. Everything was built and tested locally; it has not been deployed to real AWS yet, so nothing here claims a deployment that did not happen.

## Contributing

Personal project by Vinod Guruswamy, built 3 Dec 2026. Issues and suggestions are welcome.

## License

MIT — see [LICENSE](LICENSE).
