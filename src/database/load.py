import sqlite3
def load():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM variables")

    results = cursor.fetchall()
    conn.close()
    return results


