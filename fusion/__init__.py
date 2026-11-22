"""Fusion of visual (VIS) and near-infrared (NIR) images using a multi-step
wavelet transform and shadow enhancement (Fonseca & Moulin, IEEE ISM 2026)."""
from .enhance import Main_Enhance, enhance
from .shadow_detect import Shadow_Detect
from .io import load_pair, save_rgb, save_gray, normalize

__all__ = ["Main_Enhance", "enhance", "Shadow_Detect", "load_pair", "save_rgb", "save_gray", "normalize"]
