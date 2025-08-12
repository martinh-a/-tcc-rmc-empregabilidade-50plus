from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE.parent / "data"
OUT = BASE.parent / "outputs"
OUT.mkdir(parents=True, exist_ok=True)

ARQ = DATA / "tabela9543.csv"

municipios_rmc = [
    'Americana (SP)','Artur Nogueira (SP)','Campinas (SP)','Cosmópolis (SP)','Engenheiro Coelho (SP)',
    'Holambra (SP)','Hortolândia (SP)','Indaiatuba (SP)','Itatiba (SP)','Jaguariúna (SP)',
    'Monte Mor (SP)','Morungaba (SP)','Nova Odessa (SP)','Paulínia (SP)','Pedreira (SP)',
    "Santa Bárbara d'Oeste (SP)",'Santo Antônio de Posse (SP)','Sumaré (SP)','Valinhos (SP)','Vinhedo (SP)'
]

faixas = ['15 a 19 anos','20 a 24 anos','25 a 34 anos','35 a 44 anos','45 a 54 anos','55 a 64 anos','65 anos ou mais']

def main():
    if not ARQ.exists():
        raise SystemExit(f"Arquivo não encontrado: {ARQ.resolve()}")

    soma = {f:0.0 for f in faixas}
    cont = {f:0 for f in faixas}

    with open(ARQ, 'r', encoding='utf-8') as f:
        for line in f:
            vals = [v.strip().strip('"') for v in line.strip().split(';')]
            if len(vals) > 16 and vals[2] in municipios_rmc and vals[3] in faixas:
                try:
                    alfabetismo_total = float(vals[4].replace(',', '.'))
                    analfabetismo = 100 - alfabetismo_total
                    soma[vals[3]] += analfabetismo
                    cont[vals[3]] += 1
                except Exception:
                    pass

    medias = [ (soma[f] / cont[f]) if cont[f] > 0 else 0 for f in faixas ]

    fig, ax = plt.subplots(figsize=(10,6))
    ax.bar(faixas, medias, color='black')
    ax.set_ylabel('Taxa de analfabetismo (%)')
    ax.set_xlabel('Faixa etária')
    ax.set_title('Taxa de analfabetismo na RMC por faixa etária (total)')
    ax.tick_params(axis='x', rotation=30)
    fig.tight_layout()

    saida = OUT / 'grafico_analfabetismo_rmc_total.png'
    plt.savefig(saida, dpi=200)
    print(f'Gráfico salvo em: {saida}')

if __name__ == '__main__':
    main()
