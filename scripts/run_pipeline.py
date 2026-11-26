"""
Runs the whole analysis from start to finish.

Usage (from the project root, with the virtual environment active):
    python scripts/run_pipeline.py              # all steps
    python scripts/run_pipeline.py --skip-download   # reuse files already downloaded
"""

import argparse

from vestibular import analyze, clean, download, plots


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
    plots.admissions_per_year(per_year)
    plots.admissions_by_diagnosis(per_diagnosis)
    print("\nCharts saved to reports/figures/")


if __name__ == "__main__":
    main()
