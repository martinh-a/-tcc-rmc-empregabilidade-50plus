from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE.parent / "data"
OUT = BASE.parent / "outputs"
OUT.mkdir(parents=True, exist_ok=True)

def carregar_tabela():
    candidatos = list(DATA.glob('tic_domicilios_2024_individuos_tabela_proporcao*.xlsx'))               or list(DATA.glob('individuos_tabela_proporcao*.xlsx'))               or list(DATA.glob('*individuos*proporcao*.xlsx'))
    if candidatos:
        xls = pd.ExcelFile(candidatos[0])
        for guia in xls.sheet_names:
            df = pd.read_excel(candidatos[0], sheet_name=guia, header=None)
            if df.astype(str).apply(lambda s: s.str.contains('FAIXA.*ET[ÁA]RIA', case=False, regex=True)).any().any():
                return df

    candidatos = list(DATA.glob('*proporcao*.csv'))
    for arq in candidatos:
        try:
            df = pd.read_csv(arq, header=None)
        except UnicodeDecodeError:
            df = pd.read_csv(arq, header=None, sep=';', encoding='latin-1')
        if df.astype(str).apply(lambda s: s.str.contains('FAIXA.*ET[ÁA]RIA', case=False, regex=True)).any().any():
            return df

    raise SystemExit("Não encontrei tabela com 'FAIXA ETÁRIA' em data/")

def normalizar(df):
    inicio = df.apply(lambda s: s.astype(str).str.contains('FAIXA.*ET[ÁA]RIA', case=False, regex=True)).any(axis=1).idxmax()
    df = df.iloc[inicio:].reset_index(drop=True).iloc[:, :6]
    df.columns = ['Grupo','Faixa','Sim','Nao','Nao_sabe','Nao_respondeu']

    faixa = df[df['Grupo'].astype(str).str.contains('FAIXA.*ET[ÁA]RIA', case=False, regex=True)].copy()
    faixa['Sim'] = (faixa['Sim'].astype(str).str.replace('%','',regex=False).str.replace(',','.',regex=False))
    faixa['Sim'] = pd.to_numeric(faixa['Sim'], errors='coerce')
    return faixa[['Faixa','Sim']].dropna()

def main():
    raw = carregar_tabela()
    faixa = normalizar(raw)

    fig, ax = plt.subplots(figsize=(10,6))
    ax.bar(faixa['Faixa'], faixa['Sim'], color='black')
    ax.set_title('Proporção de usuários de internet por faixa etária (PNAD Contínua TIC 2024)')
    ax.set_xlabel('Faixa etária'); ax.set_ylabel('Proporção de usuários (%)')
    ax.tick_params(axis='x', rotation=30)
    fig.tight_layout()

    saida = OUT / 'grafico_proporcao_internet_faixa_etaria_pnad_tic_2024.png'
    plt.savefig(saida, dpi=200)
    print(f'Gráfico salvo em: {saida}')

if __name__ == '__main__':
    main()
