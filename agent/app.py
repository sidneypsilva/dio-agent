import sqlite3

conn = sqlite3.connect("exemplo.db")
cursor = conn.cursor()

usuario_input = "admin"
status_input = "ativo"

query = "SELECT id, nome FROM usuarios WHERE username = ? AND status = ?"
cursor.execute(query, (usuario_input, status_input))

resultados = cursor.fetchall()
conn.close()