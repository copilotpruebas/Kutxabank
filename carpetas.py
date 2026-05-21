import os

folders = [
    "kutxa_cartera/src/models", "kutxa_cartera/src/repositories", "kutxa_cartera/src/services", "kutxa_cartera/src/utils",
    "kutxa_cartera/tests", "kutxa_cartera/docs", "kutxa_cartera/config",
    "kutxa_mercado/src/models", "kutxa_mercado/src/repositories", "kutxa_mercado/src/services", "kutxa_mercado/src/utils",
    "kutxa_mercado/tests", "kutxa_mercado/docs", "kutxa_mercado/config"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "__init__.py"), "w") as f: pass

with open("main.py", "w") as f: pass
print("✅ Estructura de Kutxabank Investment creada.")