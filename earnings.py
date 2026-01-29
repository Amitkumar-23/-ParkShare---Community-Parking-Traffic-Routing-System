from db import get_connection


def total_earnings():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    SELECT SUM(b.hours * h.rate)
    FROM bookings b
    JOIN hosts h ON b.host_id = h.id
    """)

    result = cur.fetchone()[0]
    conn.close()

    if result is None:
        return 0
    return result
