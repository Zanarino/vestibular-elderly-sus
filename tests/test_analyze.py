"""Tests for analyze.py, using small hand-made tables."""

import pandas as pd

from vestibular import analyze


def test_fill_rates_counts_blanks_and_missing_as_empty():
    raw = pd.DataFrame(
        {
            "DIAG_PRINC": ["R42", "H811", "A150", "J189"],
            "DIAGSEC1": ["I10", "", None, "  "],
            "DIAG_SECUN": ["0000", "0000", "0000", "0000"],  # placeholder, not data
        }
    )
    table = analyze.fill_rates(raw, ["DIAG_PRINC", "DIAGSEC1", "DIAG_SECUN"])
    assert table.loc["DIAG_PRINC", "filled_pct"] == 100.0
    assert table.loc["DIAGSEC1", "filled_pct"] == 25.0
    assert table.loc["DIAG_SECUN", "filled_pct"] == 0.0


def test_by_month_uses_admission_date_not_billing_month():
    df = pd.DataFrame(
        {
            "admission_date": pd.to_datetime(["2022-12-30", "2023-01-02"]),
            "month": [1, 1],  # both billed in January
        }
    )
    table = analyze.by_month(df)
    assert table.loc[12, "admissions"] == 1
    assert table.loc[1, "admissions"] == 1
