"""Run the SQL scripts in sql/ on a SQLite database and save the outputs.

Usage:  python src/run_sql.py
Creates outputs/returns.db and writes every query result to outputs/sql_output.txt
"""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SQL_DIR, OUT_DIR = ROOT / "sql", ROOT / "outputs"


def split_statements(text):
    """Split a .sql file into complete statements (handles ; inside quotes)."""
    stmts, buf = [], ""
    for line in text.splitlines():
        if not buf.strip() and (not line.strip() or line.strip().startswith("--")):
            continue  # skip blank lines and comments between statements
        buf += line + "\n"
        if sqlite3.complete_statement(buf):
            stmts.append(buf.strip())
            buf = ""
    return stmts


def table(cols, rows):
    """Format rows like the sqlite / mysql console."""
    rows = [["NULL" if v is None else str(v) for v in r] for r in rows]
    w = [max([len(c)] + [len(r[i]) for r in rows]) for i, c in enumerate(cols)]
    sep = "+" + "+".join("-" * (x + 2) for x in w) + "+"
    fmt = lambda r: "|" + "|".join(" " + v.ljust(w[i]) + " " for i, v in enumerate(r)) + "|"
    return "\n".join([sep, fmt(cols), sep] + [fmt(r) for r in rows] + [sep])


def main():
    OUT_DIR.mkdir(exist_ok=True)
    db_path = OUT_DIR / "returns.db"
    db_path.unlink(missing_ok=True)
    # isolation_level=None -> autocommit, so BEGIN / COMMIT in 04_tcl.sql work as written
    con = sqlite3.connect(db_path, isolation_level=None)
    log = []
    for f in sorted(SQL_DIR.glob("*.sql")):
        log.append(f"\n===== {f.name} =====")
        for stmt in split_statements(f.read_text()):
            cur = con.execute(stmt)
            log.append("sqlite> " + stmt.replace("\n", "\n   ...> "))
            if cur.description:
                rows = cur.fetchall()
                log.append(table([d[0] for d in cur.description], rows))
                log.append(f"-- {len(rows)} row(s) returned")
    con.close()
    (OUT_DIR / "sql_output.txt").write_text("\n".join(log) + "\n")
    print("\n".join(log))
    print(f"\nSaved: {OUT_DIR / 'sql_output.txt'}")


if __name__ == "__main__":
    main()
