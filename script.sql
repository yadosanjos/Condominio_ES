CREATE DATABASE IF NOT EXISTS Condominio;
USE Condominio;

CREATE TABLE IF NOT EXISTS Usuario(
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(250) NOT NULL UNIQUE,
    email VARCHAR(250) NOT NULL UNIQUE,
    perfil ENUM('Sindico', 'Morador') NOT NULL,
    senha_hash VARCHAR(250) NOT NULL DEFAULT '',
    Unidade_id INT NULL,
    FOREIGN KEY (Unidade_id) REFERENCES Unidade(id)
);

CREATE TABLE IF NOT EXISTS Unidade(
    id INT AUTO_INCREMENT PRIMARY KEY,
    identificador VARCHAR(20) NOT NULL UNIQUE,
    fracao_ideal DECIMAL(5, 4) NOT NULL CHECK (fracao_ideal > 0 AND fracao_ideal <= 1)
);

CREATE TABLE IF NOT EXISTS Assembleia(
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(150) NOT NULL,
    data_hora DATETIME NOT NULL,
    link_reuniao VARCHAR(250) NOT NULL,
    edital_publicado TINYINT(1) NOT NULL DEFAULT 0,
    antecedencia_checkin_min INT NOT NULL,
    duracao_prevista_min INT NOT NULL
);

CREATE TABLE IF NOT EXISTS Pauta(
    id INT AUTO_INCREMENT PRIMARY KEY,
    Assembleia_id INT NOT NULL,
    titulo VARCHAR(150) NOT NULL,
    descricao TEXT NULL,
    quorum_minimo DECIMAL(5, 4) NOT NULL,
    duracao_min INT NOT NULL,
    status ENUM('Cadastrada', 'Aberta', 'Encerrada') NOT NULL DEFAULT 'cadastrada',
    aberta_em DATETIME NOT NULL,
    encerrada_em DATETIME NOT NULL,
    motivo_encerramento VARCHAR(250) NOT NULL,
    FOREIGN KEY (Assembleia_id) REFERENCES Assembleia(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS Voto(
    id INT AUTO_INCREMENT PRIMARY KEY,
    Pauta_id INT NOT NULL,
    Unidade_id INT NOT NULL,
    Morador_id INT NOT NULL,
    opcao ENUM('A_favor', 'Contra', 'Abstencao') NOT NULL,
    peso DECIMAL(5, 4) NOT NULL,
    data_hora DATETIME NOT NULL,
    UNIQUE KEY uq_voto_fracao (Pautas_id, Unidade_id),
    FOREIGN KEY (Pauta_id) REFERENCES Pauta(id),
    FOREIGN KEY (Unidade_id) REFERENCES Unidade(id),
    FOREIGN KEY (Morador_id) REFERENCES Usuario(id)
)