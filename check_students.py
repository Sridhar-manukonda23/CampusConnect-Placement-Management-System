import sqlite3

conn = sqlite3.connect("placement.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM students")

print(cursor.fetchall())

conn.close()