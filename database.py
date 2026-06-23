import sqlite3

conn = sqlite3.connect('flood.db')

cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS flood_logs(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    water_level INTEGER,
    status TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
''')

conn.commit()
conn.close()

print("Database Created")