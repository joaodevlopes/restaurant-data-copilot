import pandas as pd
import random

random.seed(42)

restaurantes = [
    {"restaurant_id": 1, "name": "Unidade Savassi", "neighborhood": "Savassi"},
    {"restaurant_id": 2, "name": "Unidade Centro", "neighborhood": "Centro"},
    {"restaurant_id": 3, "name": "Unidade Pampulha", "neighborhood": "Pampulha"},
    {"restaurant_id": 4, "name": "Unidade Buritis", "neighborhood": "Buritis"},
    {"restaurant_id": 5, "name": "Unidade Santa Tereza", "neighborhood": "Santa Tereza"},
    {"restaurant_id": 6, "name": "Unidade Barreiro", "neighborhood": "Barreiro"},
    {"restaurant_id": 7, "name": "Unidade Venda Nova", "neighborhood": "Venda Nova"},
    {"restaurant_id": 8, "name": "Unidade Cidade Nova", "neighborhood": "Cidade Nova"},
]

df_restaurantes = pd.DataFrame(restaurantes)
df_restaurantes.to_csv("data/bronze/generated/restaurants.csv", index=False)
print("Restaurantes: ", df_restaurantes.shape )


produtos = [
    {"product_id": 1, "name": "Feijão tropeiro", "category": "prato", "price": 38.0, "cost": 14.0},
    {"product_id": 2, "name": "Frango com quiabo", "category": "prato", "price": 42.0, "cost": 16.0},
    {"product_id": 3, "name": "Tutu com lombo", "category": "prato", "price": 45.0, "cost": 19.0},
    {"product_id": 4, "name": "Vaca atolada", "category": "prato", "price": 48.0, "cost": 21.0},
    {"product_id": 5, "name": "Costelinha com canjiquinha", "category": "prato", "price": 46.0, "cost": 20.0},
    {"product_id": 6, "name": "Galinhada", "category": "prato", "price": 36.0, "cost": 13.0},
    {"product_id": 7, "name": "Bife acebolado", "category": "prato", "price": 34.0, "cost": 14.0},
    {"product_id": 8, "name": "Omelete com salada", "category": "prato", "price": 26.0, "cost": 8.0},
    {"product_id": 9, "name": "Pão de queijo", "category": "entrada", "price": 18.0, "cost": 5.0},
    {"product_id": 10, "name": "Torresmo", "category": "entrada", "price": 28.0, "cost": 10.0},
    {"product_id": 11, "name": "Mandioca frita", "category": "entrada", "price": 24.0, "cost": 7.0},
    {"product_id": 12, "name": "Linguiça acebolada", "category": "entrada", "price": 32.0, "cost": 13.0},
    {"product_id": 13, "name": "Caldo de feijão", "category": "entrada", "price": 16.0, "cost": 4.0},
    {"product_id": 14, "name": "Água", "category": "bebida", "price": 5.0, "cost": 1.5},
    {"product_id": 15, "name": "Refrigerante", "category": "bebida", "price": 8.0, "cost": 3.0},
    {"product_id": 16, "name": "Suco natural", "category": "bebida", "price": 12.0, "cost": 4.0},
    {"product_id": 17, "name": "Cerveja", "category": "bebida", "price": 14.0, "cost": 7.0},
    {"product_id": 18, "name": "Caipirinha", "category": "bebida", "price": 20.0, "cost": 6.0},
    {"product_id": 19, "name": "Café", "category": "bebida", "price": 6.0, "cost": 1.0},
    {"product_id": 20, "name": "Doce de leite", "category": "sobremesa", "price": 14.0, "cost": 4.0},
    {"product_id": 21, "name": "Pudim", "category": "sobremesa", "price": 16.0, "cost": 5.0},
    {"product_id": 22, "name": "Goiabada com queijo", "category": "sobremesa", "price": 15.0, "cost": 6.0},
    {"product_id": 23, "name": "Arroz doce", "category": "sobremesa", "price": 12.0, "cost": 3.0},
    {"product_id": 24, "name": "Sorvete", "category": "sobremesa", "price": 13.0, "cost": 5.0},
]

df_produtos = pd.DataFrame(produtos)
df_produtos.to_csv("data/bronze/generated/products.csv", index=False)
print(df_produtos.shape)


clima = pd.read_parquet("data/silver/weather.parquet")
feriados = pd.read_parquet("data/silver/holidays.parquet")
datas_feriado = list(feriados["date"])
dias = clima.to_dict("records")

CHUVA_FORTE_MM = 10
PEDIDOS_DIA_NORMAL = 120

def chance_por_canal(chuva_mm):
    if chuva_mm >=CHUVA_FORTE_MM:
        return[40,60]
    return [60,40]

def quantidade_de_pedidos(date):
    dia_semana = date.dayofweek
    if dia_semana == 4 or dia_semana == 5:
        quantidade = 168
    elif dia_semana == 0:
        quantidade = 96
    else:
        quantidade = 120
    return quantidade
        
pedidos = []

for dia in dias:
    pesos = chance_por_canal(dia["rain_mm"])  
    quantidade = quantidade_de_pedidos(dia["date"])
        
    if dia["date"] in datas_feriado:
        quantidade = round(quantidade * 1.25)
    
    for restaurante in restaurantes:
        for numero in range(quantidade):
            canal = random.choices(["presencial", "delivery"], weights=pesos)[0]
            
            pedidos.append({
                "order_id": len(pedidos) + 1,
                "date": dia["date"],
                "restaurant_id": restaurante["restaurant_id"],
                "channel": canal,
            })
    
df_pedidos = pd.DataFrame(pedidos)
print("Pedidos", df_pedidos.shape)
print(df_pedidos["channel"].value_counts(normalize=True))
print("De", df_pedidos["date"].min(), "até", df_pedidos["date"].max())

df_pedidos.to_csv("data/bronze/generated/orders.csv", index=False)
