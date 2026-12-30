import json
import sqlite3
from datetime import datetime
from dotenv import load_dotenv

load_dotenv(override = True)
DB_NAME = "accounts.db"

with sqlite3.connect(DB_NAME) as conn:
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS accounts (name TEXT PRIMARY KEY, account TEXT)")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        datetime DATETIME,
        type TEXT,
        message TEXT
    )""")
    conn.commit()

def add_account(name, acc_dict):
    acc_json = json.dumps(acc_dict)
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """INSERT INTO accounts (name, account) VALUES (?, ?) ON CONFLICT(name) DO UPDATE SET account = excluded.account""",
            (name.lower(), acc_json)
        )
        conn.commit()

def get_account(name):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT account FROM accounts WHERE name = ?", (name.lower(),))
        row = cursor.fetchone()
        
        if row is None:
            return None

        return json.loads(row[0])

def write_log(name: str, type: str, message: str):
    """
    Write a log entry to the logs table.
    
    Args:
        name (str): The name associated with the log
        type (str): The type of log entry
        message (str): The log message
    """
    date_now = datetime.now().isoformat()

    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("""INSERT INTO logs (name, datetime, type, message) VALUES (?, ?, ?, ?)""", (name.lower(), date_now, type, message))
        conn.commit()

def read_log(name: str, last_n = 10):
    """
    Read the most recent log entries for a given name.
    
    Args:
        name (str): The name to retrieve logs for
        last_n (int): Number of most recent entries to retrieve
        
    Returns:
        list: A list of tuples containing (datetime, type, message)
    """
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("""SELECT datetime, type, message FROM logs WHERE name = ? ORDER BY datetime DESC LIMIT ?""", (name.lower(), last_n))
        return reversed(cursor.fetchall())
