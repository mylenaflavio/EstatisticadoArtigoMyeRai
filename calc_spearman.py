import pandas as pd

def calculate_spearman():
    df = pd.read_excel('Dados_Artigo.xlsx', sheet_name='Alertas por Arquivo')
    # Calculate Spearman correlation
    corr = df[['Ruff', 'Pylint', 'MyPy', 'Bandit']].corr(method='spearman')
    print("Matriz de Correlação de Spearman:\n")
    print(corr.to_string())
    
    # Let's also add it as a new tab to the Excel file
    with pd.ExcelWriter('Dados_Artigo.xlsx', mode='a', engine='openpyxl', if_sheet_exists='replace') as writer:
        corr.to_excel(writer, sheet_name='Correlacao Spearman')

if __name__ == '__main__':
    calculate_spearman()
