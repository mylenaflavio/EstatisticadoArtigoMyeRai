# Comandos Executados para Coleta de Métricas

Para gerar os relatórios e evidências apresentadas no artigo, as seguintes ferramentas foram executadas na raiz do projeto (ou no diretório do código-fonte `httpie`). 

Os comandos exatos e seus respectivos parâmetros foram:

## 1. Ruff (11.518 alertas)
O Ruff foi executado na raiz do projeto, analisando todos os arquivos com todas as regras habilitadas (`--select ALL`):

```bash
python -m ruff check . --select ALL --output-format=json > ruff_out.json
```

## 2. Pylint (657 alertas)
O Pylint foi executado no diretório do código-fonte `httpie`:

```bash
python -m pylint httpie --output-format=json > pylint_out.json
```
*(Nota: O número exato pode variar ligeiramente dependendo da versão do Pylint ou Python, mas a ordem de grandeza e o comando permanecem consistentes).*

## 3. MyPy (277 alertas)
O MyPy foi utilizado para verificar a tipagem estática no diretório `httpie`:

```bash
python -m mypy httpie > mypy_out.txt
```

## 4. Bandit (35 alertas)
O Bandit buscou vulnerabilidades de segurança no diretório `httpie`:

```bash
python -m bandit -r httpie -f json -o bandit_out.json
```

---

## Como capturar as telas (Screenshots) para o Avaliador
Se o avaliador solicitar "capturas de tela" dos resultados, você pode rodar os comandos no seu terminal sem redirecionar para um arquivo (ou seja, tirando o `> arquivo.json`) para que os erros apareçam na tela, e então tirar um print.

Exemplos de comandos para print:
- `python -m ruff check . --select ALL`
- `python -m pylint httpie`
- `python -m mypy httpie`
- `python -m bandit -r httpie`

Também preparamos uma pasta `Evidencias_Artigo` contendo os relatórios JSON e TXT resultantes destas execuções, que você pode anexar como material suplementar.
