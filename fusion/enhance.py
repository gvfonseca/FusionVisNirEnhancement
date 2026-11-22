"""VIS/NIR fusion with multi-step wavelet transform and shadow enhancement.

Implementation of the algorithm in:
    G. V. B. Fonseca and P. Moulin, "Fusion of Visual and Near-Infrared Images
    Using Multi-Step Wavelet Transform and Shadow Enhancement", IEEE ISM 2026.

Notation follows the paper:
    K  -> ``level``          number of Haar wavelet decomposition steps
    E  -> ``shadow_effect``  strength of the shadow mask in the WRM*
    WRM* = max(W, E * (1 - U) * U_bin)          (Eq. 1)

Only the brightness (V) channel of the VIS image is modified; hue and
saturation are taken unchanged from the original VIS image.
"""
import numpy as np
import pywt
import cv2
from scipy.ndimage import gaussian_filter
from skimage import exposure

from .shadow_detect import Shadow_Detect


def Main_Enhance(VIS, NIR, level=1, shadow=False, shadow_effect=0.5, return_wrm=False):
    """Enhance a VIS image using its registered NIR image.

    Args:
        VIS: H x W x 3 RGB uint8 image.
        NIR: H x W grayscale uint8 image (same size as VIS).
        level: number of wavelet decomposition steps K (K=1, shadow=False is Zhang et al. [9]).
        shadow: enable the shadow-enhanced WRM*.
        shadow_effect: shadow enhancement level E (only used when shadow=True).
        return_wrm: also return the full-resolution weighted region mask of the
            first step (the WRM* shown in Fig. 4 of the paper).

    Returns:
        Enhanced H x W x 3 RGB uint8 image (and the WRM in [0, 1] if return_wrm).
    """
    # Ensure dimensions are even for wavelet processing
    VIS = pad_if_odd(VIS)
    NIR = pad_if_odd(NIR)

    # Convert to HSV
    VIS_HSV = cv2.cvtColor(VIS, cv2.COLOR_RGB2HSV)
    VIS_H, VIS_S, VIS_V = cv2.split(VIS_HSV)

    # Shadow mask computation: E * (1 - U) * U_bin
    VIS_U = Shadow_Mask(VIS.astype('float32'), NIR.astype('float32'), shadow_effect=shadow_effect) if shadow else NIR

    # Weighted region mask (WRM, or WRM* when shadow=True)
    VIS_W, VIS_W_PRIME = Weighted_Mask(VIS_V, VIS_S, VIS_U, shadow=shadow)

    # Single-step Haar decomposition of the VIS brightness and of the NIR image
    VIS_V_LL, VIS_V_LH, VIS_V_HL, VIS_V_HH = Wavelet_Scaled(VIS_V)
    VIS_V_LL = VIS_V_LL.astype('float32')

    NIR_LL, NIR_LH, NIR_HL, NIR_HH = Wavelet_Scaled(NIR)
    NIR_LL = NIR_LL.astype('float32')

    # Multi-step decomposition: recursively enhance the LL subband first
    if level > 1:
        VIS_H_LL, _, _, _ = Wavelet_Scaled(VIS_H)
        VIS_S_LL, _, _, _ = Wavelet_Scaled(VIS_S)
        VIS_H_LL = VIS_H_LL.astype('float32')
        VIS_S_LL = VIS_S_LL.astype('float32')

        VIS_HSV_LL = cv2.merge((VIS_H_LL, VIS_S_LL, VIS_V_LL))
        VIS_RGB_LL = cv2.cvtColor(VIS_HSV_LL, cv2.COLOR_HSV2RGB)

        # NOTE: as in the code used to produce the paper's results, deeper
        # steps use the default shadow_effect (0.5); E is applied at the first step.
        VIS_RGB_LL_PRIME = Main_Enhance(VIS_RGB_LL, NIR_LL, level=(level - 1), shadow=shadow)
        VIS_RGB_LL_PRIME = fix_image_size(VIS_RGB_LL, VIS_RGB_LL_PRIME)

        VIS_HSV_LL = cv2.cvtColor(VIS_RGB_LL_PRIME, cv2.COLOR_RGB2HSV)
        VIS_V_LL = VIS_HSV_LL[:, :, 2]

    # Transfer Contrast (LL) and Transfer Texture (LH, HL, HH)
    V_LL_PRIME = Contrast_Transfer(VIS_V_LL, NIR_LL, VIS_W_PRIME)
    V_LH_PRIME = Texture_Transfer(VIS_V_LH, NIR_LH, VIS_W_PRIME)
    V_HL_PRIME = Texture_Transfer(VIS_V_HL, NIR_HL, VIS_W_PRIME)
    V_HH_PRIME = Texture_Transfer(VIS_V_HH, NIR_HH, VIS_W_PRIME)

    # Inverse wavelet transform -> enhanced brightness layer
    V_PRIME = Inverse_Wavelet_Scaled(V_LL_PRIME, V_LH_PRIME, V_HL_PRIME, V_HH_PRIME)

    # Recombine with the original hue and saturation
    VIS_HSV_PRIME = VIS_HSV.copy()
    VIS_HSV_PRIME[:, :, 2] = np.clip(V_PRIME, 0, 255)
    VIS_RGB_PRIME = cv2.cvtColor(VIS_HSV_PRIME, cv2.COLOR_HSV2RGB)

    if return_wrm:
        return VIS_RGB_PRIME, VIS_W
    return VIS_RGB_PRIME


def enhance(vis, nir, K=4, E=0.5, return_wrm=False):
    """Convenience wrapper using the paper's notation.

    E = 0 disables shadow enhancement; (K=1, E=0) reproduces Zhang et al. [9].
    Output has the same size as the input.
    """
    h, w = vis.shape[:2]
    out = Main_Enhance(vis, nir, level=K, shadow=E > 0, shadow_effect=E, return_wrm=return_wrm)
    if return_wrm:
        img, wrm = out
        return img[:h, :w], wrm[:h, :w]
    return out[:h, :w]


def pad_if_odd(image):
    """Replicate the last row/column so both dimensions are even."""
    height, width = image.shape[:2]
    if height % 2 != 0:
        image = np.vstack((image, image[-1:, :]))
    if width % 2 != 0:
        image = np.hstack((image, image[:, -1:]))
    return image


def fix_image_size(input_image, output_image):
    """Crop output_image to the size of input_image."""
    input_height, input_width = input_image.shape[:2]
    output_height, output_width = output_image.shape[:2]
    if output_height > input_height:
        output_image = output_image[:input_height, :]
    if output_width > input_width:
        output_image = output_image[:, :input_width]
    return output_image


def Shadow_Mask(VIS, NIR, shadow_effect=0.5):
    """E * (1 - U) restricted to pixels of the binary shadow mask U_bin."""
    U_bin, U = Shadow_Detect(VIS, NIR, alpha=10, gamma=2.2, beta=0.33, tau=10, eta=3.2, neighbors=20, min_theta=0.25)
    U_bar = (1 - U) * shadow_effect
    U_bar[U_bin == 0] = 0
    return U_bar


def Weighted_Mask(VIS_V, VIS_S, VIS_U, sigma=3, shadow=False):
    """Weighted region mask W from [9], optionally combined with the shadow mask (WRM*).

    Returns the full-resolution mask and a half-resolution copy for the LL subband.
    """
    # Normalized and smoothed histograms of saturation and brightness
    hist_S, _ = np.histogram(VIS_S.flatten(), bins=256, range=[0, 255], density=True)
    hist_V, _ = np.histogram(VIS_V.flatten(), bins=256, range=[0, 255], density=True)
    smooth_hist_S = gaussian_filter(hist_S, sigma=4)
    smooth_hist_V = gaussian_filter(hist_V, sigma=4)

    # Map S and V values to their (normalized) probabilities
    p_s = smooth_hist_S[(VIS_S).astype(int)]
    p_v = smooth_hist_V[(VIS_V).astype(int)]
    p_s = (p_s - np.min(p_s)) / (np.max(p_s) - np.min(p_s))
    p_v = (p_v - np.min(p_v)) / (np.max(p_v) - np.min(p_v))

    VIS_S_norm = np.clip(VIS_S / 255, 0, 1)
    VIS_V_norm = np.clip(VIS_V / 255, 0, 1)

    # Weights favor low saturation and very bright / very dark pixels
    VIS_W_S = 1 - np.exp(-p_s * np.abs(VIS_S_norm - 1))
    VIS_W_V = 1 - np.exp(-p_v * np.abs(VIS_V_norm - 0.5))
    VIS_W = VIS_W_S * VIS_W_V

    # WRM* = max(W, E (1 - U) U_bin)
    if shadow:
        VIS_W = np.maximum(VIS_W, VIS_U)

    VIS_W = gaussian_filter(VIS_W, sigma=sigma)

    # Downsample W for use on the half-resolution subbands
    new_height = int(np.ceil(np.shape(VIS_W)[0] / 2))
    new_width = int(np.ceil(np.shape(VIS_W)[1] / 2))
    VIS_W_PRIME = cv2.resize(VIS_W, (new_width, new_height), interpolation=cv2.INTER_AREA)

    return VIS_W, VIS_W_PRIME


def Wavelet_Scaled(img):
    """One-step 2D Haar decomposition, scaled so LL keeps the [0, 255] range."""
    coeffs = pywt.wavedec2(img, 'haar', level=1)
    LLx2, (LHx2, HLx2, HHx2) = coeffs
    return LLx2 / 2, LHx2 / 2, HLx2 / 2, HHx2 / 2


def Inverse_Wavelet_Scaled(LL, LH, HL, HH):
    """Inverse of Wavelet_Scaled."""
    coeffs = (LL, (LH, HL, HH))
    return pywt.idwt2(coeffs, 'haar') * 2


def Contrast_Transfer(VIS_V, NIR, VIS_W):
    """Transfer Contrast (TC): match the large-scale layer of VIS to that of NIR."""
    # Large-scale layers (bilateral filter, parameters from Bae et al. [15])
    V_L = Bilateral_Filter(VIS_V)
    N_L = Bilateral_Filter(NIR)

    # Detail layer
    V_D = VIS_V / V_L

    # Global histogram matching of the large-scale layer
    V_L_matched = exposure.match_histograms(V_L, N_L)
    V_L_matched = gaussian_filter(V_L_matched, sigma=0.5)

    return VIS_W * (V_L_matched * V_D) + (1 - VIS_W) * VIS_V


def Texture_Transfer(VIS_sub, NIR_sub, VIS_W):
    """Transfer Texture (TT): alpha-blend a detail subband of NIR into VIS using the WRM."""
    return VIS_W * NIR_sub + (1 - VIS_W) * VIS_sub


def Bilateral_Filter(img):
    """Edge-preserving bilateral filter producing the large-scale layer."""
    height, width = img.shape
    d = 7  # diameter of pixel neighborhood
    sigma_s = min(width, height) / 32 * 10  # spatial sigma

    # Range sigma: 90th percentile of the gradient magnitude
    grad_x = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
    grad_y = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)
    sigma_r = np.percentile(np.sqrt(grad_x ** 2 + grad_y ** 2), 90)

    return cv2.bilateralFilter(img.astype(np.float32), d, sigma_r, sigma_s)
