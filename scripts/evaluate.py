"""Compute the NIR-referenced metrics Delta_P, Delta_L, Delta_S for an enhanced image.

Example:
    python scripts/evaluate.py --vis examples/inputs/0005_oldbuilding_rgb.png \
                       --nir examples/inputs/0005_oldbuilding_nir.png \
                       --enhanced examples/results/0005_oldbuilding/K4_E0.5.png
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # make the fusion package importable
from fusion.io import load_rgb, load_gray
from fusion.metrics import nir_referenced_deltas


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--vis", required=True)
    p.add_argument("--nir", required=True)
    p.add_argument("--enhanced", required=True)
    p.add_argument("--no-lpips", action="store_true", help="skip LPIPS (no PyTorch needed)")
    args = p.parse_args()

    m = nir_referenced_deltas(load_rgb(args.vis), load_gray(args.nir), load_rgb(args.enhanced),
                              use_lpips=not args.no_lpips)

    rows = [("PSNR", "psnr", "delta_P"), ("SSIM", "ssim", "delta_S")]
    if "delta_L" in m:
        rows.append(("LPIPS", "lpips", "delta_L"))
    print("=" * 52)
    print(f"{'METRIC':<8} | {'NIR vs VIS':>12} | {'NIR vs ENH':>12} | {'DELTA':>10}")
    print("=" * 52)
    for name, key, d in rows:
        print(f"{name:<8} | {m[key + '_vis']:>12.4f} | {m[key + '_enh']:>12.4f} | {m[d]:>+10.4f}")
    print("=" * 52)


if __name__ == "__main__":
    main()
