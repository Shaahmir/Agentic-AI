import sqlite3
from pathlib import Path
from rich.console import Console

DATABASE_PATH = Path(__file__).resolve().parent / "memory.sqlite"

def _connect(path: Path = DATABASE_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA busy_timeout=5000")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS todos (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            PARENT_ID INTEGER,
            TASK TEXT NOT NULL,
            STATUS TEXT NOT NULL DEFAULT 'pending',
            RESULT TEXT NOT NULL DEFAULT ''
        )
    """)
    return conn

def reset_database(path: Path = DATABASE_PATH):
    with _connect(path) as conn:
        conn.execute("DROP TABLE IF EXISTS todos")
        conn.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        conn.execute("""
        CREATE TABLE todos (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            PARENT_ID INTEGER,
            TASK TEXT NOT NULL,
            STATUS TEXT NOT NULL DEFAULT 'pending',
            RESULT TEXT NOT NULL DEFAULT ''
        )""")

def add_task(task: str, path: Path = DATABASE_PATH) -> int:
    with _connect(path) as conn:
        cursor = conn.execute("INSERT INTO todos(TASK) VALUES (?)", (task,))
        return cursor.lastrowid

def add_step(parent_id: int, task: str, path: Path = DATABASE_PATH) -> int:
    with _connect(path) as conn:
        cursor = conn.execute("INSERT INTO todos(PARENT_ID, TASK) VALUES (?, ?)", (parent_id, task))
        return cursor.lastrowid

def list_todos(path: Path = DATABASE_PATH) -> list[dict]:
    with _connect(path) as conn:
        rows = conn.execute("SELECT ID , PARENT_ID, TASK, STATUS, RESULT FROM todos ORDER BY ID").fetchall()
        return [dict(row) for row in rows]

def claim_todo(id: int, path: Path = DATABASE_PATH):
    with _connect(path) as conn:
        conn.execute("UPDATE todos SET STATUS = 'in_progress' WHERE ID = (?)", (id,))

def complete_todo(id: int, result: str, path: Path = DATABASE_PATH):
    with _connect(path) as conn:
        conn.execute("UPDATE todos SET STATUS = 'done', RESULT = (?) WHERE ID = (?)", (result, id))

def show_board(path: Path = DATABASE_PATH):

    todos = list_todos(path)
    lines = []

    for goal in [task for task in todos if task["PARENT_ID"] is None]:
        lines.append(_format(goal, "Goal", ""))

        for step in [task for task in todos if task["PARENT_ID"] == goal["ID"]]:
            lines.append(_format(step, "Step", " "))

    if lines:
        Console().print("\n".join(lines), soft_wrap = True)

def _format(todo: dict, kind: str, indent: str) -> str:

    label = f"{indent}{kind} #{todo['ID']}: {todo['TASK']}"

    if todo["STATUS"].lower() == "done":
        line = f"[green][strike]{label}[/strike][/green]"

        if todo["RESULT"]:
            line += f"  [dim]{todo['RESULT']}[/dim]"

        return line
    
    if todo["STATUS"].lower() == "in_progress":
        return f"[yellow]{label}[/yellow]"

    return label
