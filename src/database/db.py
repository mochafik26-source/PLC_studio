import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()


cursor.execute("""
    CREATE TABLE IF NOT EXISTS variables (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        type TEXT NOT NULL,
        Pin TEXT NOT NULL,
        value TEXT
    )
""")
cursor.execute("""
    INSERT INTO variables (name, type, Pin, value)
    VALUES (?, ?, ?, ?)
""", ("Motor", "BOOL", "Q0.0", "0"))
conn.commit()
cursor.execute("SELECT * FROM variables")

results = cursor.fetchall()
print(results)
conn.close()
