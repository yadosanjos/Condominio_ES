from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Unidade:
    identificador: str
    fracao_ideal: float
    id: Optional[int] = None

@dataclass
class Usuario:
    nome: str
    email: str
    perfil: str 
    senha_hash: str = ''
    Unidade_id: Optional[int] = None
    tipo: Optional[str] = None
    id: Optional[int] = None

    def Perfil_Sindico(self) -> bool:
        return self.perfil == 'Sindico'

@dataclass
class Assembleia:
    titulo: str
    data_hora: datetime
    link_reuniao: str 
    antecedencia_checkin_min: int = 30
    duracao_prevista_min: int = 240
    id: Optional[int] = None

@dataclass
class Pauta:
    Assembleia_id: int
    titulo: str
    descricao: str 
    quorum_min: float = 0.50
    duracao_min: int = 10
    aberta_em: Optional[datetime] = None
    fechada_em: Optional[datetime] = None
    id: Optional[int] = None

@dataclass
class Checkin:
    Assembleia_id: int
    Morador_id: int
    Unidade_id: int
    data_hora: datetime
    voto_habilitado: bool = True 
    id: Optional[int] = None

@dataclass
class Voto:
    Pauta_id: int
    Unidade_id: int
    Morador_id: int
    opcao: str 
    peso: float
    data_hora: datetime
    id: Optional[int] = None

@dataclass
class Pendencia:
    Unidade_id: int
    descricao: str 
    valor: float
    quitada: bool = False
    id: Optional[int] = None


if __name__ == '__main__':
    print("Testando a criação de objetos")

    u1 = Unidade(identificador="Apto 202", fracao_ideal=0.15)
    print(f"Unidade criada: {u1} (ID inicial: {u1.id})")

    User1 = Usuario(nome="Ana Silva", email="ana@email.com", perfil="Morador")
    print(f"Usuário {User1.nome} é síndico? {User1.Perfil_Sindico()}")

    User2 = Usuario(nome="Carlos Síndico", email="carlos@email.com", perfil="Sindico")
    print(f"Usuário {User2.nome} é síndico? {User2.Perfil_Sindico()}")