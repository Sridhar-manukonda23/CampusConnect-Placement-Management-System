import sqlite3

conn = sqlite3.connect("placement.db")
cursor = conn.cursor()

# Students Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE,
    branch TEXT,
    cgpa REAL,
    password TEXT
)
""")

# Admins Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS admins(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
""")

# Default Admin
cursor.execute("""
INSERT OR IGNORE INTO admins(username,password)
VALUES('admin','admin123')
""")

# Companies Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS companies(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name TEXT NOT NULL,
    role TEXT NOT NULL,
    package REAL,
    cgpa_required REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS applications(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    company_id INTEGER
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")