# Dizziness and vestibular disorders in older adults — SUS hospital admissions

How often are older adults in Brazil hospitalized for dizziness and vestibular disorders,
for which diagnoses, at what cost, and who is most affected?

This project answers these questions with public microdata from Brazil's public health
system (SUS), using Python and pandas. It was built by a vestibular physiotherapist,
so clinical context guides every analytical choice.

> 🇧🇷 [Leia em português](README.pt-BR.md)

## How to read this project

The notebooks tell the story in order; the code in `src/vestibular/` does the work.

| Step | Notebook | What it answers |
| --- | --- | --- |
| 0 | [Question & hypotheses](notebooks/00_question_and_hypotheses.ipynb) | Why this project, what we expect to find, scope, ethics |
| 1 | [Data source](notebooks/01_data_source.ipynb) | What SIH/SUS is, how to get it, what kind of data it is |
| 2 | [ETL](notebooks/02_etl.ipynb) | Extract → transform → load, filtering funnel, data quality |
| 3 | [Analysis](notebooks/03_analysis.ipynb) | Each hypothesis tested, one section each |
| 4 | [Findings & dataviz](notebooks/04_findings_dataviz.ipynb) | Final charts in plain language |

## Questions

1. How have admissions changed over the years?
2. Which diagnoses lead to the most admissions (BPPV, Ménière's, vestibular neuronitis, unspecified dizziness)?
3. How do age band and sex relate to admissions?
4. What is the length of stay, cost to SUS and in-hospital mortality?

## Data

| | |
| --- | --- |
| Source | SIH/SUS — Hospital Information System, DATASUS (file type RD) |
| Access | [PySUS](https://github.com/AlertaDengue/PySUS) |
| Population | Adults aged 60+ (Brazilian Statute of Older Persons) |
| Diagnoses | ICD-10 main diagnosis: R42, H81 (incl. H81.0 Ménière's, H81.1 BPPV, H81.2 neuronitis), H82 |
| Scope | Rio de Janeiro, 2019–2023 (set in `src/vestibular/config.py`) |

Column meanings: [docs/DATA_DICTIONARY.md](docs/DATA_DICTIONARY.md).

## Findings

**1. Vestibular disorders almost never reach hospital admission as the main diagnosis.**
Out of 67,461 SUS admissions in Rio de Janeiro in January 2023, only 5 had a vestibular main
diagnosis. Over 2019–2023 there were **44 admissions of adults aged 60+** in a state of over
16 million people: fewer than one a month.

![Fewer than 15 admissions a year in the whole state](reports/figures/admissions_per_year.png)

**2. When they do, the record usually names the symptom, not the cause.**
Unspecific dizziness (R42) accounts for 52% of admissions. BPPV, the most common vestibular
disorder in clinical practice, accounts for 18%.

![Half are coded as unspecific dizziness (R42)](reports/figures/admissions_by_diagnosis.png)

**3. Only the main diagnosis field can be trusted.**
`DIAG_SECUN` holds the placeholder `"0000"` in every row: it *looks* 100% complete but carries
no information. The nine other secondary-diagnosis fields are filled in 22% of admissions or
fewer. Dizziness that accompanies other admissions, including falls, is invisible in this data.

![Only the main diagnosis is reliably filled in](reports/figures/diagnosis_fill_rates.png)

| Hypothesis (written before the analysis) | Result |
| --- | --- |
| H1 Unspecific codes dominate | ✅ Supported: R42 = 52% |
| H2 Admission rate rises with age | ❔ Inconclusive: counts only, too few cases |
| H3 More women than men | ❔ Inconclusive: 20 women vs 24 men |
| H4 Drop in 2020–2021 (COVID-19) | ❔ Inconclusive: 8 and 4 admissions, then 13 |
| H5 Short stays, low mortality | ✅ Partly: 1 death in 5 years |

**What this means for practice:** hospital data cannot be used to plan vestibular care.
Dizziness in older adults is managed, or missed, in primary and outpatient care, where
vestibular rehabilitation makes a difference. Better coding (a specific diagnosis instead
of the symptom) and filled-in secondary fields would make these patients visible.

Full analysis: [notebooks/03_analysis.ipynb](notebooks/03_analysis.ipynb).

## Limitations

- **Very low volume.** 44 admissions in 5 years allow description only: no statistical tests,
  and differences of a few cases mean nothing.
- **Main diagnosis only.** Secondary-diagnosis fields are nearly empty (see finding 3),
  so all figures are a lower bound.
- **Hospital data only.** Most dizziness is treated in outpatient care or the private sector,
  so this shows the most severe cases, not how common dizziness is.
- **Counts, not rates.** Comparisons by age and sex would need population data (IBGE).
- **Billing data.** ICD codes are assigned for payment, and the billing month can differ
  from the admission month (the analysis uses the admission date for seasonality).
- **One state.** A national run (~1,600 monthly files) is left as future work.

## Next steps

- Run all 27 states and compute rates per 100,000 older adults with IBGE population data.
- Study **falls** (ICD-10 W00–W19), which do appear in hospital data and are closely linked
  to vestibular dysfunction in older adults.

## How to run

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

python scripts/run_pipeline.py     # download → clean → analyze → charts
pytest                             # run tests
```

Charts are saved to `reports/figures/`. Downloads are skipped if already present,
so you can stop and resume.

## Project structure

```
├── src/vestibular/        The analysis, one module per step
│   ├── config.py          ★ What to analyze: states, years, ICD codes, age
│   ├── download.py        1. Download SIH files and keep relevant rows
│   ├── clean.py           2. Decode codes into readable columns
│   ├── analyze.py         3. Summary tables, one per question
│   └── plots.py           4. Charts
├── scripts/run_pipeline.py  Runs all steps in order
├── notebooks/             The story, step by step: 00 question → 04 findings
├── tests/                 Automated tests with small hand-made tables
├── data/                  raw/ and processed/ — generated, not committed
├── reports/figures/       Charts generated by the pipeline
└── docs/                  Data dictionary
```

## Tech

Python · pandas · matplotlib · PySUS · pytest
