import json
import pandas as pd

caminho = "data/bronze/holidays/extracted_at=2026-10-17/run_id=20261017T042430Z/holidays.json"

#1. Abrir o arquivo
with open(caminho, encoding="utf-8") as f: 
    dados = json.load(f)
    
#2 .Virar tabela

df = pd.DataFrame(dados)
   
#3. Trocar tipos incorretos

df["date"] = pd.to_datetime(df["date"], format= "%Y-%m-%d")

#4. Fazer testes

print("Linhas : ", len(df))
print("Datas repetidas: ", df["date"].duplicated().sum())
print("Vazio por coluna: ", df.isna().sum())

if df["date"].duplicated().any():
    raise ValueError("Tem data repetida nos feriados")

if df.isna().any().any():
    raise ValueError("Tem valor vazio nos feriados")

#5 Criar parquet e arquivo da prata

df.to_parquet("data/silver/holidays.parquet", index=False )
print("Salvo na prata", df.shape)


