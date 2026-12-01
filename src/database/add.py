import sqlite3

def add(id, name,type, address, value):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO variables
        (id, name, type, Pin, value)
        VALUES (?, ?, ?, ?, ?)
    """, (id,name, type, address, value))

    connection.commit()
    connection.close()
