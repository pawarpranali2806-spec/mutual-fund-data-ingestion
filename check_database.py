
import sqlite3

connection = sqlite3.connect("bluestock_mf.db")
cursor = connection.cursor()

tables = cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table'
    ORDER BY name
""").fetchall()

print("========== DATABASE TABLES ==========")

for (table,) in tables:
    print(f"\nTABLE: {table}")

    columns = cursor.execute(
        f'PRAGMA table_info("{table}")'
    ).fetchall()

    for column in columns:
        print(column[1], "-", column[2])

connection.close()
