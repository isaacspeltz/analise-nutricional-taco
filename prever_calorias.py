import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

df = pd.read_csv("taco_limpo.csv")

features = ["proteina_g", "lipideos_g", "carboidrato_g", "fibra_g"]
target = "energia_kcal"
colunas = features + [target]

df[colunas] = df[colunas].replace("Tr", 0).apply(pd.to_numeric,errors='coerce')
                                            #converte os valores das colunas para numérico, 
                                            # substituindo valores não numéricos por NaN
df = df.dropna(subset=colunas)
#Remove linhas com valores NaN nas colunas especificadas

X_train, X_val, y_train, y_val = train_test_split(
    df[features], df[target], random_state=1
)

media = [y_train.mean()] * len(y_val)
print("Média:", mean_absolute_error(y_val, media))

formula = 4 * X_val["proteina_g"] + 9 * X_val["lipideos_g"] + 4 * X_val["carboidrato_g"]
print("Fórmula:", mean_absolute_error(y_val, formula))

modelos = {
    "Árvore": DecisionTreeRegressor(random_state=1),
    "Floresta": RandomForestRegressor(random_state=1)
}

for nome, modelo in modelos.items():
    modelo.fit(X_train, y_train)
    previsão = modelo.predict(X_val)
    print(f"{nome}", mean_absolute_error(y_val, previsão))

print("\nInforme os valores por 100 g (use ponto nos decimais)")

valores = {}
for coluna in features:
    valores[coluna] = float(input(f"{coluna}: ").strip().replace(",", "."))

alimento = pd.DataFrame([valores])
estimativa = modelos["Floresta"].predict(alimento)[0]
print(f"Estimativa: {estimativa:.0f} kcal por 100 g")