"""Small image I/O helpers."""
import numpy as np
from PIL import Image


def load_rgb(path):
    return np.array(Image.open(path).convert("RGB"))


def load_gray(path):
    return np.array(Image.open(path).convert("L"))


def load_pair(vis_path, nir_path):
    """Load a registered VIS (RGB) / NIR (grayscale) pair as uint8 arrays."""
    vis, nir = load_rgb(vis_path), load_gray(nir_path)
    if vis.shape[:2] != nir.shape[:2]:
        raise ValueError(f"VIS {vis.shape[:2]} and NIR {nir.shape[:2]} must have the same size "
                         "(the images must be registered).")
    return vis, nir


def save_rgb(path, img):
    Image.fromarray(np.asarray(img, dtype=np.uint8)).save(path)


def normalize(x):
    """Min-max normalize to [0, 1] (used to display the WRM, as in the paper's figures)."""
    lo, hi = float(np.min(x)), float(np.max(x))
    return (x - lo) / (hi - lo) if hi > lo else x


def save_gray(path, img01):
    """Save an array in [0, 1] (e.g. a WRM) as an 8-bit grayscale image."""
    Image.fromarray((np.clip(img01, 0, 1) * 255).astype(np.uint8)).save(path)
