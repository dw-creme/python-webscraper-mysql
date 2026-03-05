import requests
from bs4 import BeautifulSoup
import mysql.connector
from datetime import datetime

config = {
    'user': 'root',
    'password': '', 
    'host': 'localhost',
    'database': 'meu_banco_ads'
}

try:
    conn = mysql.connector.connect(**config)
    cursor = conn.cursor()
    print("✅ Conectado ao MySQL!")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS noticias_ti (
            id INT AUTO_INCREMENT PRIMARY KEY,
            titulo VARCHAR(255),
            link TEXT,
            data_coleta DATETIME
        )
    """)
except Exception as e:
    print(f"❌ Erro de conexão ou configuração: {e}")
    exit()

url = "https://news.ycombinator.com/"
try:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    itens = soup.find_all('span', class_='titleline')
    print(f"🔎 Encontradas {len(itens)} notícias no site.")
except Exception as e:
    print(f"❌ Erro ao acessar o site: {e}")
    exit()

novos_registros = 0

for item in itens[:10]:
    titulo = item.text
    link = item.find('a')['href']
    agora = datetime.now()
    
    cursor.execute("SELECT id FROM noticias_ti WHERE titulo = %s", (titulo,))
    existe = cursor.fetchone()
    
    if existe:
        print(f"⏭️  Pulando: {titulo[:40]}... (Já registrado)")
    else:
    
        sql = "INSERT INTO noticias_ti (titulo, link, data_coleta) VALUES (%s, %s, %s)"
        cursor.execute(sql, (titulo, link, agora))
        novos_registros += 1
        print(f"✨ Salvando: {titulo[:40]}...")

conn.commit()

print("-" * 30)
print(f"🚀 Processo finalizado!")
print(f"📊 Novas notícias inseridas: {novos_registros}")
print("-" * 30)

cursor.close()
conn.close()