# Evidências: Correlação Estatística

Esta pasta contém todos os scripts, fontes de dados e códigos utilizados para calcular a matriz de correlação estatística apresentada no artigo (Matriz de Correlação de Spearman). 

## Arquivos e Funcionalidades

### 1. `correlate_data.py`
Este é o script principal utilizado para gerar o Heatmap (Gráfico da Matriz de Correlação).
**O que ele faz:**
- Ele lê os relatórios JSON brutos de cada ferramenta (`ruff_results.json`, `pylint_results.json`, etc.).
- Conta quantos alertas foram disparados para cada arquivo `.py` do projeto.
- Agrupa esses dados em uma tabela cruzada (DataFrame do Pandas).
- Calcula a **Correlação de Spearman** (utilizando a função nativa `corr(method='spearman')` da biblioteca Pandas). Escolhemos Spearman em vez de Pearson porque a distribuição dos alertas de código geralmente não é normal, e a correlação de Spearman é baseada no ranqueamento (monotonicidade).
- Utiliza a biblioteca `seaborn` para desenhar o Heatmap e salvá-lo como imagem (`.png`).

### 2. `calc_spearman.py`
Um script auxiliar focado unicamente no cálculo matemático da correlação.
**O que ele faz:**
- Carrega os dados tabulados e consolidados da planilha `Dados_Artigo.xlsx` (Aba `Alertas por Arquivo`).
- Calcula a correlação de Spearman.
- Salva o resultado numérico direto de volta na planilha Excel (numa nova aba chamada `Correlacao Spearman`), para que possa ser lido como texto/tabela sem precisar olhar o gráfico.

### 3. Planilhas de Dados Brutos (`Dados_Artigo.xlsx`, `resultados_analise.csv`, etc.)
- Estas planilhas contêm os DataFrames exatos que alimentaram as funções estatísticas. 