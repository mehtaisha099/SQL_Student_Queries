import sqlite3

conn = sqlite3.connect("company_db.db")
cursor = conn.cursor()

cursor.execute("""
SELECT name
FROM sqlite_master
WHERE type = 'table'
""")

tables = cursor.fetchall()

print("Tables in company_db.db:")
for table in tables:
    print(table[0])

conn.close()