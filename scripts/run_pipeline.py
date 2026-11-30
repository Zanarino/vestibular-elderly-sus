"""
Runs the whole analysis from start to finish.

Usage (from the project root, with the virtual environment active):
    python scripts/run_pipeline.py              # all steps
    python scripts/run_pipeline.py --skip-download   # reuse files already downloaded
"""

import argparse

from vestibular import analyze, clean, config, download, plots


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skip-download", action="store_true", help="reuse data/raw files")
    args = parser.parse_args()

    # 1. Download (slow the first time; already-downloaded months are skipped)
    if not args.skip_download:
        download.run()

    # 2. Clean and combine
    df = clean.run()

    # 3. Summary tables
    per_year = analyze.by_year(df)
    per_diagnosis = analyze.by_diagnosis(df)
    print("\nAdmissions per year\n", per_year)
    print("\nAdmissions by diagnosis\n", per_diagnosis)
    print("\nAge band × sex\n", analyze.by_age_and_sex(df))

    # 4. Charts → reports/figures/
    # Titles state the findings of the RJ 2019–2023 run; revisit them if config.py changes.
    scope = f"({', '.join(config.STATES)}, {config.YEARS[0]}–{config.YEARS[-1]})"
    plots.admissions_per_year(per_year, "Fewer than 15 admissions a year in the whole state", scope)
    plots.admissions_by_diagnosis(per_diagnosis, "Half are coded as unspecific dizziness (R42)", scope)

    # Data quality is measured on one full month (all columns, all admissions)
    state, year = config.STATES[0], config.YEARS[-1]
    full = download.download_month(state, year, 1, columns=None)
    diag_cols = ["DIAG_PRINC", "DIAG_SECUN"] + [f"DIAGSEC{i}" for i in range(1, 10)]
    plots.diagnosis_fill_rates(
        analyze.fill_rates(full, diag_cols),
        "Only the main diagnosis is reliably filled in",
        f"({state}, January {year})",
    )
    print("\nCharts saved to reports/figures/")


if __name__ == "__main__":
    main()
