#!/usr/bin/env python3
"""Plot Figure 5 and Figure 6 from repository CSV files.

Run from the repository root:

    python scripts/plot_figures_5_6.py

Outputs are written to the figures/ directory.
"""

from pathlib import Path
import csv
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

# Values used in the manuscript and dataset summary.
fig5_shares = [14.3, 15.8, 69.9]
fig5_labels = [
    "Potential ground-ice meltwater",
    "Glacier meltwater equivalent",
    "Unattributed residual",
]
fig5_amounts = [1.56, 1.71, 7.63]

def plot_figure5():
    fig, ax = plt.subplots(figsize=(7.0, 2.2))
    left = 0
    for share, label, amount in zip(fig5_shares, fig5_labels, fig5_amounts):
        ax.barh([0], [share], left=left, height=0.42, label=label)
        ax.text(left + share/2, 0, f"{share:.1f}%\n{amount:.2f} Gt yr$^{{-1}}$",
                ha="center", va="center", fontsize=8)
        left += share
    ax.set_xlim(0, 100)
    ax.set_yticks([])
    ax.set_xlabel("Share of lake water storage increase (%)")
    ax.text(30.1, 0.55, "Cryospheric sources together: 30.1%",
            ha="center", va="center", fontsize=8)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.28), ncol=3, frameon=False)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "Figure5_regional_attribution_structure.png", dpi=600, bbox_inches="tight")
    plt.close(fig)

def plot_figure6():
    rep = ROOT / "data" / "Representative_Catchments.csv"
    rows = list(csv.DictReader(rep.open(encoding="utf-8-sig")))
    names = [r["catchment_name_en"] for r in rows]
    lake = np.array([float(r["lake_storage_change_gt_yr"]) for r in rows])
    ground = np.array([float(r["ground_ice_meltwater_gt_yr"]) for r in rows])
    glacier = np.array([float(r["glacier_meltwater_gt_yr"]) for r in rows])
    ground_pct = [float(r["ground_ice_contribution_pct"]) for r in rows]
    glacier_pct = [float(r["glacier_contribution_pct"]) for r in rows]

    x = np.arange(len(names))
    width = 0.23

    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    b1 = ax.bar(x - width, lake, width, label="Lake storage increase")
    b2 = ax.bar(x, ground, width, label="Potential ground-ice meltwater")
    b3 = ax.bar(x + width, glacier, width, label="Glacier meltwater equivalent")

    ax.set_ylabel("Water amount (Gt yr$^{-1}$)")
    ax.set_xticks(x)
    ax.set_xticklabels(names)
    ax.grid(axis="y", linestyle=":", linewidth=0.5)
    ax.legend(frameon=False)

    for bar, val in zip(b1, lake):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height(), f"{val:.3f}",
                ha="center", va="bottom", fontsize=7)
    for bar, pct in zip(b2, ground_pct):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height(), f"{pct:.1f}%",
                ha="center", va="bottom", fontsize=7)
    for bar, pct in zip(b3, glacier_pct):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height(), f"{pct:.1f}%",
                ha="center", va="bottom", fontsize=7)

    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "Figure6_representative_catchment_comparison.png", dpi=600, bbox_inches="tight")
    plt.close(fig)

if __name__ == "__main__":
    plot_figure5()
    plot_figure6()
    print(f"Figures written to {FIG}")
