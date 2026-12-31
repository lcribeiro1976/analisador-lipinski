# Analisador de Propriedades Moleculares (Regra de Lipinski)

Projeto de quimioinformática desenvolvido em **Python** integrado ao **MySQL** para calcular descritores físico-químicos de fármacos a partir de estruturas **SMILES** e realizar a triagem de *drug-likeness* com base na **Regra dos 5 de Lipinski**.

## Objetivo

Unir conceitos de **Química Medicinal** e **Farmacologia** com práticas de **Ciência da Computação** (automação de scripts, manipulação de bibliotecas científicas e modelagem de banco de dados relacional).

O script:
1. Lê moléculas em formato **SMILES**;
2. Calcula a fórmula molecular, peso molecular (MW), LogP, doadores (HBD) e aceptores (HBA) de ligação de hidrogênio usando o **RDKit**;
3. Verifica o número de violações da Regra de Lipinski;
4. Armazena e atualiza os resultados em um banco de dados **MySQL**;
5. Exibe no terminal a tabela consolidada dos compostos analisados.

## Regra dos 5 de Lipinski

A regra avalia a probabilidade de um composto apresentar boa biodisponibilidade oral com base nos seguintes critérios:
- **Peso Molecular (MW):** ≤ 500 Da
- **LogP (lipofilicidade):** ≤ 5
- **Doadores de ligação de hidrogênio (HBD):** ≤ 5
- **Aceptores de ligação de hidrogênio (HBA):** ≤ 10

> Neste projeto, moléculas com até **1 violação** são classificadas como aprovadas (`passa_lipinski = True`).

## Tecnologias Utilizadas

- **Python 3**
- **RDKit** (cálculo de descritores moleculares)
- **MySQL** (armazenamento relacional)
- **mysql-connector-python** (integração Python ↔ MySQL)

## Estrutura do Repositório

```text
.
├── analisador_lipinski.py   # Script principal de análise e persistência no banco
├── schema.sql               # Script DDL para criação do banco e da tabela
├── requirements.txt         # Dependências do projeto
└── README.md                # Documentação do projeto