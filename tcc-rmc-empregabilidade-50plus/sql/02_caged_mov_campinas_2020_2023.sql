SELECT
  m.ano,
  COUNT(*) AS total
FROM `basedosdados.br_me_caged.microdados_movimentacao` AS m
WHERE m.id_municipio = '3509502'
  AND m.ano BETWEEN 2020 AND 2023
GROUP BY m.ano
ORDER BY m.ano;
