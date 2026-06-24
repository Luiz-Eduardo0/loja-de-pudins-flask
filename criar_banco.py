import sqlite3

conn = sqlite3.connect('loja_pudins.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS pedidos(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               nome_cliente TEXT NOT NULL,
               sabor TEXT NOT NULL,
               quantidade INTEGER NOT NULL
               )
''')

conn.commit()
conn.close()

print("Banco de dados criado com sucesso!")