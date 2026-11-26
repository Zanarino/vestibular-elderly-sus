"""
Step 2 — Turn raw SIH codes into readable, analysis-ready columns.

SIH stores almost everything as codes ("3" for female, "H811" for BPPV,
"20230115" for a date). Each function below decodes ONE thing, so it is
easy to test and to fix.
"""

import pandas as pd

from vestibular import config

# Age bands used in every table and chart
AGE_BANDS = [60, 70, 80, 200]
AGE_LABELS = ["60–69", "70–79", "80+"]


def icd_group(code: str) -> str | None:
    """Return the readable group for an ICD-10 code, or None if not of interest.

    >>> icd_group("H811")
    'BPPV'
    """
    if not isinstance(code, str):
        return None
    code = code.strip().upper()
    for prefix, group in config.ICD_GROUPS.items():
        if code.startswith(prefix):
            return group
    return None


def is_target_diagnosis(code: str) -> bool:
    """True if the code belongs to one of the groups in config.ICD_GROUPS."""
    return icd_group(code) is not None


def age_in_years(age: pd.Series, unit: pd.Series) -> pd.Series:
    """Convert SIH's IDADE + COD_IDADE into age in years.

    COD_IDADE: 2 = days, 3 = months, 4 = years, 5 = 100+ years
    (for code 5, IDADE holds the years above 100). Days and months → 0.
    """
    age = pd.to_numeric(age, errors="coerce")
    unit = unit.astype(str).str.strip()
    years = pd.Series(0.0, index=age.index)
    years[unit == "4"] = age[unit == "4"]
    years[unit == "5"] = 100 + age[unit == "5"]
    years[age.isna()] = float("nan")
    return years


def decode_sex(code: pd.Series) -> pd.Series:
    """SIH sex codes: 1 = male, 3 = female (2 also appears as female in older files)."""
    mapping = {"1": "Male", "2": "Female", "3": "Female"}
    return code.astype(str).str.strip().map(mapping).fillna("Unknown")


def clean(raw: pd.DataFrame) -> pd.DataFrame:
    """Apply every decoding step and keep only older adults.

    Returns one row per admission with readable columns.
    """
    df = pd.DataFrame(
        {
            "year": pd.to_numeric(raw["ANO_CMPT"], errors="coerce").astype("Int64"),
            "month": pd.to_numeric(raw["MES_CMPT"], errors="coerce").astype("Int64"),
            "municipality": raw["MUNIC_RES"].astype(str).str.strip(),
            "state_code": raw["MUNIC_RES"].astype(str).str[:2],   # first 2 digits = state
            "sex": decode_sex(raw["SEXO"]),
            "age": age_in_years(raw["IDADE"], raw["COD_IDADE"]),
            "icd": raw["DIAG_PRINC"].astype(str).str.strip().str.upper(),
            "admission_date": pd.to_datetime(raw["DT_INTER"], format="%Y%m%d", errors="coerce"),
            "length_of_stay": pd.to_numeric(raw["DIAS_PERM"], errors="coerce"),
            "cost_brl": pd.to_numeric(raw["VAL_TOT"], errors="coerce"),
            "died": raw["MORTE"].astype(str).str.strip() == "1",
        }
    )
    df["diagnosis_group"] = df["icd"].map(icd_group)

    # Older adults with a diagnosis of interest only
    df = df[(df["age"] >= config.MIN_AGE) & df["diagnosis_group"].notna()].copy()
    df["age_band"] = pd.cut(df["age"], bins=AGE_BANDS, labels=AGE_LABELS, right=False)
    return df.reset_index(drop=True)


def run() -> pd.DataFrame:
    """Read every downloaded file, clean it, and save one combined table."""
    files = sorted(config.RAW_DIR.glob("sih_*.parquet"))
    if not files:
        raise FileNotFoundError("No downloads found. Run the download step first.")

    raw = pd.concat((pd.read_parquet(f) for f in files), ignore_index=True)
    df = clean(raw)

    config.PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    out_file = config.PROCESSED_DIR / "admissions.parquet"
    df.to_parquet(out_file, index=False)
    print(f"{len(df):,} admissions of older adults saved to {out_file.name}")
    return df
