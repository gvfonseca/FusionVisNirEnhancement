"""Plot the KDE histograms of Delta_P, Delta_L and Delta_S (Fig. 5 of the paper).

Curves: K = 1..4 with E = 0, and K = 4 with every E > 0 present in the CSV.

Example (paper results shipped with the repository):
    python scripts/plot_kde.py --csv results/paper_metrics.csv --out kde.png
"""
import argparse

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

PANELS = [("delta_P", r"$\Delta_P$", (-2, 7)),
          ("delta_L", r"$\Delta_L$", (-0.08, 0.04)),
          ("delta_S", r"$\Delta_S$", (-0.025, 0.1))]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--csv", required=True, help="CSV produced by run_dataset.py (or results/paper_metrics.csv)")
    p.add_argument("--out", default="kde.png")
    p.add_argument("--k-max", type=int, default=4, help="K used for the curves with E > 0 (default: 4)")
    args = p.parse_args()

    df = pd.read_csv(args.csv)
    df["E"] = df["E"].astype(float)

    curves = [(f"K={k}, E=0", df[(df.K == k) & (df.E == 0)]) for k in sorted(df.K.unique())]
    curves += [(f"K={args.k_max}, E={e:g}", df[(df.K == args.k_max) & (df.E == e)])
               for e in sorted(df.E.unique()) if e > 0]

    panels = [pnl for pnl in PANELS if pnl[0] in df.columns and df[pnl[0]].notna().any()]
    fig, axes = plt.subplots(1, len(panels), figsize=(6 * len(panels), 4.5))
    if len(panels) == 1:
        axes = [axes]
    for ax, (col, label, xlim) in zip(axes, panels):
        for name, sub in curves:
            vals = sub[col].dropna()
            if len(vals) > 1:
                sns.kdeplot(vals, ax=ax, label=name, fill=True, alpha=0.05, linewidth=2)
        ax.set_xlabel(label, fontsize=16)
        ax.set_ylabel("Density")
        ax.set_xlim(*xlim)
        ax.grid(True)
    axes[0].legend(fontsize=9)
    fig.tight_layout()
    fig.savefig(args.out, dpi=150)
    print(f"Saved {args.out}")


if __name__ == "__main__":
    main()
