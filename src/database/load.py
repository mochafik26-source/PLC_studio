import sqlite3
def load():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM variables")

    results = cursor.fetchall()
    conn.close()
    return results

def save(row):

    values = []

    for column in range(1, 5):
        item = table.item(row, column)
        values.append(item.text() if item else "")

    name, data_type, address, value = values

    print("Name:", name)
    print("Type:", data_type)
    print("Address:", address)
    print("Value:", value)

    print("-------------------")
