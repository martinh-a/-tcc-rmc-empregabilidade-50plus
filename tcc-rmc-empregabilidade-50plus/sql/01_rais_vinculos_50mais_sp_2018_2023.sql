SELECT
  ano,
  COUNT(*) AS total_50mais
FROM
  `basedosdados.br_me_rais.microdados_vinculos`
WHERE
  idade >= 50
  AND ano BETWEEN 2018 AND 2023
  AND sigla_uf = 'SP'
  AND vinculo_ativo_3112 = '1'
GROUP BY
  ano
ORDER BY
  ano;
