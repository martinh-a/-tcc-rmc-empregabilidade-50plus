# Empregabilidade 50+ na RMC — Scripts e Consultas (TCC)

Este repositório contém consultas **SQL** (RAIS/CAGED) e scripts **Python** usados no TCC:
> *Empregabilidade após os 50 anos: evidências e percepções na Região Metropolitana de Campinas*

## Estrutura
- `sql/` — consultas para RAIS e CAGED (Base dos Dados / BigQuery)
- `python/` — scripts de processamento e geração de gráficos (preto sólido)
- `data/` — coloque aqui entradas locais (não versionadas por padrão)
- `outputs/` — gráficos e tabelas exportados

## Requisitos
```bash
pip install -r requirements.txt
```

## Observações de formatação (Manual TCC)
- Gráficos exportados **em preto sólido**
- Títulos e fontes conforme manual (sem ponto final no fim)
- Figuras citadas no parágrafo anterior à inserção

## Fontes de dados
- RAIS / CAGED (Base dos Dados | BigQuery)
- IBGE / PNAD Contínua / PNAD TIC
- EMTU/Emplasa (mapa de referência RMC)

> Atenção: onde a consulta/scraper depende de arquivos locais (ex.: planilhas IBGE), verifique o comentário no topo do script.

## Citação sugerida no TCC
> “Os scripts e consultas completas utilizados neste trabalho estão disponíveis em: `https://github.com/SEU-USUARIO/tcc-rmc-empregabilidade-50plus`.”
