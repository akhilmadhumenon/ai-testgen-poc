import sqlite3
import json

DB_PATH = "traceability.db"

def init_db():
    """Initialize SQLite DB and return connection"""
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS traceability (
            req_id TEXT,
            test_case_id TEXT,
            testcase_json TEXT,
            status TEXT
        )
    """)
    conn.commit()
    return conn

def save_testcase(conn, tc: dict):
    """Save a testcase JSON into the DB"""
    conn.execute(
        "INSERT INTO traceability VALUES (?,?,?,?)",
        (
            tc["req_id"],
            tc["test_case_id"],
            json.dumps(tc),
            tc.get("status", "pending_review"),
        ),
    )
    conn.commit()

def update_status(conn, test_case_id: str, status: str):
    """Update approval status of a testcase"""
    conn.execute(
        "UPDATE traceability SET status = ? WHERE test_case_id = ?",
        (status, test_case_id),
    )
    conn.commit()

def fetch_all(conn):
    """Fetch all testcases"""
    cur = conn.cursor()
    cur.execute("SELECT req_id, test_case_id, testcase_json, status FROM traceability")
    rows = cur.fetchall()
    return rows
