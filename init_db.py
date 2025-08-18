# init_db.py
import sqlite3, os

DB_PATH = os.path.join("data", "sample.db")

# ensure data folder exists
os.makedirs("data", exist_ok=True)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Drop old students table if exists
cursor.execute("DROP TABLE IF EXISTS students")

# Create fresh students table
cursor.execute("""
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    grade TEXT
)
""")

# Insert sample data
cursor.executemany("""
INSERT INTO students (name, age, grade) VALUES (?, ?, ?)
""", [
    ("Alice", 20, "A"),
    ("Bob", 22, "B"),
    ("Charlie", 21, "A"),
    ("Diana", 23, "C"),
])

conn.commit()
conn.close()

print(f"Database recreated at {DB_PATH}")
