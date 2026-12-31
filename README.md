# Análise nutricional com a Tabela TACO

Projeto em Python com Pandas e scikit-learn usando os dados da TACO (4ª edição, NEPA/Unicamp): 597 alimentos em 15 categorias.

## Como rodar
1. `pip install pandas openpyxl matplotlib scikit-learn`
2. Coloque `Taco-4a-Edicao.xlsx` na pasta
3. `python limpeza_taco.py`
4. `python analise_taco.py`
5. `python prever_calorias.py` (pede os nutrientes de um alimento no terminal)

## Limpeza
- `Tr` (traços) virou 0
- `NA`, `*` e vazios ficaram como valores ausentes

## Resultados

### Proteína
- Carnes (22,3 g) e pescados (22,1 g) têm a maior média de proteína por 100 g, seguidos das leguminosas (15,5 g).
- Em proteína por 100 kcal, a corvina grande cozida lidera (23,4 g), seguida da clara de ovo cozida (22,6 g).

![Proteína por categoria](proteina_por_categoria.png)

### Fibra
- Entre as categorias bem representadas, leguminosas (13,7 g) e nozes e sementes (11,9 g) se destacam.
- Miscelâneas aparece em primeiro (14,6 g), mas com apenas 4 alimentos com dado, o que pede cautela.

![Fibra por categoria](fibra_por_categoria.png)

### Sódio
- Os maiores valores são de sal, temperos e caldos em tablete, usados em pequenas quantidades.
- Entre os demais, destaca-se o bacalhau salgado cru (cerca de 13.600 mg por 100 g), antes do dessalgue.

![Alimentos com mais sódio](top_sodio.png)

### Vitamina C
- Entre as frutas, a acerola crua lidera (cerca de 941 mg por 100 g), bem à frente do caju (219 mg).

## Previsão de calorias

Estimativa da energia (kcal por 100 g) a partir de proteína, lipídeos, carboidrato e fibra, com o script `prever_calorias.py`.

| Método             | MAE (kcal) |
|--------------------|-----------:|
| Média (referência) |      143,1 |
| Fórmula 4-4-9      |        9,8 |
| Árvore de decisão  |       18,0 |
| Random Forest      |       17,0 |

A fórmula 4-4-9 teve o menor erro, pois a energia é calculada quase diretamente a partir dos macronutrientes.

### Teste com rótulos

Nos modelos, o carboidrato informado foi o do rótulo somado à fibra, como na TACO. Na fórmula, foi usado o carboidrato do rótulo.

- Pasta de amendoim (604 kcal no rótulo): fórmula 608 kcal, Random Forest 527 kcal.
- Snickers (483 kcal no rótulo): Random Forest 447 kcal.

## Limitações
- Médias simples, sem considerar porções.
- Há muitos valores ausentes em fibra e vitamina C.
- Os erros dos modelos vêm de uma única divisão entre treino e validação.
- A base é pequena para treinar os modelos.
- Dois rótulos são poucos para avaliar o modelo.