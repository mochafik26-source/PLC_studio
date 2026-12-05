import sqlite3
def Read():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT Pin, value FROM variables")

    result = cursor.fetchall()
    Pins = []
    conn.close()
    for i in range(len(result)):
        if result[i][1] == 'TRUE':
            Pins.append(result[i][0])
        else:
            pass

    return Pins
