"""NIR-referenced quality metrics used in the paper.

With the NIR image as the reference, for an enhanced image EN:
    Delta_P = PSNR(EN, NIR)  - PSNR(VIS, NIR)    (> 0 is better)
    Delta_L = LPIPS(EN, NIR) - LPIPS(VIS, NIR)   (< 0 is better)
    Delta_S = SSIM(EN, NIR)  - SSIM(VIS, NIR)    (> 0 is better)

All metrics are computed on grayscale versions of the images.
"""
import numpy as np
import cv2
from skimage.metrics import structural_similarity as ssim

_lpips_model = None


def _get_lpips():
    """Lazily load the LPIPS (VGG) model so importing this module stays cheap."""
    global _lpips_model
    if _lpips_model is None:
        import warnings
        import lpips
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)  # torchvision 'pretrained' deprecation noise
            _lpips_model = lpips.LPIPS(net='vgg', verbose=False)
    return _lpips_model


def pad_if_odd(image):
    h, w = image.shape[:2]
    pad = [(0, h % 2), (0, w % 2)] + [(0, 0)] * (image.ndim - 2)
    return np.pad(image, pad, mode='edge')


def to_gray(img):
    if img.ndim == 3:
        return cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    return img


def compute_psnr(img1, img2):
    img1, img2 = to_gray(img1), to_gray(img2)
    mse = np.mean((img1.astype(np.float64) - img2.astype(np.float64)) ** 2)
    if mse == 0:
        return float('inf')
    return 20 * np.log10(255.0 / np.sqrt(mse))


def _lpips_tensor(gray):
    import torch
    img = (gray.astype(np.float32) / 127.5) - 1.0     # [-1, 1]
    img = np.stack([img] * 3, axis=0)[np.newaxis]      # 1 x 3 x H x W
    return torch.from_numpy(img)


def compute_lpips(img1, img2):
    import torch
    with torch.no_grad():
        return _get_lpips()(_lpips_tensor(to_gray(img1)), _lpips_tensor(to_gray(img2))).item()


def compute_ssim(img1, img2):
    return ssim(to_gray(img1), to_gray(img2))


def nir_referenced_deltas(vis, nir, enhanced, use_lpips=True):
    """Compute Delta_P, Delta_L and Delta_S for one VIS / NIR / enhanced triplet.

    Args:
        vis: H x W x 3 RGB uint8 image.
        nir: H x W (or H x W x 3) uint8 image.
        enhanced: H x W x 3 RGB uint8 image.
        use_lpips: set False to skip LPIPS (requires PyTorch).

    Returns:
        dict with the raw metrics and their differences.
    """
    vis, nir, enhanced = pad_if_odd(vis), pad_if_odd(nir), pad_if_odd(enhanced)
    if vis.shape[:2] != nir.shape[:2]:
        vis = cv2.resize(vis, (nir.shape[1], nir.shape[0]))
    if enhanced.shape[:2] != nir.shape[:2]:
        enhanced = cv2.resize(enhanced, (nir.shape[1], nir.shape[0]))

    r = {}
    r['psnr_vis'] = compute_psnr(nir, vis)
    r['psnr_enh'] = compute_psnr(nir, enhanced)
    r['delta_P'] = r['psnr_enh'] - r['psnr_vis']

    r['ssim_vis'] = compute_ssim(nir, vis)
    r['ssim_enh'] = compute_ssim(nir, enhanced)
    r['delta_S'] = r['ssim_enh'] - r['ssim_vis']

    if use_lpips:
        r['lpips_vis'] = compute_lpips(nir, vis)
        r['lpips_enh'] = compute_lpips(nir, enhanced)
        r['delta_L'] = r['lpips_enh'] - r['lpips_vis']
    return r
