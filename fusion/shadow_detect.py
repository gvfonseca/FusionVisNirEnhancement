"""Shadow detection from a VIS/NIR image pair.

Implementation of the shadow detection algorithm of Rüfenacht, Fredembach and
Süsstrunk, "Automatic and accurate shadow detection using near-infrared
information", IEEE TPAMI 2013 (reference [14] in the paper).

Returns the shadow map U (inverse probability that a pixel is a shadow) and the
binary shadow mask U_bin obtained by thresholding U at the first valley of its
histogram.
"""
import numpy as np
import cv2


def sigmoid_transform(img, alpha, beta, gamma):
    """Apply the sigmoid brightness transform f(x) = 1 / (1 + exp(-alpha (1 - x^(1/gamma) - beta)))."""
    if len(img.shape) == 3 and img.shape[2] == 3:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    img_8u = img.astype(np.uint8)

    # Build a 1D lookup table
    lut = np.zeros((256,), dtype=np.uint8)
    gamma_inv = 1.0 / gamma
    alpha_neg = -alpha
    for i in range(256):
        x = i / 255.0
        x_power = x ** gamma_inv
        exp_term = np.exp(alpha_neg * (1.0 - x_power - beta))
        x_transformed = 1.0 / (1.0 + exp_term)
        lut[i] = np.clip(x_transformed * 255.0, 0, 255)

    return cv2.LUT(img_8u, lut)


def find_first_valley_variable(hist, neighbors=2, min_theta=0.25):
    """Index of the first histogram bin (after min_theta of the range) lower than all its neighbors."""
    min_index = int(len(hist) * min_theta)
    hist_len = len(hist)

    for i in range(max(neighbors, min_index), hist_len - neighbors):
        center = hist[i]
        left_neighbors = hist[i - np.arange(1, neighbors + 1)]
        right_neighbors = hist[i + np.arange(1, neighbors + 1)]
        if (center < left_neighbors).all() and (center < right_neighbors).all():
            return i

    return None  # No valley found


def find_threshold_with_increment(image_array, initial_bins, neighbors, min_theta=0.25, max_iterations=5):
    """Search for a histogram valley, increasing the number of bins by 50% until one is found."""
    nonzero_pixels = image_array[image_array > 0]

    bins = initial_bins
    for _ in range(max_iterations):
        hist, bin_edges = np.histogram(nonzero_pixels, bins=bins)
        valley_index = find_first_valley_variable(hist, neighbors, min_theta)
        if valley_index is not None:
            return bin_edges[valley_index], bins
        bins = int(bins * 1.5)

    return None, bins


def Shadow_Detect(VIS, NIR, alpha=10, gamma=2.2, beta=0.33, tau=10, eta=3.2, neighbors=10, min_theta=0.25):
    """Detect shadows in a VIS/NIR pair.

    Args:
        VIS: H x W x 3 color image, values in [0, 255].
        NIR: H x W grayscale NIR image, values in [0, 255].

    Returns:
        (U_bin, U): binary shadow mask (1 = shadow) and continuous shadow map.
    """
    # 1. Normalization and brightness
    VIS_f = VIS.astype(np.float32) / 255.0
    NIR_f = NIR.astype(np.float32) / 255.0
    NIR_f[NIR_f == 0] = 1e-6  # avoid division by zero

    L = (VIS_f[:, :, 0] + VIS_f[:, :, 1] + VIS_f[:, :, 2]) / 3.0
    VIS_L = (L * 255.0).astype(np.uint8)

    # 2. Sigmoid transform and candidate (dark) map
    D_VIS = sigmoid_transform(VIS_L, alpha, beta, gamma)
    D_NIR = sigmoid_transform(NIR, alpha, beta, gamma)
    D = (D_VIS.astype(np.float32) / 255.0) * (D_NIR.astype(np.float32) / 255.0)
    D = (D * 255).astype(np.uint8)

    # 3. Color-to-NIR ratio image
    VIS_R, VIS_G, VIS_B = cv2.split(VIS_f)
    t_r = cv2.divide(VIS_R, NIR_f)
    t_g = cv2.divide(VIS_G, NIR_f)
    t_b = cv2.divide(VIS_B, NIR_f)
    T = 1 / tau * np.minimum(np.maximum.reduce([t_r, t_g, t_b]), tau)

    # 4. Shadow map U and thresholding
    U = (1 - D / 255) * (1 - T)
    m, n = np.shape(U)
    N_bins = int(eta * np.ceil(np.log2(m * n) + 1))

    theta, _ = find_threshold_with_increment(U, N_bins, neighbors, min_theta=min_theta)
    if theta is None:
        theta = np.median(U)

    _, U_bin = cv2.threshold(U.astype(np.float32), theta, 1, cv2.THRESH_BINARY_INV)

    return U_bin, U
