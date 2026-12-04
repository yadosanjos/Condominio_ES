# 🏢 Sistema de Condomínios — Assembleia Virtual & Votação

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web_Framework-000000?style=flat&logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-Database-4479A1?style=flat&logo=mysql&logoColor=white)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-10B981?style=flat)

Projeto desenvolvido para a disciplina de **Engenharia de Software (2026)** — Profa. Dra. Luciana Zaina (**Grupo G8**).

O sistema consiste em uma plataforma Web para realização de **Assembleias de Condomínio Virtuais**, controle automatizado de **Check-in e Presença**, **Votação Ponderada por Fração Ideal** e **Painel Administrativo do Síndico**.

---

## 🚀 Funcionalidades Principais

* **📋 Painel de Assembleias e Pautas (`/`)**: Listagem de reuniões condominiais cadastradas, acompanhamento de pautas e visualização da apuração de resultados em tempo real com barras de progresso.
* **🛡️ Controle de Check-in e Presença (`US21.1`)**: Registro de presença dos moradores na assembleia com **barramento automatizado de inadimplência** (unidades com débitos pendentes no condomínio são impedidas de registrar presença).
* **🗳️ Votação Ponderada (`US21.2` & `US23.2`)**:
  * Cálculo automatizado do peso do voto conforme a fração ideal da unidade habitacional utilizando o **Padrão de Projeto GoF Strategy**.
  * Trava de voto único por unidade em cada pauta.
  * Validação de adimplência e presença antes da confirmação do voto.
* **👑 Área Administrativa do Síndico (`/Sindico`)**: Interface dedicada para cadastro de novas assembleias (com definição de link, antecedência de check-in e duração) e inclusão de pautas com quórum mínimo.

---

## 🛠️ Arquitetura e Padrão de Projeto (GoF)

O projeto segue a separação em camadas (**Apresentação / Rotas**, **Serviços / Regras de Negócio** e **Persistência / Repositório**), aplicando o padrão comportamental:

* **Strategy (`PesoPorFracaoIdeal`)**: Implementado na regra de cálculo de votos, permitindo calcular dinamicamente a ponderação do voto de cada condômino com base na fração ideal registrada para sua unidade, mantendo o código extensível para futuras regras de votação (ex.: voto unitário).

---

## 🧰 Tecnologias Utilizadas

| Camada | Tecnologias |
| :--- | :--- |
| **Backend** | Python 3, Flask, `mysql-connector-python` |
| **Banco de Dados** | MySQL Server |
| **Frontend** | HTML5, CSS3, Templates Jinja2 |

---

## 📁 Estrutura do Projeto

```text
.
├── app.py                      # Servidor Flask e rotas da aplicação Web
├── Gestao_Condominio/
│   ├── Repositorio_MySQL.py    # Persistência e consultas ao banco MySQL
│   └── servicos.py             # Regras de negócio, validações e Strategy
├── static/
│   └── style.css               # Estilização da interface Web
├── templates/
│   ├── index.html              # Página inicial (Dashboard de Assembleias)
│   ├── Assembleia_Detalhe.html # Tela de check-in, votação e apuração
│   └── Sindico.html            # Painel do Síndico (Cadastro de reuniões/pautas)
├── script.sql                  # Script SQL para criação do banco e tabelas
└── README.md                   # Documentação do projeto

---

## ⚙️ Como Executar o Projeto

### 1. Pré-requisitos
* **Python 3.x** instalado
* **MySQL Server** em execução

### 2. Configuração do Banco de Dados
Execute o arquivo `script.sql` no seu MySQL Workbench ou via terminal para criar o banco de dados e as tabelas necessárias:

```bash
mysql -u root -p < script.sql
```

*(Certifique-se de ajustar as credenciais de acesso — `host`, `user`, `password` e `database` — no arquivo `Gestao_Condominio/Repositorio_MySQL.py` conforme o seu ambiente local.)*

### 3. Instalação das Dependências
Clone o repositório, acesse a pasta do projeto e instale as bibliotecas necessárias:

```bash
# Crie e ative um ambiente virtual (opcional, mas recomendado)
python -m venv venv
venv\Scripts\activate      # No Windows
# source venv/bin/activate # No Linux/macOS

# Instale o Flask e o conector do MySQL
pip install flask mysql-connector-python
```

### 4. Executando a Aplicação
Inicie o servidor Flask:

```bash
python app.py
```

Após iniciar, acesse no navegador: **`http://127.0.0.1:5000/`**

---

## 👥 Autores (Grupo G8)

* Arthur Secario Lages
* Caio Samuel Silva Lage
* Giulia Namie Azeka
* Luis Miguel Oliveira Santana
* Yasmin dos Anjos Pinheiro