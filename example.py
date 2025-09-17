import sqlite3

connection = sqlite3.connect('data.db')
cursor = connection.cursor()

cursor.execute("SELECT * FROM events WHERE date='2025.8.23'")
rows = cursor.fetchall()
print(rows)
