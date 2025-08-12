SELECT
  m.ano,
  mun.nome AS municipio,
  m.tipo_movimentacao,
  COUNT(*) AS total
FROM `basedosdados.br_me_caged.microdados_movimentacao` AS m
JOIN `basedosdados.br_bd_diretorios_brasil.municipio` AS mun
  ON m.id_municipio = mun.id_municipio
WHERE m.id_municipio IN ('3509502','3501608','3526902','3520509','3538709')
  AND m.idade >= 50
  AND m.ano BETWEEN 2020 AND 2023
  AND m.tipo_movimentacao IN ('10','20')
GROUP BY m.ano, mun.nome, m.tipo_movimentacao
ORDER BY mun.nome, m.ano, m.tipo_movimentacao;
