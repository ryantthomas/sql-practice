#!/usr/bin/env python3
"""Run and check your answers.

python3 check.py        list every task and whether it's solved
python3 check.py 3.2    run one answer, show its result and check it
"""
import csv, io, itertools, re, subprocess, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent
ORDERED = {"1.1", "3.3"}  # tasks where row order matters
MANUAL = {"9.1", "9.2", "9.3", "10.1", "10.3", "10.4"}  # no single right result, or not runnable in DuckDB
AFTER = {  # tasks that change something: look at this afterwards
    "8.1": "FROM orders", "8.2": "FROM employees", "8.3": "FROM orders", "8.4": "FROM customers",
}
FORBID = {"10.2": r"\b(YEAR|DATEPART)\s*\("}

# DuckDB settings and functions that make it behave like SQL Server
SETUP = """
SET integer_division = true;
SET default_null_order = 'nulls_first_on_asc_last_on_desc';
CREATE MACRO getdate() AS current_timestamp::TIMESTAMP;
CREATE MACRO charindex(a, b) AS instr(b, a);
CREATE MACRO iif(a, b, c) AS CASE WHEN a THEN b ELSE c END;
CREATE MACRO ts_dateadd(u, n, d) AS CASE lower(u) WHEN 'year' THEN d + to_years(n)
    WHEN 'month' THEN d + to_months(n) ELSE d + to_days(n) END;
"""
TOKEN = re.compile(r"""'(?:[^']|'')*'|--[^\n]*|/\*.*?\*/|\[[^\]]*\]|"[^"]*"|;|[^'\-/\[";]+|.""", re.S)


def statements(sql):
    """Split into statements, dropping comments and turning [name] into "name"."""
    out = [""]
    for t in TOKEN.findall(sql):
        if t == ";":
            out.append("")
        elif t.startswith(("--", "/*")):
            out[-1] += " "
        elif t.startswith("["):
            out[-1] += f'"{t[1:-1]}"'
        else:
            out[-1] += t
    return [s.strip() for s in out if s.strip()]


def to_duckdb(s):
    """Translate the SQL Server syntax these tasks use."""
    def sub(pattern, repl):
        nonlocal s
        s = re.sub(pattern, repl, s, flags=re.I | re.S)

    sub(r"\bWITH\s+(\w+\s*(\([^)]*\)\s*)?AS\s*\()", r"WITH RECURSIVE \1")
    sub(r"\b(DATEDIFF|DATEPART)\s*\(\s*(\w+)\s*,", r"\1('\2',")
    sub(r"\bDATEADD\s*\(\s*(\w+)\s*,", r"ts_dateadd('\1',")
    sub(r"\bISNULL\s*\(", "COALESCE(")
    sub(r"\bCREATE\s+OR\s+ALTER\b", "CREATE OR REPLACE")
    # UPDATE o SET ... FROM orders o JOIN customers c ON ... WHERE ...
    m = re.fullmatch(r"UPDATE\s+(\w+)\s+SET\s+(.*?)\s+FROM\s+(\w+)\s+(?:AS\s+)?\1\s+(?:INNER\s+)?JOIN\s+(.*?)"
                     r"\s+ON\s+(.*?)(?:\s+WHERE\s+(.*))?", s, re.I | re.S)
    if m:
        alias, sets, table, other, on, where = m.groups()
        sets = re.sub(rf"^{alias}\.", "", sets, flags=re.I)
        s = f"UPDATE {table} AS {alias} SET {sets} FROM {other} WHERE ({on}) AND ({where or 'true'})"
    while m := re.search(r"\bTOP\s*(?:\(\s*(\d+)\s*\)|(\d+))(\s+WITH\s+TIES)?", s, re.I):
        n, depth, end = m[1] or m[2], 0, len(s)
        for i in range(m.end(), len(s)):
            depth += {"(": 1, ")": -1}.get(s[i], 0)
            if depth < 0:
                end = i
                break
        body = s[m.end():end]
        order = list(re.finditer(r"\bORDER\s+BY\b", body, re.I))
        if m[3] and order:
            by = body[order[-1].start():]
            body = f"{body[:order[-1].start()]} QUALIFY RANK() OVER ({by}) <= {n} {by}"
        else:
            body += f" LIMIT {n}"
        s = s[:m.start()] + body + s[end:]
    return s


def run(task, sql):
    """Return (header, rows), or raise RuntimeError with DuckDB's message."""
    todo = [to_duckdb(s) for s in statements(sql)]
    if task in AFTER:
        todo.append(f"SELECT * {AFTER[task]}")
    elif m := re.search(r"\bVIEW\s+([\w.]+)", todo[-1], re.I):
        todo.append(f"SELECT * FROM {m[1]}")
    script = "\n".join([".output /dev/null", SETUP, (ROOT / "tables.sql").read_text(),
                        *(s + ";" for s in todo[:-1]), ".output", todo[-1] + ";"])
    try:
        p = subprocess.run(["duckdb", "-bail", "-csv", "-nullvalue", "NULL"], input=script,
                           capture_output=True, text=True, timeout=20)
    except subprocess.TimeoutExpired:
        raise RuntimeError("Stopped after 20 seconds. Does a recursive CTE never run out of rows?")
    if p.returncode:
        raise RuntimeError(re.sub(r"^duckdb agent mode.*\n", "", p.stderr).strip())
    return read(p.stdout)


def read(text):
    rows = list(csv.reader(io.StringIO(text)))
    return (rows[0], rows[1:]) if rows else ([], [])


def clean(v):
    try:
        return round(float(v), 1)
    except ValueError:
        return v.removesuffix(" 00:00:00")


def matches(got, want, ordered):
    """Column names, column order and extra columns don't matter. Values do."""
    if len(got) != len(want):
        return False
    if not want:
        return True
    got = [[clean(v) for v in r] for r in got]
    want = [tuple(clean(v) for v in r) for r in want]
    same = (lambda a: a == want) if ordered else (lambda a: Counter(a) == Counter(want))
    return any(same([tuple(r[i] for i in p) for r in got])
               for p in itertools.permutations(range(len(got[0])), len(want[0])))


def show(header, rows):
    widths = [max(map(len, c)) for c in zip(header, *rows)]
    for r in [header, ["-" * w for w in widths], *rows]:
        print("  " + "  ".join(v.ljust(w) for v, w in zip(r, widths)).rstrip())


def check(task, path, verbose=False):
    sql = path.read_text()
    if not statements(sql):
        return "to do"
    if task in MANUAL:
        return "answered, ask Claude to review it"
    try:
        header, rows = run(task, sql)
    except RuntimeError as e:
        if verbose:
            print(e)
        return "not yet (error)"
    if verbose:
        show(header, rows)
    if task in FORBID and re.search(FORBID[task], " ".join(statements(sql)), re.I):
        return "not yet (there is still a function around the column)"
    want = [read(p.read_text()) for p in sorted((ROOT / "expected").glob(f"{task}.*csv"))]
    if any(matches(rows, w, task in ORDERED) for _, w in want):
        return "SOLVED"
    if verbose:
        print("\nExpected" + (" (in this order)" if task in ORDERED else "") + ":")
        show(*want[0])
    return "not yet"


def main():
    tasks = {p.name.split("_")[0]: p for p in sorted(ROOT.glob("[0-9]*/*.sql"))}
    tasks = dict(sorted(tasks.items(), key=lambda t: [int(n) for n in t[0].split(".")]))
    if len(sys.argv) > 1:
        task = sys.argv[1]
        if task not in tasks:
            sys.exit(f"No task {task}. Run python3 check.py to list them.")
        print(f"{tasks[task].relative_to(ROOT)}\n")
        print("\n" + check(task, tasks[task], verbose=True))
        return
    results = {t: check(t, p) for t, p in tasks.items()}
    for t, r in results.items():
        print(f"{t:5} {tasks[t].stem.split('_', 1)[1].replace('_', ' '):42} {r}")
    print(f"\n{list(results.values()).count('SOLVED')} of {len(tasks)} solved")


if __name__ == "__main__":
    main()
