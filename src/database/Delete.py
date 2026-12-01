import sqlite3
def Delete(id, name):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM variables
    WHERE id = ? AND name = ?
    """, (id, name))
    conn.commit()
    conn.close()
