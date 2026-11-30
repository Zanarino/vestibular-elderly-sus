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


def by_month(df: pd.DataFrame) -> pd.DataFrame:
    """Is there seasonality? Admissions per calendar month, all years combined."""
    return df.groupby("month").size().rename("admissions").to_frame()
