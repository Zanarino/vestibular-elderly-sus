"""
Step 4 — Charts saved to reports/figures/.

One function per chart. Each one receives a summary table from analyze.py,
so charts never recalculate anything.
"""

import matplotlib

matplotlib.use("Agg")  # draw to files, no window needed
import matplotlib.pyplot as plt
import pandas as pd

from vestibular import config

# One accent color for the whole project, plus a neutral gray
ACCENT = "#2348E0"
NEUTRAL = "#9AA0AA"


def _save(fig, name: str) -> None:
    """Shared finishing touches: tidy layout, save as PNG, close."""
    config.FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(config.FIGURES_DIR / f"{name}.png", dpi=150)
    plt.close(fig)


def admissions_per_year(table: pd.DataFrame) -> None:
    """Line chart: admissions per year (table from analyze.by_year)."""
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(table.index.astype(int), table["admissions"], marker="o", color=ACCENT)
    ax.set_title("Hospital admissions for vestibular disorders, adults 60+")
    ax.set_xlabel("Year")
    ax.set_ylabel("Admissions")
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylim(bottom=0)
    _save(fig, "admissions_per_year")


def admissions_by_diagnosis(table: pd.DataFrame) -> None:
    """Horizontal bars: admissions by diagnosis group (table from analyze.by_diagnosis)."""
    table = table.sort_values("admissions")
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.barh(table.index, table["admissions"], color=ACCENT)
    ax.set_title("Admissions by diagnosis, adults 60+")
    ax.set_xlabel("Admissions")
    ax.spines[["top", "right"]].set_visible(False)
    _save(fig, "admissions_by_diagnosis")
