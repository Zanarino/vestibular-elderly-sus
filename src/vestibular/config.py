"""
Project settings in one place.

Change WHAT is analyzed here (states, years, ICD codes, age cut-off)
without touching the rest of the code.
"""

from pathlib import Path

# ---------------------------------------------------------------------------
# Folders
# ---------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parents[2]          # project root folder
RAW_DIR = ROOT / "data" / "raw"                     # filtered downloads, one file per state/month
PROCESSED_DIR = ROOT / "data" / "processed"         # clean, analysis-ready table
FIGURES_DIR = ROOT / "reports" / "figures"          # charts saved by the pipeline

# ---------------------------------------------------------------------------
# Scope of the analysis
# ---------------------------------------------------------------------------
# Start small (one state, a few years) and grow once everything works.
# Each state/month is one download of tens of MB, so all of Brazil
# for 10 years is ~3,000 files.
STATES = ["RJ"]
YEARS = [2019, 2020, 2021, 2022, 2023]
MONTHS = list(range(1, 13))

# Older adults, following the Brazilian Statute of Older Persons (60+).
MIN_AGE = 60

# ---------------------------------------------------------------------------
# Diagnoses of interest (ICD-10, as written in SIH: no dot, e.g. "H811")
# ---------------------------------------------------------------------------
# Each prefix maps to a readable group. The FIRST matching prefix wins,
# so more specific codes come before broader ones.
ICD_GROUPS: dict[str, str] = {
    "H810": "Ménière's disease",
    "H811": "BPPV",                         # benign paroxysmal positional vertigo
    "H812": "Vestibular neuronitis",
    "H814": "Vertigo of central origin",
    "H81":  "Other vestibular disorders",   # H81.3, H81.8, H81.9
    "H82":  "Vertigo in other diseases",
    "R42":  "Dizziness and giddiness",
}

# ---------------------------------------------------------------------------
# SIH columns we keep (the full file has ~100 columns)
# ---------------------------------------------------------------------------
# Meaning of each one: see docs/DATA_DICTIONARY.md
SIH_COLUMNS = [
    "ANO_CMPT",    # year the admission was billed
    "MES_CMPT",    # month the admission was billed
    "MUNIC_RES",   # patient's municipality of residence (IBGE code, 6 digits)
    "SEXO",        # sex
    "IDADE",       # age (unit defined by COD_IDADE)
    "COD_IDADE",   # unit of IDADE
    "DIAG_PRINC",  # main diagnosis (ICD-10)
    "DT_INTER",    # admission date (YYYYMMDD)
    "DIAS_PERM",   # length of stay, in days
    "VAL_TOT",     # total amount paid by SUS, in BRL
    "MORTE",       # in-hospital death (1 = yes)
]
