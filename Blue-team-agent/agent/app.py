import sqlite3

def fazer_login(usuario, senha):
    # Conectar ao banco de dados SQLite
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()

    query = f"SELECT * FROM usuarios WHERE username='{usuario}' AND senha='{senha}'"

    # Consultar o banco de dados para verificar as credenciais do usuário
    cursor.execute(query)
    resultado = cursor.fetchone()
    # Fechar a conexão com o banco de dados
    conexao.close()

    if resultado:
        return True  # Login bem-sucedido
    else:
        return False  # Login falhou