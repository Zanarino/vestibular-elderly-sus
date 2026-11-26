"""
Tests for clean.py, using a tiny hand-made table instead of real data.
Run with:  pytest
"""

import pandas as pd

from vestibular.clean import age_in_years, clean, decode_sex, icd_group


def test_icd_group_picks_most_specific_code():
    assert icd_group("H811") == "BPPV"
    assert icd_group("H819") == "Other vestibular disorders"
    assert icd_group("R42") == "Dizziness and giddiness"
    assert icd_group("I10") is None       # hypertension: not of interest
    assert icd_group(None) is None


def test_age_in_years_handles_each_unit():
    age = pd.Series([70, 5, 3])
    unit = pd.Series(["4", "3", "5"])     # years, months, 100+
    assert age_in_years(age, unit).tolist() == [70, 0, 103]


def test_decode_sex():
    assert decode_sex(pd.Series(["1", "3", "0"])).tolist() == ["Male", "Female", "Unknown"]


def test_clean_keeps_only_older_adults_with_target_diagnosis():
    raw = pd.DataFrame(
        {
            "ANO_CMPT": ["2023", "2023", "2023"],
            "MES_CMPT": ["01", "02", "03"],
            "MUNIC_RES": ["330455", "330455", "330455"],
            "SEXO": ["3", "1", "3"],
            "IDADE": ["72", "45", "81"],
            "COD_IDADE": ["4", "4", "4"],
            "DIAG_PRINC": ["H811", "H811", "I10"],
            "DT_INTER": ["20230105", "20230210", "20230301"],
            "DIAS_PERM": ["2", "1", "3"],
            "VAL_TOT": ["350.10", "200.00", "900.00"],
            "MORTE": ["0", "0", "0"],
        }
    )
    df = clean(raw)
    # Only the 72-year-old with BPPV stays: the 45-year-old is too young,
    # and the 81-year-old has a non-vestibular diagnosis.
    assert len(df) == 1
    row = df.iloc[0]
    assert row["diagnosis_group"] == "BPPV"
    assert row["sex"] == "Female"
    assert row["age_band"] == "70–79"
    assert row["state_code"] == "33"      # Rio de Janeiro
