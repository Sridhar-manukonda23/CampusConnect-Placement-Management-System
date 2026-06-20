import sqlite3

conn = sqlite3.connect("placement.db")
cursor = conn.cursor()

cursor.execute("""
INSERT INTO admins(username,password,role)
VALUES(?,?,?)
""", ("sridhar", "12345", "admin"))

conn.commit()
conn.close()

print("Normal Admin Added Successfully")
