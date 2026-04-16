import sqlite3

connection = sqlite3.connect('traders_db')
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS top_trader(
               name TEXT,
               age INTEGER,
               equity FLOAT
               )
""")

cursor.execute("""
        INSERT INTO top_trader VALUES
        ('Chaos', 27, 904.64),
        ('Robot', 2, 10000.86),
        ('Fortune', 24, 80000.87)
""")

cursor.execute("SELECT * FROM top_trader")
all_trades = cursor.fetchall()

for trade in all_trades:
    print(f'Name: {trade[0]} Age: {trade[1]} Equity: {trade[2]}')

connection.commit()
connection.close()