import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

student_id = input("Enter Student ID to delete: ")

cursor.execute(
    "DELETE FROM students WHERE id=?",
    (student_id,)
)

conn.commit()

print("Student deleted successfully!")