import pandas as pd

COLUNAS = [
    "numero", "alimento", "umidade_pct", "energia_kcal", "energia_kj",
    "proteina_g", "lipideos_g", "colesterol_mg", "carboidrato_g", "fibra_g",
    "cinzas_g", "calcio_mg", "magnesio_mg", "numero_2", "manganes_mg",
    "fosforo_mg", "ferro_mg", "sodio_mg", "potassio_mg", "cobre_mg",
    "zinco_mg", "retinol_mcg", "re_mcg", "rae_mcg", "tiamina_mg",
    "riboflavina_mg", "piridoxina_mg", "niacina_mg", "vitamina_c_mg",
]

bruto = pd.read_excel("Taco-4a-Edicao.xlsx", sheet_name="CMVCol taco3",
                      header=None, usecols=range(len(COLUNAS)), names=COLUNAS)

# Quais linhas são alimentos?
numero = pd.to_numeric(bruto["numero"], errors="coerce")
eh_alimento = numero.notna()

# Quais linhas são títulos de categoria?
eh_categoria = (
    ~eh_alimento
    & bruto["numero"].notna()
    & bruto["alimento"].isna()
    & ~bruto["numero"].isin(["Número do", "Alimento"])
)

# Cada alimento herda a categoria que está acima dele
bruto["categoria"] = bruto["numero"].where(eh_categoria).ffill()

# Fica só com os alimentos
taco = bruto[eh_alimento].drop(columns="numero_2").copy()
taco["numero"] = taco["numero"].astype(int)
taco["alimento"] = taco["alimento"].str.strip()

print(taco.shape)
print(taco["categoria"].value_counts())

# Traços (tr) vira 0; NA, * e vazios viram valor ausente
nutrientes = taco.columns.difference(["numero", "alimento", "categoria"])

for col in nutrientes:
    texto = taco[col].astype(str).str.strip().str.lstrip(",").str.replace(",", ".")
    taco[col] = pd.to_numeric(texto.replace("Tr", "0"), errors="coerce")

taco.to_csv("taco_limpo.csv", index=False)

print(taco.dtypes)
print(taco.isna().sum())