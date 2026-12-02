import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def Conectar():
    return mysql.connector.connect(
       host=os.getenv('DB_HOST', 'localhost'),
       user=os.getenv('DB_USER', 'root'),
       password=os.getenv('DB_PASSWORD', ''),
       database=os.getenv('DB_NAME', 'Condominio'),
    )

if __name__ == '__main__':
    try:
        Conexao = Conectar()
        print("Conexão com MySQL realizada com sucesso!")
        Conexao.close()
    except Exception as erro:
        print(f"Erro ao conectar ao MySQL: {erro}")