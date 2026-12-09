import sqlite3


DB_PATH = "assi_v4.db"


def db_init() -> None:
    con = sqlite3.connect(DB_PATH)
    try:
        cur = con.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                user_id TEXT PRIMARY KEY,
                credits INTEGER NOT NULL DEFAULT 0
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS stock_categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price INTEGER NOT NULL DEFAULT 1
            )
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS stock_accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category_id INTEGER NOT NULL,
                account_data TEXT NOT NULL,
                is_sold INTEGER NOT NULL DEFAULT 0
            )
            """
        )
        con.commit()
    finally:
        con.close()


def get_credits(user_id: int) -> int:
    con = sqlite3.connect(DB_PATH)
    try:
        row = con.execute(
            "SELECT credits FROM users WHERE user_id=?",
            (str(user_id),),
        ).fetchone()
        return int(row[0]) if row else 0
    finally:
        con.close()


def add_credits(user_id: int, amount: int) -> int:
    con = sqlite3.connect(DB_PATH)
    try:
        con.execute(
            """
            INSERT INTO users (user_id, credits) VALUES (?, ?)
            ON CONFLICT(user_id) DO UPDATE SET credits = MAX(0, credits + ?)
            """,
            (str(user_id), max(0, amount), amount),
        )
        con.commit()
        row = con.execute(
            "SELECT credits FROM users WHERE user_id=?",
            (str(user_id),),
        ).fetchone()
        return int(row[0]) if row else 0
    finally:
        con.close()