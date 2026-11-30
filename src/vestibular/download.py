"""
Step 1 — Download hospital admissions (SIH/SUS) and keep only what we need.

SIH files are big: one file per state per month, with every admission in
that state. We download each file, IMMEDIATELY keep only older adults with
a vestibular diagnosis, and save that small result. This way the project
folder stays small even when analyzing many years.
"""

import pandas as pd
import pysus

from vestibular import config
from vestibular.clean import is_target_diagnosis


def download_month(
    state: str, year: int, month: int, columns: list[str] | None = config.SIH_COLUMNS
) -> pd.DataFrame:
    """Download one state/month of SIH admissions (file type RD = 'AIH reduzida').

    By default only the columns the pipeline needs; columns=None brings all ~100,
    which the data-quality check uses to inspect every diagnosis column.
    """
    # PySUS fetches the file from the DATASUS mirror and returns a DataFrame.
    # If PySUS changes its API, this is the only function to update.
    return pysus.ftp.sih(
        state=state,
        year=year,
        month=month,
        group="RD",
        columns=columns,
        as_dataframe=True,
        show_progress=False,
    )


def keep_relevant_rows(df: pd.DataFrame) -> pd.DataFrame:
    """Keep only admissions whose main diagnosis is one of our ICD codes.

    Age is filtered later, in clean.py, because it needs decoding first.
    """
    return df[df["DIAG_PRINC"].map(is_target_diagnosis)]


def run(states=None, years=None, months=None, overwrite: bool = False) -> None:
    """Download every state/year/month in the config and save the filtered rows.

    Files already downloaded are skipped, so you can stop and resume anytime.
    """
    states = states or config.STATES
    years = years or config.YEARS
    months = months or config.MONTHS
    config.RAW_DIR.mkdir(parents=True, exist_ok=True)

    for state in states:
        for year in years:
            for month in months:
                out_file = config.RAW_DIR / f"sih_{state}_{year}_{month:02d}.parquet"
                if out_file.exists() and not overwrite:
                    continue

                print(f"Downloading {state} {year}-{month:02d}...")
                try:
                    df = download_month(state, year, month)
                except Exception as error:  # a month may be missing on the server
                    print(f"  skipped: {error}")
                    continue

                filtered = keep_relevant_rows(df)
                filtered.to_parquet(out_file, index=False)
                print(f"  {len(df):,} admissions → {len(filtered):,} kept")
