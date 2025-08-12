SELECT
  m.ano,
  mun.nome AS municipio,
  m.tipo_movimentacao,
  COUNT(*) AS total
FROM `basedosdados.br_me_caged.microdados_movimentacao` AS m
JOIN `basedosdados.br_bd_diretorios_brasil.municipio` AS mun
  ON m.id_municipio = mun.id_municipio
WHERE
  m.ano BETWEEN 2020 AND 2023
  AND m.idade >= 50
  AND m.tipo_movimentacao IN ('10','20')
  AND m.id_municipio IN (
    '3501608','3502505','3503802','3505500','3506003',
    '3512803','3513900','3524709','3527207','3529401',
    '3536505','3545803','3548054','3549805','3552403',
    '3552502','3553302','3556207','3556701'
  )
GROUP BY m.ano, mun.nome, m.tipo_movimentacao
ORDER BY m.ano, mun.nome, m.tipo_movimentacao;
