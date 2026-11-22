"""Enhance a single VIS image with its registered NIR image.

Example:
    python scripts/enhance.py --vis examples/inputs/0000_country_rgb.png \
                      --nir examples/inputs/0000_country_nir.png \
                      -K 4 -E 0.5 --out enhanced.png --wrm-out wrm.png
"""
import argparse
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # make the fusion package importable
from fusion import enhance, load_pair, save_rgb, save_gray, normalize


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--vis", required=True, help="visible (RGB) image")
    p.add_argument("--nir", required=True, help="registered near-infrared image")
    p.add_argument("-K", type=int, default=4, help="number of wavelet decomposition steps (default: 4)")
    p.add_argument("-E", type=float, default=0.5,
                   help="shadow enhancement level; 0 disables shadow enhancement (default: 0.5)")
    p.add_argument("--out", required=True, help="output path for the enhanced image")
    p.add_argument("--wrm-out", help="optional output path for the (normalized) weighted region mask")
    p.add_argument("--metrics", action="store_true", help="also print Delta_P, Delta_L, Delta_S")
    args = p.parse_args()

    vis, nir = load_pair(args.vis, args.nir)

    t0 = time.time()
    out, wrm = enhance(vis, nir, K=args.K, E=args.E, return_wrm=True)
    print(f"Enhanced {args.vis} with K={args.K}, E={args.E} in {time.time() - t0:.2f}s -> {args.out}")

    save_rgb(args.out, out)
    if args.wrm_out:
        save_gray(args.wrm_out, normalize(wrm))
        print(f"WRM saved to {args.wrm_out}")

    if args.metrics:
        from fusion.metrics import nir_referenced_deltas
        m = nir_referenced_deltas(vis, nir, out)
        print(f"Delta_P = {m['delta_P']:+.4f}   Delta_L = {m['delta_L']:+.4f}   Delta_S = {m['delta_S']:+.4f}")


if __name__ == "__main__":
    main()
