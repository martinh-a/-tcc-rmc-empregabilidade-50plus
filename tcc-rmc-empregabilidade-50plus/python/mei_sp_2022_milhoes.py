from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE.parent / "data"
OUT = BASE.parent / "outputs"
OUT.mkdir(parents=True, exist_ok=True)

ARQUIVO_XLSX = DATA / 'tabela9591.xlsx'
NOME_ABA = 0
UF_ALVO = 'São Paulo'

def localizar_colunas(df):
    alvos = ['Até 29 anos','De 30 a 39 anos','De 40 a 49 anos','De 50 anos ou mais']
    mapeamento = {}
    topo = df.head(12)
    for col in df.columns:
        serie = topo[col].astype(str).str.strip()
        for alvo in alvos:
            if any(alvo in s for s in serie):
                mapeamento[alvo] = col
    col_territorio = None
    for col in df.columns:
        if topo[col].astype(str).str.contains('Brasil|Sudeste|São Paulo', regex=True).any():
            col_territorio = col; break
    if not col_territorio:
        col_territorio = df.columns[0]
    mapeamento['Territorio'] = col_territorio
    return mapeamento

def carregar_linha_sp(caminho: Path, sheet):
    df = pd.read_excel(caminho, sheet_name=sheet)
    cols = localizar_colunas(df)
    col_t = cols['Territorio']
    c_29, c_30, c_40, c_50 = cols['Até 29 anos'], cols['De 30 a 39 anos'], cols['De 40 a 49 anos'], cols['De 50 anos ou mais']

    linha_sp = df[df[col_t].astype(str).str.strip() == UF_ALVO]
    if linha_sp.empty:
        raise RuntimeError(f"Não encontrei a linha de '{UF_ALVO}' na planilha.")
    linha_sp = linha_sp.iloc[0]

    ate_29     = pd.to_numeric(linha_sp[c_29], errors='coerce')
    de_30_a_39 = pd.to_numeric(linha_sp[c_30], errors='coerce')
    de_40_a_49 = pd.to_numeric(linha_sp[c_40], errors='coerce')
    mais_50    = pd.to_numeric(linha_sp[c_50], errors='coerce')
    if any(pd.isna([ate_29, de_30_a_39, de_40_a_49, mais_50])):
        raise RuntimeError('Algum valor veio vazio/NaN. Verifique a planilha/aba.')

    return ate_29, de_30_a_39, de_40_a_49, mais_50

def main():
    if not ARQUIVO_XLSX.exists():
        raise SystemExit(f"Arquivo não encontrado: {ARQUIVO_XLSX.resolve()}")

    ate_29, de_30_a_39, de_40_a_49, mais_50 = carregar_linha_sp(ARQUIVO_XLSX, NOME_ABA)
    menos_50 = ate_29 + de_30_a_39 + de_40_a_49

    categorias = ['Menos de 50 anos','50 anos ou mais']
    valores = [menos_50, mais_50]

    fig, ax = plt.subplots(figsize=(8,6))
    ax.bar(categorias, valores, color='black')

    def fmt_milhoes(n): return f"{n/1_000_000:.2f} mi"
    for b in ax.patches:
        h = b.get_height()
        ax.annotate(fmt_milhoes(h), (b.get_x() + b.get_width()/2, h),
                    xytext=(0, 6), textcoords='offset points',
                    ha='center', va='bottom', fontsize=10)

    ax.set_title('Número de MEIs — São Paulo (2022)')
    ax.set_xlabel('Faixa etária')
    ax.set_ylabel('Quantidade de MEIs (em milhões)')
    ax.set_ylim(0, max(valores) * 1.15)
    fig.tight_layout()

    saida = OUT / 'grafico_mei_sp_2022_milhoes.png'
    plt.savefig(saida, dpi=300, bbox_inches='tight')
    print(f'Gráfico salvo em: {saida}')

if __name__ == '__main__':
    main()
