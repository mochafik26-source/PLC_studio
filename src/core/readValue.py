import sqlite3
def Read():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT Pin, value FROM variables")

    result = cursor.fetchall()

    conn.close()
    for i in range(len(result)):
        if result[i][1] == '0':
            print(result[i])
        else:
            pass
Read()
