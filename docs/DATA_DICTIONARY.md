# Data dictionary

## Raw SIH columns used (file type RD)

| Column | Meaning | Values |
| --- | --- | --- |
| `ANO_CMPT` | Year the admission was billed | e.g. `2023` |
| `MES_CMPT` | Month the admission was billed | `01`–`12` |
| `MUNIC_RES` | Patient's municipality of residence | IBGE code, 6 digits; first 2 = state (33 = RJ) |
| `SEXO` | Sex | `1` male, `3` female (`2` female in older files), `0`/`9` unknown |
| `IDADE` | Age | number, unit given by `COD_IDADE` |
| `COD_IDADE` | Unit of `IDADE` | `2` days, `3` months, `4` years, `5` 100+ years (IDADE = years above 100) |
| `DIAG_PRINC` | Main diagnosis | ICD-10 without dot, e.g. `H811` |
| `DT_INTER` | Admission date | `YYYYMMDD` |
| `DIAS_PERM` | Length of stay | days |
| `VAL_TOT` | Total paid by SUS | BRL |
| `MORTE` | In-hospital death | `1` yes, `0` no |

Official reference: DATASUS documentation for SIH/SUS (layout of the RD file).
Verify these codes against the official layout on the first real run.

## Processed table (`data/processed/admissions.parquet`)

| Column | Built from | Meaning |
| --- | --- | --- |
| `year`, `month` | `ANO_CMPT`, `MES_CMPT` | Billing period |
| `municipality`, `state_code` | `MUNIC_RES` | Residence |
| `sex` | `SEXO` | Male / Female / Unknown |
| `age` | `IDADE` + `COD_IDADE` | Age in years |
| `age_band` | `age` | 60–69, 70–79, 80+ |
| `icd` | `DIAG_PRINC` | ICD-10 code |
| `diagnosis_group` | `icd` | Readable group (see `config.ICD_GROUPS`) |
| `admission_date` | `DT_INTER` | Date |
| `length_of_stay` | `DIAS_PERM` | Days |
| `cost_brl` | `VAL_TOT` | BRL |
| `died` | `MORTE` | True / False |

## ICD-10 groups

| Code | Group |
| --- | --- |
| H81.0 | Ménière's disease |
| H81.1 | BPPV — benign paroxysmal positional vertigo |
| H81.2 | Vestibular neuronitis |
| H81.4 | Vertigo of central origin |
| H81.3, H81.8, H81.9 | Other vestibular disorders |
| H82 | Vertiginous syndromes in diseases classified elsewhere |
| R42 | Dizziness and giddiness |
