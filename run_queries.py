import sqlite3

connection = sqlite3.connect("bluestock_mf.db")

with open("sql/queries.sql", "r", encoding="utf-8") as file:
    sql_script = file.read()

queries = sql_script.split(";")

for i, query in enumerate(queries, start=1):
    if query.strip():
        print(f"\n========== QUERY {i} ==========")
        try:
            cursor = connection.execute(query)
            rows = cursor.fetchall()

            print("Columns:", [col[0] for col in cursor.description])
            for row in rows[:10]:
                print(row)

            print("Rows returned:", len(rows))

        except sqlite3.Error as error:
            print("ERROR:", error)

connection.close()