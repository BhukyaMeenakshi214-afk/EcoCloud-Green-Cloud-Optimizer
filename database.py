import sqlite3

conn = sqlite3.connect('ecocloud.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS metrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cpu REAL,
    memory REAL,
    disk REAL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
''')

conn.commit()
conn.close()

print("Database and table created successfully!")
