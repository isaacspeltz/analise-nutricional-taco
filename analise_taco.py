import pandas as pd
import matplotlib.pyplot as plt

taco = pd.read_csv("taco_limpo.csv")

# Em média, quantos gramas de proteína encontramos em 100 gramas de alimentos de cada categoria?
proteina_categoria = (
    taco.groupby("categoria")["proteina_g"]
    .mean()
    .sort_values(ascending=False)
)
dados = taco[(taco["energia_kcal"] > 0) & taco["proteina_g"].notna()].copy()
dados["prot_por_100kcal"] = dados["proteina_g"] / dados["energia_kcal"] * 100

tabela = proteina_categoria.round(1).reset_index(name="proteina (g) / 100 g")
print(tabela.to_string(index=False))


# Qual alimento oferece mais proteína a cada 100 kcal dentro de sua categoria?
dados = taco[(taco["energia_kcal"] > 0) & 
        taco["proteina_g"].notna()].copy()

dados["prot_por_100kcal"] = (
    dados["proteina_g"] / dados["energia_kcal"] * 100
)
indices = dados.groupby("categoria")["prot_por_100kcal"].idxmax()
melhores = dados.loc[indices].sort_values("prot_por_100kcal", ascending=False)

print("\nMelhor alimento de cada categoria (quantidade de proteína por 100 kcal):")
print(melhores[["categoria", "alimento", "prot_por_100kcal"]]
      .round(1).to_string(index=False))


# Quais são as 10 frutas que possuem a maior quantidade de vitamina C por 100 g?
frutas = taco[taco["categoria"] == "Frutas e derivados"]
top_vitc = frutas.nlargest(10, "vitamina_c_mg")

print("\nFrutas com mais vitamina C (mg por 100 g)")
print(top_vitc[["alimento", "vitamina_c_mg"]].round(1).to_string(index=False))

## Quais são os 10 alimentos com mais sódio por 100 g?
top_sodio = taco.nlargest(10, "sodio_mg")

print("\nAlimentos com mais sódio (mg por 100 g)")
print(top_sodio[["alimento", "categoria", "sodio_mg"]]
      .round(1).to_string(index=False))

# Em média, quantos gramas de fibra encontramos em 100 gramas de alimentos de cada categoria?
fibra_categoria = (
    taco.groupby("categoria")["fibra_g"]
    .mean()
    .dropna()
    .sort_values(ascending=False)
)

tabela_fibra = fibra_categoria.round(1).reset_index(name="fibra (g)")

print("\nFibra média por categoria (g por 100 g)")
print(tabela_fibra.to_string(index=False))

### Gráficos
def salvar_grafico(serie, titulo, eixo_x, arquivo):
    serie.sort_values().plot.barh(figsize=(10, 6))
    plt.title(titulo)
    plt.xlabel(eixo_x)
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(arquivo, dpi=150)
    plt.close()

salvar_grafico(proteina_categoria, "Proteína média por categoria",
               "g por 100 g", "proteina_por_categoria.png")

salvar_grafico(fibra_categoria, "Fibra média por categoria",
               "g por 100 g", "fibra_por_categoria.png")

salvar_grafico(top_sodio.set_index("alimento")["sodio_mg"], "Alimentos com mais sódio",
               "mg por 100 g", "top_sodio.png")