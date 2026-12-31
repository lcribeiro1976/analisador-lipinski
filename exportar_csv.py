import csv
import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def exportar_para_csv(nome_arquivo="resultados_lipinski.csv"):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("MYSQL_PASSWORD"),
        database="quimioinfo_db"
    )
    cursor = conn.cursor()
    cursor.execute("""
        SELECT nome, formula_molecular, peso_molecular, logp, hbd, hba, violacoes_lipinski, passa_lipinski
        FROM moleculas
        ORDER BY nome;
    """)
    linhas = cursor.fetchall()
    colunas = [desc[0] for desc in cursor.description]

    with open(nome_arquivo, mode="w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(colunas)
        for linha in linhas:
            linha_formatada = list(linha)
            linha_formatada[-1] = "SIM" if linha[-1] else "NÃO"
            writer.writerow(linha_formatada)

    cursor.close()
    conn.close()
    print(f"Planilha exportada com sucesso: {nome_arquivo}")


if __name__ == "__main__":
    exportar_para_csv()