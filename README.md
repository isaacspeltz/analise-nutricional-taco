# Análise nutricional com a Tabela TACO

Projeto em Python e Pandas com os dados da TACO (4ª edição, NEPA/Unicamp): 597 alimentos em 15 categorias.

## Como rodar
1. `pip install pandas openpyxl matplotlib`
2. Coloque `Taco-4a-Edicao.xlsx` na pasta
3. `python limpeza_taco.py`
4. `python analise_taco.py`

## Limpeza
- `Tr` (traços) virou 0
- `NA`, `*` e vazios ficaram como valores ausentes

## Resultados
- Carnes (22,3 g) e pescados (22,1 g) têm a maior média de proteína por 100 g.

![Proteína por categoria](proteina_por_categoria.png)
![Fibra por categoria](fibra_por_categoria.png)
![Alimentos com mais sódio](top_sodio.png)

## Limitações
Médias simples, sem considerar porções. Há muitos valores ausentes em fibra e vitamina C.