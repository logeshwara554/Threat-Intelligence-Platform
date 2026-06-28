import sqlite3

conn = sqlite3.connect("database.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS iocs(
id INTEGER PRIMARY KEY AUTOINCREMENT,
ioc_type TEXT,
ioc_value TEXT,
threat_level TEXT,
description TEXT,
date_added TEXT
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")

