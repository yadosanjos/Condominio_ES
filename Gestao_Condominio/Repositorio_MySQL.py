import mysql.connector
from Conexao import Conectar

def Listar_Unidades():
    Conexao = Conectar()
    try:
        Cursor = Conexao.cursor(dictionary=True)
        Cursor.execute("SELECT id, identificador, fracao_ideal FROM Unidade ORDER BY identificador")
        return Cursor.fetchall()
    finally:
        Conexao.close()

def Unidade_por_id(Unidade_id: int):
    Conexao = Conectar()
    try:
        Cursor = Conexao.cursor(dictionary=True)
        Cursor.execute("SELECT id, identificador, fracao_ideal FROM Unidade WHERE id = %s", (Unidade_id,))
        return Cursor.fetchone()
    finally:
        Conexao.close()

def Salvar_Unidade(identificador: str, fracao_ideal: float) -> int:
    Conexao = Conectar()
    try:
        Cursor = Conexao.cursor()
        sql = "INSERT INTO Unidade (identificador, fracao_ideal) VALUES (%s, %s)"
        Cursor.execute(sql, (identificador, fracao_ideal))
        Conexao.commit()
        return Cursor.lastrowid
    finally:
        Conexao.close()

def Usuario_por_Email(email: str):
    Conexao = Conectar()
    try:
        Cursor = Conexao.cursor(dictionary=True)
        Cursor.execute("SELECT id, nome, email, perfil, senha_hash, unidade_id, tipo FROM Usuario WHERE email = %s", (email.strip().lower(),))
        return Cursor.fetchone()
    finally:
        Conexao.close()

def Salavar_Usuario(nome: str, email: str, perfil: str, senha_hash: str = '', Unidade_id: int = None, tipo: str = None) -> int:
    Conexao = Conectar()
    try:
        Cursor = Conexao.cursor()
        sql = """INSERT INTO Usuario (nome, email, perfil, senha_hash, Unidade_id, tipo)"""
        Cursor.execute(sql, (nome, email.strip().lower(), perfil, senha_hash, Unidade_id, tipo))
        Conexao.commit()
        return Cursor.lastrowid
    finally:
        Conexao.close()


if __name__ == '__main__':
    print("Testando funções do repositório MySQL")
    try:
        id_Unidade = Salvar_Unidade("Apto 101", 0.2500)
        print(f"Unidade 'Apto 101' cadastrada com sucesso! ID gerado: {id_Unidade}")

        Unidade = Listar_Unidades()
        print(f"Unidades no banco: {Unidade}")

    except Exception as erro:
        print(f"Erro ao testar repositório: {erro}")