#!/usr/bin/env python3
"""
visualize_leads.py — Generate signal analysis charts from a scored leads CSV.

Usage:
    python visualize_leads.py \
        --input /path/to/leads.csv \
        --output-dir /path/to/output/

Produces:
    signal_analysis.png      — Tier distribution + signal frequency bar charts
    acreage_distribution.png — Acreage histogram by tier
"""
import argparse
import os
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

TIER_COLORS = {1: "#E63946", 2: "#F4A261", 3: "#2A9D8F", 4: "#457B9D"}
TIER_LABELS = {
    1: "Tier 1\n(3+ signals)",
    2: "Tier 2\n(2 signals)",
    3: "Tier 3\n(1 signal)",
    4: "Tier 4\n(0 signals)",
}
BG_DARK  = "#0D1117"
BG_PANEL = "#161B22"
BORDER   = "#30363D"
TEXT_DIM = "#8B949E"


def _style_ax(ax):
    ax.set_facecolor(BG_PANEL)
    for spine in ax.spines.values():
        spine.set_edgecolor(BORDER)
    ax.tick_params(colors=TEXT_DIM)


def chart_signal_analysis(df: pd.DataFrame, output_dir: str) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.patch.set_facecolor(BG_DARK)
    for ax in axes:
        _style_ax(ax)

    # Left: tier distribution
    tier_counts = df["tier"].value_counts().sort_index()
    x_labels = [TIER_LABELS.get(t, str(t)) for t in tier_counts.index]
    bars = axes[0].bar(
        x_labels,
        tier_counts.values,
        color=[TIER_COLORS.get(t, "#888") for t in tier_counts.index],
        edgecolor=BORDER, linewidth=0.8,
    )
    axes[0].set_title("Lead Distribution by Tier", color="white", fontsize=12, fontweight="bold", pad=10)
    axes[0].set_ylabel("Number of Leads", color=TEXT_DIM)
    axes[0].tick_params(axis="x", colors=TEXT_DIM, labelsize=9)
    for bar, val in zip(bars, tier_counts.values):
        axes[0].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 8,
                     str(val), ha="center", va="bottom", color="white", fontsize=10, fontweight="bold")

    # Right: signal frequency
    all_sigs: list[str] = []
    for s in df["signals"].dropna():
        if s:
            all_sigs.extend(s.split("|"))

    agg: dict[str, int] = {}
    for sig, cnt in Counter(all_sigs).items():
        if sig.startswith("long_ownership_"):
            agg["Long Ownership (10+ yrs)"] = agg.get("Long Ownership (10+ yrs)", 0) + cnt
        elif sig.startswith("low_value_per_acre_"):
            agg["Low Value Per Acre"] = agg.get("Low Value Per Acre", 0) + cnt
        else:
            display = sig.replace("_", " ").title()
            agg[display] = agg.get(display, 0) + cnt

    sorted_sigs = sorted(agg.items(), key=lambda x: x[1])
    names = [s[0] for s in sorted_sigs]
    vals  = [s[1] for s in sorted_sigs]

    bars2 = axes[1].barh(names, vals, color="#2A9D8F", edgecolor=BORDER, linewidth=0.8)
    axes[1].set_title("Signal Frequency", color="white", fontsize=12, fontweight="bold", pad=10)
    axes[1].set_xlabel("Number of Leads", color=TEXT_DIM)
    axes[1].tick_params(colors=TEXT_DIM, labelsize=9)
    for bar, val in zip(bars2, vals):
        axes[1].text(bar.get_width() + 5, bar.get_y() + bar.get_height() / 2,
                     str(val), va="center", color="white", fontsize=9)

    county = df["county"].iloc[0] if "county" in df.columns else "Unknown"
    state  = df["state"].iloc[0]  if "state"  in df.columns else ""
    plt.suptitle(f"Off-Market Land Leads — {county} County, {state}",
                 color="white", fontsize=13, fontweight="bold", y=1.01)
    plt.tight_layout()
    path = os.path.join(output_dir, "signal_analysis.png")
    plt.savefig(path, dpi=150, bbox_inches="tight", facecolor=BG_DARK)
    plt.close()
    print(f"Saved: {path}")


def chart_acreage_distribution(df: pd.DataFrame, output_dir: str) -> None:
    fig, ax = plt.subplots(figsize=(12, 5))
    fig.patch.set_facecolor(BG_DARK)
    _style_ax(ax)

    for t in [1, 2, 3, 4]:
        data = df[df["tier"] == t]["acres"]
        if len(data):
            ax.hist(data, bins=20, alpha=0.7, label=f"Tier {t} ({len(data)})",
                    color=TIER_COLORS[t], edgecolor=BORDER, linewidth=0.5)

    ax.set_title("Acreage Distribution by Lead Tier", color="white", fontsize=12, fontweight="bold", pad=10)
    ax.set_xlabel("Acres", color=TEXT_DIM)
    ax.set_ylabel("Number of Parcels", color=TEXT_DIM)
    ax.legend(facecolor=BG_PANEL, edgecolor=BORDER, labelcolor="white", fontsize=9)
    plt.tight_layout()
    path = os.path.join(output_dir, "acreage_distribution.png")
    plt.savefig(path, dpi=150, bbox_inches="tight", facecolor=BG_DARK)
    plt.close()
    print(f"Saved: {path}")


def main():
    parser = argparse.ArgumentParser(description="Visualize scored leads CSV")
    parser.add_argument("--input",      required=True, help="Scored leads CSV")
    parser.add_argument("--output-dir", required=True, help="Directory for output PNGs")
    args = parser.parse_args()

    os.makedirs(args.output_dir, exist_ok=True)
    df = pd.read_csv(args.input)

    chart_signal_analysis(df, args.output_dir)
    chart_acreage_distribution(df, args.output_dir)


if __name__ == "__main__":
    main()
