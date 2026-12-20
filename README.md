# Student Management System

A local terminal app for practising Python, SQLite and regression testing. Add, search, edit and delete fictional student records. Input validation and a database constraint restrict marks to 0–100.

## Run on Windows

With Python 3.10+ installed, open a terminal in this folder.

```text
py -m unittest -v
py app.py
```

On Linux or macOS use python3 instead of py. No external packages are needed.

Choose **6** in a fresh database, **3** to search for BCA, then **7** for this summary.

```text
Course | Students | Average
BBA | 1 | 91.00
BCA | 2 | 79.00
```

## How it works

StudentStore manages connections and parameterised SQL. The summary groups trimmed, uppercased course labels and rounds the mean to two decimals. Each test uses a temporary database. Try changing a mark, then rerun the summary to see how it changes.

This AI-assisted learning project is single-user and stores data locally without login or encryption. Only use fictional records. Keep students.db out of Git.
