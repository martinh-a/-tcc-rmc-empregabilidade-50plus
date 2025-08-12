from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE.parent / "data"
OUT = BASE.parent / "outputs"
OUT.mkdir(parents=True, exist_ok=True)

PADRAO = "bquxjob_*.csv"

RMC_CODES = [
    '3501608','3503802','3509502','3512803','3515152','3519071','3519097','3520509',
    '3522208','3524709','3531803','3532009','3533908','3536505','3537107','3545803',
    '3548005','3552403','3554508','3556701'
]

FILTRAR_ANOS = (2018, 2024)

def carregar(arquivo: Path) -> pd.DataFrame:
    df = pd.read_csv(arquivo, low_memory=False)
    df.columns = [c.strip().lower() for c in df.columns]

    if {'ano','categoria_movimentacao','total'}.issubset(df.columns):
        out = df[['ano','categoria_movimentacao','total']].copy()
        out = out.rename(columns={'categoria_movimentacao':'categoria'})
        out['categoria'] = out['categoria'].str.normalize('NFKD').str.encode('ascii','ignore').str.decode('ascii')
        out['categoria'] = out['categoria'].replace({'admissao':'admissao','demissao':'demissao'})
        return out

    if {'ano','id_municipio','admitidos_desligados'}.issubset(df.columns):
        tmp = df.copy()
        tmp['id_municipio'] = tmp['id_municipio'].astype(str)
        tmp = tmp[tmp['id_municipio'].isin(RMC_CODES)]
        if 'idade' in tmp.columns:
            tmp = tmp[pd.to_numeric(tmp['idade'], errors='coerce') >= 50]
        mapa = {1:'admissao',2:'demissao','1':'admissao','2':'demissao',10:'admissao',20:'demissao','10':'admissao','20':'demissao'}
        tmp['categoria'] = tmp['admitidos_desligados'].map(mapa)
        out = (tmp.groupby(['ano','categoria'], as_index=False).size().rename(columns={'size':'total'}))
        return out

    if {'ano','total'}.issubset(df.columns):
        return pd.DataFrame(columns=['ano','categoria','total'])

    return pd.DataFrame(columns=['ano','categoria','total'])

def main():
    arquivos = sorted(DATA.glob(PADRAO))
    if not arquivos:
        raise SystemExit(f'Nenhum arquivo CSV encontrado em {DATA.resolve()} com padrão {PADRAO}')
    dfs = [carregar(f) for f in arquivos]
    dados = pd.concat(dfs, ignore_index=True)
    dados = dados[(dados['ano'] >= FILTRAR_ANOS[0]) & (dados['ano'] <= FILTRAR_ANOS[1])]

    agg = (dados.groupby(['ano','categoria'], as_index=False)['total']
             .sum()
             .pivot(index='ano', columns='categoria', values='total')
             .fillna(0).astype(int).sort_index())

    for c in ['admissao','demissao']:
        if c not in agg.columns:
            agg[c] = 0

    anos = agg.index.to_list()
    adm  = agg['admissao'].to_list()
    dem  = agg['demissao'].to_list()

    plt.rcParams.update({'figure.autolayout': True})
    fig = plt.figure(figsize=(12,6))
    x = np.arange(len(anos)); largura = 0.38
    plt.bar(x - largura/2, adm, largura, label='admissões', color='black')
    plt.bar(x + largura/2, dem, largura, label='demissões', color='black')
    plt.title('Admissões x demissões — RMC (50+, 2018–2024)')
    plt.xlabel('Ano'); plt.ylabel('Total')
    plt.xticks(x, anos, rotation=0, ha='center')
    plt.legend(loc='best')

    saida = OUT / 'grafico_adm_dem_2018_2024.png'
    plt.savefig(saida, dpi=200)
    print(f'Gráfico salvo em: {saida}')

if __name__ == '__main__':
    main()
