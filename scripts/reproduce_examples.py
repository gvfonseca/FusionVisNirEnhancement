"""Regenerate the example results (Figs. 2 and 4, Table 1 of the paper).

For each VIS/NIR pair in examples/inputs this writes, in examples/results/<name>/:
    wrm_star_E0.5.png       our weighted region mask WRM* (normalized for display)
    K1_E0.png               E = 0, K = 1: same as Zhang et al. [9]
    K{1,2,4,8}_E0.5.png     effect of the number of wavelet steps K (E = 0.5)
    K4_E{0,0.25,0.75,1}.png effect of the shadow enhancement level E (K = 4)
It also writes examples/results/metrics.csv with Delta_P / Delta_L / Delta_S for
every image and setting, and prints Table 1 of the paper.

Example:
    python scripts/reproduce_examples.py
"""
import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))  # make the fusion package importable
from fusion import enhance, load_pair, save_rgb, save_gray, normalize
from fusion.metrics import nir_referenced_deltas

EXAMPLES = [  # (file prefix, short name); the first four are the examples of the paper
    ("0000_country", "Tree"),
    ("0005_oldbuilding", "Wall"),
    ("0012_street", "Road"),
    ("0069_urban", "Apartment"),
    ("0000_mountain", "Mountain"),
    ("0006_urban", "Building"),
    ("0050_forest", "Forest"),
]
PAPER_EXAMPLES = {"Tree", "Wall", "Road", "Apartment"}

# (K, E) settings: Zhang et al., a sweep over K at E = 0.5 and a sweep over E at K = 4
SETTINGS = [(1, 0.0),
            (1, 0.5), (2, 0.5), (4, 0.5), (8, 0.5),
            (4, 0.0), (4, 0.25), (4, 0.75), (4, 1.0)]
WRM_E = 0.5


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--inputs", default=ROOT / "examples" / "inputs", type=Path)
    p.add_argument("--results", default=ROOT / "examples" / "results", type=Path)
    p.add_argument("--no-lpips", action="store_true")
    args = p.parse_args()

    rows = []
    for prefix, name in EXAMPLES:
        vis, nir = load_pair(args.inputs / f"{prefix}_rgb.png", args.inputs / f"{prefix}_nir.png")
        out_dir = args.results / prefix
        out_dir.mkdir(parents=True, exist_ok=True)

        for K, E in SETTINGS:
            if E == WRM_E and K == 1:
                img, wrm = enhance(vis, nir, K=K, E=E, return_wrm=True)
                save_gray(out_dir / f"wrm_star_E{WRM_E:g}.png", normalize(wrm))
            else:
                img = enhance(vis, nir, K=K, E=E)
            save_rgb(out_dir / f"K{K}_E{E:g}.png", img)

            m = nir_referenced_deltas(vis, nir, img, use_lpips=not args.no_lpips)
            rows.append({"example": prefix, "name": name, "K": K, "E": E,
                         "delta_P": m["delta_P"], "delta_L": m.get("delta_L", ""), "delta_S": m["delta_S"]})
        print(f"{name}: {len(SETTINGS)} results saved to {out_dir}")

    with open(args.results / "metrics.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{v:.6g}" if isinstance(v, float) else v) for k, v in r.items()})
    print(f"Metrics for every setting written to {args.results / 'metrics.csv'}")

    print("\nTable 1 (Delta_P, Delta_L, Delta_S):")
    print(f"{'Image':<10} {'(E, K)':<9} {'Delta_P':>9} {'Delta_L':>9} {'Delta_S':>9}")
    for r in rows:
        if r["name"] in PAPER_EXAMPLES and (r["K"], r["E"]) in [(1, 0.0), (4, 0.5)]:
            dl = r["delta_L"] if r["delta_L"] != "" else float("nan")
            setting = "({:g}, {})".format(r["E"], r["K"])
            print(f"{r['name']:<10} {setting:<9} {r['delta_P']:>9.4f} {dl:>9.4f} {r['delta_S']:>9.4f}")


if __name__ == "__main__":
    main()
