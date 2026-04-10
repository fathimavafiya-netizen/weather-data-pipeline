import sqlite3

conn = sqlite3.connect("weather.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS weather (
    city TEXT,
    temperature REAL,
    humidity INTEGER,
    description TEXT,
    timestamp TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully!")