from db import get_connection


def search_location(location):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM hosts WHERE location=? AND slots>0",
        (location,)
    )

    results = cur.fetchall()
    conn.close()

    if len(results) == 0:
        return "High Traffic / Blocked", []
    else:
        return "Parking Available", results
