import os
import mysql.connector
from dotenv import load_dotenv
from rdkit import Chem
from rdkit.Chem import Draw

load_dotenv()


def gerar_imagens(pasta_saida="imagens_moleculas"):
    os.makedirs(pasta_saida, exist_ok=True)

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("MYSQL_PASSWORD"),
        database="quimioinfo_db"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT nome, smiles FROM moleculas ORDER BY nome;")
    moleculas = cursor.fetchall()

    for nome, smiles in moleculas:
        mol = Chem.MolFromSmiles(smiles)
        if mol:
            caminho = os.path.join(pasta_saida, f"{nome.lower()}.png")
            Draw.MolToFile(mol, caminho, size=(400, 400))
            print(f"Imagem gerada: {caminho}")

    cursor.close()
    conn.close()


if __name__ == "__main__":
    gerar_imagens()