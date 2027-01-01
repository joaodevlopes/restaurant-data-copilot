import json
import pandas as pd

caminho = "data/bronze/weather/extracted_at=2026-10-12/run_id=20261012T234054Z/weather.json"

# 1.abrir o json 

with open(caminho, encoding="utf-8") as f:
    dados = json.load(f)
    
#2 .Virar tabela
df = pd.DataFrame(dados["daily"])

#3. Arrumar data
df["time"] = pd.to_datetime(df["time"], format = "%Y-%m-%d")

#4. Procurar problemas
print("Linhas: ", len(df))
print("Datas repetidas: ", df["time"].duplicated().sum())
print("Vazios por coluna: ")
print(df.isna().sum())

if df["time"].duplicated().any():
    raise ValueError("Tem data repetida no clima")

if df.isna().any().any():
    raise ValueError("Tem valor vazio no clima")

# 5. Ajeitar os nomes das colunas
df = df.drop(columns=["precipitation_sum"])

df = df.rename(columns={
    "time": "date",
    "temperature_2m_mean" : "temp_mean",
    "temperature_2m_min": "temp_min",
    "temperature_2m_max": "temp_max",
    "rain_sum": "rain_mm",
})

df.to_parquet("data/silver/weather.parquet", index = False)
print("Salvo na prata: ", df.shape)

