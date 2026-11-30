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


def _style(ax, title: str, subtitle: str) -> None:
    """Shared look: title states the finding, subtitle says what and where; quiet axes."""
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold", pad=24)
    ax.text(0, 1.02, subtitle, transform=ax.transAxes, fontsize=9.5, color="#555B66")
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(NEUTRAL)
    ax.tick_params(colors="#555B66")


def admissions_per_year(
    table: pd.DataFrame, title: str = "Admissions per year", scope: str = ""
) -> None:
    """Line chart: admissions per year (table from analyze.by_year)."""
    fig, ax = plt.subplots(figsize=(8, 4.5))
    years = table.index.astype(int)
    ax.plot(years, table["admissions"], marker="o", markersize=7, linewidth=2, color=ACCENT)
    # With so few cases, the exact count matters more than the line's shape
    for year, n in zip(years, table["admissions"]):
        ax.annotate(f"{n}", (year, n), textcoords="offset points", xytext=(0, 9),
                    ha="center", fontsize=10)
    ax.set_xticks(years)
    ax.set_ylim(bottom=0, top=table["admissions"].max() * 1.3)
    ax.set_ylabel("Admissions")
    _style(ax, title, f"Hospital admissions, main diagnosis R42/H81/H82, adults 60+, SUS {scope}".strip())
    _save(fig, "admissions_per_year")


def admissions_by_diagnosis(
    table: pd.DataFrame, title: str = "Admissions by diagnosis", scope: str = ""
) -> None:
    """Horizontal bars: admissions by diagnosis group (table from analyze.by_diagnosis)."""
    table = table.sort_values("admissions")
    fig, ax = plt.subplots(figsize=(8, 4.5))
    # Highlight only the largest group: that is the message; the rest is context
    colors = [ACCENT if n == table["admissions"].max() else NEUTRAL for n in table["admissions"]]
    ax.barh(table.index, table["admissions"], color=colors, height=0.6)
    for y, (n, pct) in enumerate(zip(table["admissions"], table["share_pct"])):
        ax.text(n + 0.3, y, f"{n} ({pct:.0f}%)", va="center", fontsize=9.5)
    ax.set_xlabel("Admissions")
    ax.set_xlim(right=table["admissions"].max() * 1.25)
    _style(ax, title, f"Hospital admissions by main diagnosis, adults 60+, SUS {scope}".strip())
    _save(fig, "admissions_by_diagnosis")


def diagnosis_fill_rates(
    table: pd.DataFrame,
    title: str = "How complete are the diagnosis fields?",
    scope: str = "",
) -> None:
    """Horizontal bars: % of admissions with each diagnosis field filled (analyze.fill_rates)."""
    table = table.iloc[::-1]  # barh draws bottom-up; keep the file's column order top-down
    fig, ax = plt.subplots(figsize=(8, 4.8))
    colors = [ACCENT if name == "DIAG_PRINC" else NEUTRAL for name in table.index]
    ax.barh(table.index, table["filled_pct"], color=colors, height=0.6)
    for y, (name, pct) in enumerate(zip(table.index, table["filled_pct"])):
        label = f"{pct:.1f}%"
        if name == "DIAG_SECUN":
            # The trap worth pointing at: this field is never blank, just meaningless
            label += '  (every row holds the placeholder "0000")'
        ax.text(pct + 1.5, y, label, va="center", fontsize=9.5)
    ax.set_xlim(0, 115)
    ax.set_xlabel("Admissions with the field filled (%)")
    _style(ax, title, f"All SUS hospital admissions, any age {scope}".strip())
    _save(fig, "diagnosis_fill_rates")
