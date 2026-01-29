from db import get_connection


def add_host(location, rate, slots):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO hosts (location, rate, slots) VALUES (?, ?, ?)",
        (location, rate, slots)
    )

    conn.commit()
    conn.close()
