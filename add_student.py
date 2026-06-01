import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

name = input("Enter Name: ")
usn = input("Enter USN: ")
branch = input("Enter Branch: ")

cursor.execute(
    "INSERT INTO students(name, usn, branch) VALUES (?, ?, ?)",
    (name, usn, branch)
)

conn.commit()

print("Student Added Successfully!")

conn.close()