import sqlite3

DB_NAME = "parkshare.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS hosts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        location TEXT,
        rate INTEGER,
        slots INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        host_id INTEGER,
        hours INTEGER
    )
    """)

    conn.commit()
    conn.close()
