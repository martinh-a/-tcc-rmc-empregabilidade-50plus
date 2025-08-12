SELECT
  ano,
  sigla_uf,
  id_municipio,
  idade,
  admitidos_desligados
FROM
  `basedosdados.br_me_caged.microdados_antigos`
WHERE
  sigla_uf = 'SP'
  AND ano BETWEEN 2018 AND 2023
  AND idade >= 50
  AND id_municipio IN (
    '3501608','3502505','3503802','3505500','3506003',
    '3512803','3513900','3524709','3527207','3529401',
    '3536505','3545803','3548054','3549805','3552403',
    '3552502','3553302','3556207','3556701'
  );
