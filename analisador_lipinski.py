import os
import mysql.connector
from dotenv import load_dotenv
from rdkit import Chem
from rdkit.Chem import Descriptors, rdMolDescriptors

load_dotenv()


def conectar_banco():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("MYSQL_PASSWORD"),
        database="quimioinfo_db"
    )

def analisar_molecula(nome, smiles):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"SMILES inválido para {nome}: {smiles}")

    formula = rdMolDescriptors.CalcMolFormula(mol)
    mw = round(Descriptors.MolWt(mol), 2)
    logp = round(Descriptors.MolLogP(mol), 2)
    hbd = Descriptors.NumHDonors(mol)
    hba = Descriptors.NumHAcceptors(mol)

    # Regra dos 5 de Lipinski:
    # MW <= 500, LogP <= 5, HBD <= 5, HBA <= 10
    violacoes = sum([
        mw > 500,
        logp > 5,
        hbd > 5,
        hba > 10
    ])
    passa_lipinski = violacoes <= 1

    return {
        "nome": nome,
        "smiles": smiles,
        "formula_molecular": formula,
        "peso_molecular": mw,
        "logp": logp,
        "hbd": hbd,
        "hba": hba,
        "violacoes_lipinski": violacoes,
        "passa_lipinski": passa_lipinski
    }


def salvar_molecula(cursor, dados):
    sql = """
        INSERT INTO moleculas (
            nome, smiles, formula_molecular, peso_molecular,
            logp, hbd, hba, violacoes_lipinski, passa_lipinski
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            nome = VALUES(nome),
            formula_molecular = VALUES(formula_molecular),
            peso_molecular = VALUES(peso_molecular),
            logp = VALUES(logp),
            hbd = VALUES(hbd),
            hba = VALUES(hba),
            violacoes_lipinski = VALUES(violacoes_lipinski),
            passa_lipinski = VALUES(passa_lipinski)
    """
    valores = (
        dados["nome"],
        dados["smiles"],
        dados["formula_molecular"],
        dados["peso_molecular"],
        dados["logp"],
        dados["hbd"],
        dados["hba"],
        dados["violacoes_lipinski"],
        dados["passa_lipinski"],
    )
    cursor.execute(sql, valores)


def listar_moleculas(cursor):
    cursor.execute("""
        SELECT nome, formula_molecular, peso_molecular, logp, hbd, hba,
               violacoes_lipinski, passa_lipinski
        FROM moleculas
        ORDER BY nome
    """)
    print("\n--- Resultados armazenados no MySQL ---")
    for row in cursor.fetchall():
        status = "SIM" if row[7] else "NÃO"
        print(
            f"{row[0]:<15} | Fórmula: {row[1]:<12} | MW: {row[2]:<7} | "
            f"LogP: {row[3]:<5} | HBD: {row[4]} | HBA: {row[5]:<2} | "
            f"Violações: {row[6]} | Passa Lipinski: {status}"
        )


def main():
    # Amostra inicial de fármacos conhecidos (SMILES)
    farmacos = [
        ("Aspirina", "CC(=O)OC1=CC=CC=C1C(=O)O"),
        ("Paracetamol", "CC(=O)NC1=CC=C(O)C=C1"),
        ("Ibuprofeno", "CC(C)CC1=CC=C(C=C1)C(C)C(=O)O"),
        ("Cafeína", "CN1C=NC2=C1C(=O)N(C(=O)N2C)C"),
        ("Atorvastatina", "CC(C)C1=C(C(=C(N1CCC(CC(CC(=O)O)O)O)C2=CC=C(C=C2)F)C3=CC=CC=C3)C(=O)NC4=CC=CC=C4"),
    ]

    conn = conectar_banco()
    cursor = conn.cursor()

    try:
        for nome, smiles in farmacos:
            dados = analisar_molecula(nome, smiles)
            salvar_molecula(cursor, dados)
        conn.commit()
        listar_moleculas(cursor)
    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    main()