import mysql.connector

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='',
    database='meu_banco_ads'
)
cursor = conn.cursor()

cursor.execute("SELECT * FROM noticias_ti")

for linha in cursor.fetchall():
    print(f"ID: {linha[0]} | Título: {linha[1]}")

cursor.close()
conn.close()