"""
Step 3 — Summary tables that answer the project's questions.

Each function answers one question and returns a small DataFrame,
ready to print, save or plot.
"""

import pandas as pd


def by_year(df: pd.DataFrame) -> pd.DataFrame:
    """How many admissions per year, and how long, costly and fatal were they?"""
    return (
        df.groupby("year")
        .agg(
            admissions=("icd", "size"),
            mean_stay_days=("length_of_stay", "mean"),
            total_cost_brl=("cost_brl", "sum"),
            deaths=("died", "sum"),
        )
        .assign(death_rate_pct=lambda t: 100 * t["deaths"] / t["admissions"])
        .round(2)
    )


def by_diagnosis(df: pd.DataFrame) -> pd.DataFrame:
    """Which vestibular diagnoses lead to the most admissions, and how severe are they?"""
    return (
        df.groupby("diagnosis_group")
        .agg(
            admissions=("icd", "size"),
            mean_stay_days=("length_of_stay", "mean"),
            deaths=("died", "sum"),
        )
        .assign(
            share_pct=lambda t: 100 * t["admissions"] / t["admissions"].sum(),
            death_rate_pct=lambda t: 100 * t["deaths"] / t["admissions"],
        )
        .sort_values("admissions", ascending=False)
        .round(2)
    )


def by_age_and_sex(df: pd.DataFrame) -> pd.DataFrame:
    """How are admissions split across age bands and sex?"""
    return pd.crosstab(df["age_band"], df["sex"], margins=True, margins_name="Total")


def fill_rates(raw: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """How complete is each column? Share of rows with a non-blank value.

    Used on the RAW file (all admissions), because data quality is a property
    of the source, not of our filtered subset.
    """
    text = raw[columns].astype(str).apply(lambda col: col.str.strip())
    # Missing values show up as blanks, as the text of a missing marker, or as
    # the placeholder "0000": DIAG_SECUN holds "0000" in every row, so it looks
    # 100% complete while carrying no information at all.
    filled = ~text.isin(["", "nan", "None", "<NA>", "0000"])
    return (
        (100 * filled.mean())
        .rename("filled_pct")
        .to_frame()
        .round(1)
    )


def by_month(df: pd.DataFrame) -> pd.DataFrame:
    """Is there seasonality? Admissions per calendar month, all years combined."""
    # Use the admission date, not the billing month (MES_CMPT): billing often
    # happens one or two months after the stay, which would shift any seasonal peak.
    admission_month = df["admission_date"].dt.month.rename("month")
    return df.groupby(admission_month).size().rename("admissions").to_frame()
