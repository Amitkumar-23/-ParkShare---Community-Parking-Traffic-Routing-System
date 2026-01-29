from db import get_connection


def book_slot(host_id, hours):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "UPDATE hosts SET slots = slots - 1 WHERE id=? AND slots>0",
        (host_id,)
    )

    cur.execute(
        "INSERT INTO bookings (host_id, hours) VALUES (?, ?)",
        (host_id, hours)
    )

    conn.commit()
    conn.close()
