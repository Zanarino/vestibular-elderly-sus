# CLAUDE.md — context for Claude Code

This file is read automatically by Claude Code. It explains the project and how to work on it.

## About the project

Analysis of hospital admissions for dizziness and vestibular disorders (ICD-10 R42, H81, H82)
among adults aged 60+ in Brazil's public health system (SUS), using SIH/SUS microdata from DATASUS.

The author is a vestibular physiotherapist learning data analysis. This is a portfolio project
for international job applications, so:

- **Explain as you go.** When writing or changing code, briefly explain what it does and why,
  in Portuguese, in the chat. The author must be able to explain every line in an interview.
- **Prefer simple, readable code** over clever code. pandas + matplotlib, no extra frameworks
  unless there is a clear reason (say what it is).
- **Code, comments and docs in English.** Chat explanations in Portuguese.

## Conventions

- One step per module in `src/vestibular/`: `download → clean → analyze → plots`.
  Settings (states, years, ICD codes, age) live ONLY in `config.py`.
- Every function has a docstring saying what question it answers or what it does.
- Comments explain *why*, not *what*.
- Charts: one function per chart in `plots.py`; they receive tables from `analyze.py`
  and never recalculate.
- Notebooks tell the story in order (`00_question_and_hypotheses` → `01_data_source` → `02_etl`
  → `03_analysis` → `04_findings_dataviz`), bilingual PT-BR/EN cells. They call `src/vestibular/`
  and never hold logic that the pipeline needs. Hypotheses in `00` are written before results.
- New cleaning logic gets a test in `tests/` with a small hand-made DataFrame.
- Never commit data: `data/raw/` and `data/processed/` are git-ignored.
- Keep `README.md` and `README.pt-BR.md` in sync when results or usage change.

## Commands

```bash
pip install -e ".[dev]"                        # install
python scripts/run_pipeline.py                 # full pipeline
python scripts/run_pipeline.py --skip-download # reuse downloads
pytest                                         # tests
```

## Data notes

- Source: SIH/SUS, file type RD ("AIH reduzida"), one file per state per month,
  downloaded with PySUS (`pysus.ftp.sih`). Column meanings: `docs/DATA_DICTIONARY.md`.
- The download step was written against PySUS 2.12 but not yet run against real data:
  on the first run, check that column names and types match `config.SIH_COLUMNS`.
- Only the MAIN diagnosis (`DIAG_PRINC`) is used. Dizziness is often a secondary
  diagnosis, so counts are a lower bound — state this in any conclusion.
- Data is public and de-identified. Never try to re-identify individuals, and never
  publish tables with very small counts for a single municipality.

## Roadmap

1. [x] First real run for RJ 2019–2023 and validate columns (done 2026-11-30: 44 admissions 60+)
2. [ ] Expand to all states; compare regions (future work: ~1,600 downloads, ~11 h)
3. [ ] Rates per 100,000 older adults (IBGE population estimates)
4. [ ] Secondary diagnoses as a sensitivity analysis: use `DIAGSEC1`–`DIAGSEC9`, NOT
       `DIAG_SECUN` (it holds the placeholder "0000" in every row). Fill rates are low.
5. [x] Findings section in the README, with charts, in plain language
