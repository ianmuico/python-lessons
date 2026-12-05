import sqlite3

conn = sqlite3.connect('identifier.db')

cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS users (
               id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL
               )""")

conn.commit()
conn.close()