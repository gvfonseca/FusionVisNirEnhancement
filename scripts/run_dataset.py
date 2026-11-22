"""Run the enhancement over the EPFL RGB-NIR Scene Dataset and record the metrics.

Reproduces the quantitative analysis of the paper (Sec. 3, Fig. 5): every VIS/NIR
pair is enhanced for each combination of K and E, and Delta_P, Delta_L and
Delta_S are written to a CSV file (one row per image and (K, E) setting).

The dataset folder is expected to look like the official download:
    nirscene1/
        country/0000_rgb.tiff, 0000_nir.tiff, ...
        field/...
        ...

Example:
    python scripts/run_dataset.py --dataset path/to/nirscene1 --csv results/my_metrics.csv
    python scripts/run_dataset.py --dataset path/to/nirscene1 --csv out.csv -K 4 -E 0 0.5 --save-images out_images

The run can be interrupted and resumed: rows already present in the CSV are skipped.
"""
import argparse
import csv
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # make the fusion package importable
from fusion import enhance, load_pair, save_rgb
from fusion.metrics import compute_psnr, compute_ssim, compute_lpips, pad_if_odd

FIELDS = ["scene", "image", "K", "E",
          "psnr_vis", "psnr_enh", "delta_P",
          "ssim_vis", "ssim_enh", "delta_S",
          "lpips_vis", "lpips_enh", "delta_L"]


def find_pairs(root):
    """Yield (scene, image_id, vis_path, nir_path) for every pair in the dataset."""
    exts = (".tiff", ".tif", ".png", ".jpg")
    for scene_dir in sorted(p for p in Path(root).iterdir() if p.is_dir()):
        for vis in sorted(scene_dir.iterdir()):
            if vis.suffix.lower() in exts and vis.stem.endswith("_rgb"):
                image_id = vis.stem[:-4]
                nir = next((scene_dir / f"{image_id}_nir{e}" for e in exts
                            if (scene_dir / f"{image_id}_nir{e}").exists()), None)
                if nir is not None:
                    yield scene_dir.name, image_id, vis, nir


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dataset", required=True, help="root folder of the EPFL RGB-NIR dataset (nirscene1)")
    p.add_argument("--csv", required=True, help="output CSV file")
    p.add_argument("-K", type=int, nargs="+", default=[1, 2, 3, 4], help="wavelet steps (default: 1 2 3 4)")
    p.add_argument("-E", type=float, nargs="+", default=[0, 0.25, 0.33, 0.5, 0.75, 1],
                   help="shadow enhancement levels (default: 0 0.25 0.33 0.5 0.75 1)")
    p.add_argument("--scenes", nargs="+", help="only process these scene folders (e.g. country urban)")
    p.add_argument("--save-images", help="folder where enhanced images are saved (optional)")
    p.add_argument("--no-lpips", action="store_true", help="skip LPIPS (faster, no PyTorch needed)")
    args = p.parse_args()

    done = set()
    if os.path.exists(args.csv):
        with open(args.csv, newline="") as f:
            for r in csv.DictReader(f):
                done.add((r["scene"], r["image"], int(r["K"]), float(r["E"])))
    else:
        os.makedirs(os.path.dirname(os.path.abspath(args.csv)), exist_ok=True)
        with open(args.csv, "w", newline="") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()

    pairs = [x for x in find_pairs(args.dataset) if not args.scenes or x[0] in args.scenes]
    print(f"Found {len(pairs)} VIS/NIR pairs; {len(args.K) * len(args.E)} settings per pair.")

    t_start = time.time()
    for n, (scene, image_id, vis_path, nir_path) in enumerate(pairs, 1):
        todo = [(K, E) for K in args.K for E in args.E if (scene, image_id, K, float(E)) not in done]
        if not todo:
            continue

        vis, nir = load_pair(vis_path, nir_path)
        vis_p, nir_p = pad_if_odd(vis), pad_if_odd(nir)

        # Baseline (VIS vs NIR) metrics are shared by every setting of this image
        base = {"psnr_vis": compute_psnr(nir_p, vis_p), "ssim_vis": compute_ssim(nir_p, vis_p)}
        if not args.no_lpips:
            base["lpips_vis"] = compute_lpips(nir_p, vis_p)

        rows = []
        for K, E in todo:
            out = enhance(vis, nir, K=K, E=E)
            if args.save_images:
                d = Path(args.save_images) / scene
                d.mkdir(parents=True, exist_ok=True)
                save_rgb(d / f"{image_id}_{scene}_K{K}_E{E:g}.png", out)

            out_p = pad_if_odd(out)
            r = {"scene": scene, "image": image_id, "K": K, "E": E, **base}
            r["psnr_enh"] = compute_psnr(nir_p, out_p)
            r["delta_P"] = r["psnr_enh"] - r["psnr_vis"]
            r["ssim_enh"] = compute_ssim(nir_p, out_p)
            r["delta_S"] = r["ssim_enh"] - r["ssim_vis"]
            if not args.no_lpips:
                r["lpips_enh"] = compute_lpips(nir_p, out_p)
                r["delta_L"] = r["lpips_enh"] - r["lpips_vis"]
            rows.append(r)

        with open(args.csv, "a", newline="") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writerows(rows)

        elapsed = time.time() - t_start
        print(f"[{n}/{len(pairs)}] {scene}/{image_id}: {len(rows)} settings ({elapsed / 60:.1f} min elapsed)")

    print(f"Done. Metrics written to {args.csv}")


if __name__ == "__main__":
    main()
