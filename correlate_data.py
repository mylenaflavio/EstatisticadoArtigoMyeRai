import json
import re
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

def normalize_path(path):
    path = path.replace('\\', '/')
    if 'httpie/' in path:
        return path[path.find('httpie/'):]
    return path

def get_ruff_counts():
    try:
        with open('ruff_results.json', 'r', encoding='utf-16') as f:
            data = json.load(f)
        counts = {}
        for item in data:
            fpath = normalize_path(item.get('filename', ''))
            counts[fpath] = counts.get(fpath, 0) + 1
        return counts
    except UnicodeError:
        with open('ruff_results.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
        counts = {}
        for item in data:
            fpath = normalize_path(item.get('filename', ''))
            counts[fpath] = counts.get(fpath, 0) + 1
        return counts
    except Exception as e:
        print(f"Ruff error: {e}")
        return {}

def get_bandit_counts():
    try:
        with open('bandit_results.json', 'r', encoding='utf-16') as f:
            data = json.load(f)
    except UnicodeError:
        with open('bandit_results.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        print(f"Bandit error: {e}")
        return {}
        
    counts = {}
    metrics = data.get('metrics', {})
    for fpath, stats in metrics.items():
        if fpath == '_totals': continue
        norm_path = normalize_path(fpath)
        total_alerts = stats.get('SEVERITY.HIGH', 0) + stats.get('SEVERITY.MEDIUM', 0) + stats.get('SEVERITY.LOW', 0)
        if total_alerts > 0:
            counts[norm_path] = total_alerts
    return counts

def get_pylint_counts():
    try:
        with open('pylint_results.json', 'r', encoding='utf-16') as f:
            data = json.load(f)
        counts = {}
        for item in data:
            fpath = normalize_path(item.get('path', ''))
            counts[fpath] = counts.get(fpath, 0) + 1
        return counts
    except UnicodeError:
        with open('pylint_results.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
        counts = {}
        for item in data:
            fpath = normalize_path(item.get('path', ''))
            counts[fpath] = counts.get(fpath, 0) + 1
        return counts
    except Exception as e:
        print(f"Pylint error: {e}")
        return {}

def get_mypy_counts():
    counts = {}
    pattern = re.compile(r'^(httpie.*?\.py):\d+:')
    try:
        with open('mypy_results.txt', 'r', encoding='utf-16') as f:
            for line in f:
                match = pattern.match(line)
                if match:
                    fpath = normalize_path(match.group(1))
                    counts[fpath] = counts.get(fpath, 0) + 1
        return counts
    except UnicodeError:
        with open('mypy_results.txt', 'r', encoding='utf-8') as f:
            for line in f:
                match = pattern.match(line)
                if match:
                    fpath = normalize_path(match.group(1))
                    counts[fpath] = counts.get(fpath, 0) + 1
        return counts
    except Exception as e:
        print(f"MyPy error: {e}")
        return {}

def main():
    ruff = get_ruff_counts()
    bandit = get_bandit_counts()
    pylint = get_pylint_counts()
    mypy = get_mypy_counts()

    # Get all unique files
    all_files = set(ruff.keys()) | set(bandit.keys()) | set(pylint.keys()) | set(mypy.keys())
    # Filter out empty or non-python paths just in case
    all_files = {f for f in all_files if f.endswith('.py')}

    data = []
    for f in all_files:
        data.append({
            'Arquivo': f,
            'Ruff': ruff.get(f, 0),
            'Pylint': pylint.get(f, 0),
            'MyPy': mypy.get(f, 0),
            'Bandit': bandit.get(f, 0)
        })

    df = pd.DataFrame(data)
    
    # Calculate Spearman correlation
    corr = df[['Ruff', 'Pylint', 'MyPy', 'Bandit']].corr(method='spearman')
    print("Correlação de Spearman:\n", corr)

    # Plot
    plt.figure(figsize=(8, 6))
    sns.heatmap(corr, annot=True, cmap='coolwarm', vmin=-1, vmax=1, fmt=".2f", linewidths=1)
    # Removing title as requested by previous styles
    # plt.title('Matriz de Correlação de Spearman (Alertas por Arquivo)', pad=20)
    plt.tight_layout()
    plt.savefig('figura6_correlacao.png', dpi=300)
    plt.close()

if __name__ == '__main__':
    main()
