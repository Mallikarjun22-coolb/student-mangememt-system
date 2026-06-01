import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM students")

rows = cursor.fetchall()

print("\n----- STUDENT LIST -----\n")

for row in rows:
    print(f"ID: {row[0]}")
    print(f"Name: {row[1]}")
    print(f"USN: {row[2]}")
    print(f"Branch: {row[3]}")
    print("-" * 20)

conn.close()