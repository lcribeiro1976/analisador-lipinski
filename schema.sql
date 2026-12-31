CREATE DATABASE IF NOT EXISTS quimioinfo_db;
USE quimioinfo_db;

CREATE TABLE IF NOT EXISTS moleculas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    smiles VARCHAR(255) NOT NULL UNIQUE,
    formula_molecular VARCHAR(50),
    peso_molecular DECIMAL(10, 2),
    logp DECIMAL(10, 2),
    hbd INT,
    hba INT,
    violacoes_lipinski INT,
    passa_lipinski BOOLEAN,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);