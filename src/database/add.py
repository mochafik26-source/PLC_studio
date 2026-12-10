import sqlite3

def add(id, name,dataType ,Type, address, value):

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
            (id, name,Data_Type, type, Pin, value)
            VALUES (?, ?, ?, ?, ?,?)
            """, (id,name, dataType,Type, address, value))
    else:
        cursor.execute("""
            UPDATE variables
            SET name = ?,
            Data_Type = ?,
            type = ?,
            Pin = ?,
            value = ?
            WHERE id = ?
            """, (name, dataType, Type,address, value, id))
    connection.commit()
    connection.close()
