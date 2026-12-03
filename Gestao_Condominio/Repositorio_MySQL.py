try: 
    from Gestao_Condominio.Conexao import Conectar 
except ModuleNotFoundError: 
    from Conexao import Conectar
    
try: 
    from Gestao_Condominio.models import Assembleia, Unidade, Pauta 
except ModuleNotFoundError: 
    from models import Assembleia, Unidade, Pauta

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

def Pendecias_por_Unidade(Unidade_id: int):
    Conexao = Conectar()
    try:
        Cursor = Conexao.cursor(dictionary=True)
        Cursor.execute("SELECT id, Unidade_id, descricao, valor, quitada FROM pendencias WHERE Unidade_id = %s AND quitada = 0", (Unidade_id,))
        return Cursor.fetchall
    finally:
        Conexao.close()

def Salvar_Pendencia(Unidade_id: int, descricao: str, valor: float) -> int:
    Conexao = Conectar()
    try:
        Cursor = Conexao.cursor()
        sql = "INSERT INTO Pendencia (Unidade_id, descricao, valor) VALUES (%s, %s, %s)"
        Cursor.execute(sql, (Unidade_id, descricao, valor))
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

def Salvar_Usuario(nome: str, email: str, perfil: str, senha_hash: str = '', Unidade_id: int = None, tipo: str = None) -> int:
    Conexao = Conectar()
    try:
        Cursor = Conexao.cursor()
        sql = """INSERT INTO Usuario (nome, email, perfil, senha_hash, Unidade_id, tipo) VALUES (%s, %s, %s, %s, %s, %s)"""
        Cursor.execute(sql, (nome, email.strip().lower(), perfil, senha_hash, Unidade_id, tipo))
        Conexao.commit()
        return Cursor.lastrowid
    finally:
        Conexao.close()


def Listar_Assembleias():
    Conexao = Conectar()
    try:
        Cursor = Conexao.cursor()
        sql = "SELECT id, titulo, data_hora, link_reuniao FROM Assembleia"
        Cursor.execute(sql)
        Linhas = Cursor.fetchall()

        lista_assembleias = []
        for row in Linhas:
            a = Assembleia(
                id=row[0], 
                titulo=row[1], 
                data_hora=row[2], 
                link_reuniao=row[3]
            )
            lista_assembleias.append(a)
        return lista_assembleias
    finally:
        Conexao.close()

def Assembleia_por_id(Assembleia_id: int):
    Conexao = Conectar()
    try:
        Cursor = Conexao.cursor()
        sql = "SELECT id, titulo, data_hora, link_reuniao, antecedencia_checkin_min, duracao_prevista_min FROM Assembleia WHERE id = %s"
        Cursor.execute(sql, (Assembleia_id,))
        row = Cursor.fetchone()
        if row:
            return Assembleia(
                        id=row[0], 
                        titulo=row[1], 
                        data_hora=row[2], 
                        link_reuniao=row[3],
                        antecedencia_checkin_min=row[4],
                        duracao_prevista_min=row[5]
                    )
        return None
    finally:
        Conexao.close()

def Salvar_Assembleia(titulo: str, data_hora: str, link_reuniao: str, antecedencia_checkin_min: int = 30, duracao_prevista_min: int = 240) -> int:
    Conexao = Conectar()
    try:
        Cursor = Conexao.cursor()
        sql = """INSERT INTO Assembleia (titulo, data_hora, link_reuniao, antecedencia_checkin_min, duracao_prevista_min) VALUES (%s, %s, %s, %s, %s)"""
        Cursor.execute(sql, (titulo, data_hora, link_reuniao, antecedencia_checkin_min, duracao_prevista_min))
        Conexao.commit()
        return Cursor.lastrowid
    finally:
        Conexao.close()


def Pautas_por_Assembleia(Assembleia_id: int):
    Conexao = Conectar()
    try:
        Cursor = Conexao.cursor(dictionary=True)
        Cursor.execute("SELECT * FROM Pauta WHERE Assembleia_id = %s ORDER BY id", (Assembleia_id,))
        return Cursor.fetchall()
    finally:
        Conexao.close()

def Salvar_Pauta(Assembleia_id: int, titulo: str, descricao: str, quorum_minimo: float = 0.50, duracao_min: int = 10) -> int:
    Conexao = Conectar()
    try:
        Cursor = Conexao.cursor()
        sql = """INSERT INTO Pauta (Assembleia_id, titulo, descricao, quorum_minimo, duracao_min) VALUES (%s, %s, %s, %s, %s)"""
        Cursor.execute(sql, (Assembleia_id, titulo, descricao, quorum_minimo, duracao_min))
        Conexao.commit()
        return Cursor.lastrowid
    finally:
        Conexao.close()


def Registrar_Checkin(Assembleia_id: int, Morador_id: int, Unidade_id: int, data_hora: str = None, voto_habilitado: bool = True) -> int:
    Conexao = Conectar()
    try:
        Cursor = Conexao.cursor()
        if data_hora:
            sql = """INSERT INTO Checkin (Assembleia_id, Morador_id, Unidade_id, data_hora, voto_habilitado) VALUES (%s, %s, %s, %s, %s)"""
            Cursor.execute(sql, (Assembleia_id, Morador_id, Unidade_id, data_hora, 1 if  voto_habilitado else 0))
        else:
            sql = """INSERT INTO Checkin (Assembleia_id, Morador_id, Unidade_id, data_hora, voto_habilitado) VALUES (%s, %s, %s, NOW(), %s)"""
            Cursor.execute(sql, (Assembleia_id, Morador_id, Unidade_id, 1 if  voto_habilitado else 0))
            
        Conexao.commit()
        return Cursor.lastrowid
    finally:
        Conexao.close()

def Registrar_Voto(Pauta_id: int, Unidade_id: int, Morador_id: int, opcao: str, peso: float = 1.0, data_hora: str = None) -> int:
    Conexao = Conectar()
    try:
        Cursor = Conexao.cursor()
        if data_hora:
            sql = """INSERT INTO Voto (Pauta_id, Unidade_id, Morador_id, opcao, peso, data_hora) VALUES (%s, %s, %s, %s, %s, %s)"""
            Cursor.execute(sql, (Pauta_id, Unidade_id, Morador_id, opcao, peso, data_hora))
        else:
            sql = """INSERT INTO Voto (Pauta_id, Unidade_id, Morador_id, opcao, peso, data_hora) VALUES (%s, %s, %s, %s, %s, NOW())"""
            Cursor.execute(sql, (Pauta_id, Unidade_id, Morador_id, opcao, peso))
        Conexao.commit()
        return Cursor.lastrowid
    finally:
        Conexao.close()


if __name__ == '__main__':
    print("Testando repositório completo do MySQL")
    try:
        id_Ass = Salvar_Assembleia("Assembleia Geral 2026", "2026-12-10 19:00:00", "https://meet.google.com/xyz")
        print(f"Assembleia criada com sucesso! ID: {id_Ass}")

        id_Pauta = Salvar_Pauta(id_Ass, "Aprovação do Orçamento Anual", "Votação para a previsão do orçamento para 2027")
        print(f"Pauta cadastrada com sucesso! ID: {id_Pauta}")

        Pauta = Pautas_por_Assembleia(id_Ass)
        print(f"Pautas encontradas na Assembleia {id_Ass}: {Pauta}")

    except Exception as erro:
        print(f"Erro ao testar repositório: {erro}")
