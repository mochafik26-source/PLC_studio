import sqlite3

def add(id, name,type, address, value):

    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()
    cursor.execute("""
    SELECT * FROM variables
    WHERE id = ?
    """, (id,))

    result = cursor.fetchone()
    
    if result == None:
        cursor.execute("""
            INSERT INTO variables
            (id, name, type, Pin, value)
            VALUES (?, ?, ?, ?, ?)
            """, (id,name, type, address, value))
    else:
        cursor.execute("""
            UPDATE variables
            SET name = ?,
            type = ?,
            Pin = ?,
            value = ?
            WHERE id = ?
            """, (name, type,address, value, id))
    connection.commit()
    connection.close()
