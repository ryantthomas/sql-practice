# SQL practice

Ten topics, 48 tasks and three small tables. The topics build on each other, so work from top to bottom.

## How to use it

1. Open a topic folder. Its README has a short pattern to follow.
2. Open a task's `.sql` file and type your answer under the comments.
3. Run and check it:

```bash
python3 check.py 3.2
```

To see every task and which ones are solved:

```bash
python3 check.py
```

It needs Python 3 and the [DuckDB](https://duckdb.org) command line tool, and nothing else.

## Tables

Everything uses `customers`, `orders` and `employees`, which are made-up data in [tables.sql](tables.sql). Every check starts from a fresh copy.

To explore them freely (this is plain DuckDB, so no `[brackets]` or `TOP`):

```bash
duckdb -cmd ".read tables.sql"
```

## SQL Server syntax

Answers are written in SQL Server style. `check.py` translates `[names]`, `TOP`, `WITH TIES`, `GETDATE`, `DATEDIFF`, `DATEADD`, `DATEPART`, `CHARINDEX`, `ISNULL`, `IIF`, recursive CTEs and `UPDATE ... FROM ... JOIN` for DuckDB. Other SQL Server features may fail even when they are right. For example, join text with `CONCAT`, not `+`.

The checker compares the result of the last query in the file. It ignores column names, column order and extra columns, and checks row order only where the task asks for one. Tasks 9.1, 9.2, 9.3, 10.1, 10.3 and 10.4 need a review from Claude instead.

## Naming columns

| Ending | Use it for | Example |
|---|---|---|
| NBR | A position or ID number | SalaryRankNBR |
| QTY | A count of things | OrderQTY |
| AMT | Money | YearlySpendAMT |
| NM | A name | CustomerNM |
