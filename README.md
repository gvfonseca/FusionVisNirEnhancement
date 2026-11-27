# Fusion of Visual and Near-Infrared Images Using Multi-Step Wavelet Transform and Shadow Enhancement

**Gustavo V. B. Fonseca, Pierre Moulin**
University of Illinois Urbana-Champaign, Department of Electrical and Computer Engineering

IEEE International Symposium on Multimedia (ISM) 2026 · Paper: link to IEEExplore TDB, 7-page extended paper TBD

---

## Abstract

This paper focuses on the image fusion between visual (VIS) and near-infrared (NIR) image pairs to enhance VIS
images. Improving upon the general-purpose image enhancement algorithm from Zhang et al., we propose a new image
fusion method using multiple wavelet decomposition steps and specifically designed to enhance images with shadows.
We tested the algorithm with 473 VIS and NIR image pairs from the EPFL RGB-NIR Scene Dataset, using both qualitative
and quantitative methods. We used PSNR, LPIPS, and SSIM metrics considering the NIR image as the reference. Our
results show significant improvement over Zhang's method when applied to images in a variety of conditions.

## Method overview

NIR images carry information that is missing from the visible spectrum, especially in highly saturated areas,
shadows and haze. Our method builds on the algorithm of Zhang et al. (CVPR 2008), which has three components: a
**Weighted Region Mask (WRM)** that marks the areas needing enhancement, **Transfer Contrast (TC)** and
**Transfer Texture (TT)**. We extend it in two ways:

1. **Shadow-enhanced mask (WRM\*).** Zhang's WRM struggles with images with many shadows. We combine it with the
   NIR-based shadow detector of Rüfenacht et al. (TPAMI 2013):

   $$WRM^{*} = \max\big(W, E \cdot (1 - U) \cdot U_{bin}\big)$$

   where $W$ is Zhang's WRM (from the saturation and brightness histograms of the VIS image), $U$ is the shadow map
   (inverse probability that a pixel is a shadow), $U_{bin}$ is the binary shadow mask, and $E$ is the
   **shadow enhancement level**. Areas that are not shadows keep Zhang's WRM value.

2. **Multi-step wavelet decomposition.** Instead of a single Haar decomposition, we perform $K$ decomposition
   steps. At the deepest step, TC (bilateral filtering into large-scale and detail layers + histogram matching of
   the large-scale layer to the NIR) is applied to the LL subband, and TT alpha-blends the LH, HL and HH subbands
   of NIR and VIS using the WRM\*. The result is inverted back one step at a time, repeating TC and TT at every
   step, with a WRM\* computed at each scale.

The algorithm only modifies the brightness (V) channel; hue and saturation of the VIS image are left unchanged.
Setting $E = 0$, $K = 1$ recovers Zhang et al.

More details can be found in the 4-page ISM'26 paper or in its extended 7-page version. 

## Results

High-resolution examples illustrated and discussed in papers.
   Tree hyperlink
   small pic
   Wall ....
   
High-resolution further examples.

Four examples from the paper (Fig. 2 and Fig. 4), with VIS/NIR pairs from the EPFL RGB-NIR Scene Dataset: the
original VIS and NIR images, our mask WRM\* ($E = 0.5$), Zhang et al. ($E = 0$, $K = 1$), and our method
($E = 0.5$, $K = 4$). Click any image to view it at full resolution.

#### Tree

The trees cast strong shadows onto the road and grass, and the bus stops behind them are in shadow. Our method makes the shadowed regions (tree bark, bus stop interior) much brighter and clearer, and the leaves gain definition from the NIR image.

<table>
<tr>
<td colspan="2" align="center"><img src="examples/inputs/0000_country_rgb.png" width="250"><br>VIS</td>
<td colspan="2" align="center"><img src="examples/inputs/0000_country_nir.png" width="250"><br>NIR</td>
<td colspan="2" align="center"><img src="examples/results/0000_country/wrm_star_E0.5.png" width="250"><br>WRM* (E = 0.5)</td>
</tr>
<tr>
<td colspan="3" align="center"><img src="examples/results/0000_country/K1_E0.png" width="380"><br>Zhang et al. (E = 0, K = 1)</td>
<td colspan="3" align="center"><img src="examples/results/0000_country/K4_E0.5.png" width="380"><br><b>Ours (E = 0.5, K = 4)</b></td>
</tr>
</table>

#### Wall

Shadows next to an extremely saturated area. Our method recovers information from the saturated region; the shadowed parts are darkened by the histogram matching step, a case left for future research.

<table>
<tr>
<td colspan="2" align="center"><img src="examples/inputs/0005_oldbuilding_rgb.png" width="250"><br>VIS</td>
<td colspan="2" align="center"><img src="examples/inputs/0005_oldbuilding_nir.png" width="250"><br>NIR</td>
<td colspan="2" align="center"><img src="examples/results/0005_oldbuilding/wrm_star_E0.5.png" width="250"><br>WRM* (E = 0.5)</td>
</tr>
<tr>
<td colspan="3" align="center"><img src="examples/results/0005_oldbuilding/K1_E0.png" width="380"><br>Zhang et al. (E = 0, K = 1)</td>
<td colspan="3" align="center"><img src="examples/results/0005_oldbuilding/K4_E0.5.png" width="380"><br><b>Ours (E = 0.5, K = 4)</b></td>
</tr>
</table>

#### Road

Much more detail is visible in the dark shrubbery behind the fence on the right, where the WRM\* strongly weights the NIR image.

<table>
<tr>
<td colspan="2" align="center"><img src="examples/inputs/0012_street_rgb.png" width="250"><br>VIS</td>
<td colspan="2" align="center"><img src="examples/inputs/0012_street_nir.png" width="250"><br>NIR</td>
<td colspan="2" align="center"><img src="examples/results/0012_street/wrm_star_E0.5.png" width="250"><br>WRM* (E = 0.5)</td>
</tr>
<tr>
<td colspan="3" align="center"><img src="examples/results/0012_street/K1_E0.png" width="380"><br>Zhang et al. (E = 0, K = 1)</td>
<td colspan="3" align="center"><img src="examples/results/0012_street/K4_E0.5.png" width="380"><br><b>Ours (E = 0.5, K = 4)</b></td>
</tr>
</table>

#### Apartment

The wooden boards and supports around the second window from the right on the top floor are well defined in the NIR image but not in the VIS image; they become visible in our enhanced image.

<table>
<tr>
<td colspan="2" align="center"><img src="examples/inputs/0069_urban_rgb.png" width="250"><br>VIS</td>
<td colspan="2" align="center"><img src="examples/inputs/0069_urban_nir.png" width="250"><br>NIR</td>
<td colspan="2" align="center"><img src="examples/results/0069_urban/wrm_star_E0.5.png" width="250"><br>WRM* (E = 0.5)</td>
</tr>
<tr>
<td colspan="3" align="center"><img src="examples/results/0069_urban/K1_E0.png" width="380"><br>Zhang et al. (E = 0, K = 1)</td>
<td colspan="3" align="center"><img src="examples/results/0069_urban/K4_E0.5.png" width="380"><br><b>Ours (E = 0.5, K = 4)</b></td>
</tr>
</table>

### Effect of the number of wavelet steps $K$ ($E = 0.5$)

Increasing $K$ compounds the transfer of contrast and texture from the NIR image: shadowed areas become clearer and
areas such as tree leaves gain much more definition. Increasing $K$ too much (e.g. $K = 8$) can introduce
artifacts in some images, while images without much added NIR information barely change even for large $K$.

#### Tree

<table>
<tr>
<td colspan="1" align="center"><img src="examples/results/0000_country/K1_E0.5.png" width="380"><br>K = 1</td>
<td colspan="1" align="center"><img src="examples/results/0000_country/K2_E0.5.png" width="380"><br>K = 2</td>
</tr>
<tr>
<td colspan="1" align="center"><img src="examples/results/0000_country/K4_E0.5.png" width="380"><br>K = 4</td>
<td colspan="1" align="center"><img src="examples/results/0000_country/K8_E0.5.png" width="380"><br>K = 8</td>
</tr>
</table>

#### Wall

<table>
<tr>
<td colspan="1" align="center"><img src="examples/results/0005_oldbuilding/K1_E0.5.png" width="380"><br>K = 1</td>
<td colspan="1" align="center"><img src="examples/results/0005_oldbuilding/K2_E0.5.png" width="380"><br>K = 2</td>
</tr>
<tr>
<td colspan="1" align="center"><img src="examples/results/0005_oldbuilding/K4_E0.5.png" width="380"><br>K = 4</td>
<td colspan="1" align="center"><img src="examples/results/0005_oldbuilding/K8_E0.5.png" width="380"><br>K = 8</td>
</tr>
</table>

#### Road

<table>
<tr>
<td colspan="1" align="center"><img src="examples/results/0012_street/K1_E0.5.png" width="380"><br>K = 1</td>
<td colspan="1" align="center"><img src="examples/results/0012_street/K2_E0.5.png" width="380"><br>K = 2</td>
</tr>
<tr>
<td colspan="1" align="center"><img src="examples/results/0012_street/K4_E0.5.png" width="380"><br>K = 4</td>
<td colspan="1" align="center"><img src="examples/results/0012_street/K8_E0.5.png" width="380"><br>K = 8</td>
</tr>
</table>

#### Apartment

<table>
<tr>
<td colspan="1" align="center"><img src="examples/results/0069_urban/K1_E0.5.png" width="380"><br>K = 1</td>
<td colspan="1" align="center"><img src="examples/results/0069_urban/K2_E0.5.png" width="380"><br>K = 2</td>
</tr>
<tr>
<td colspan="1" align="center"><img src="examples/results/0069_urban/K4_E0.5.png" width="380"><br>K = 4</td>
<td colspan="1" align="center"><img src="examples/results/0069_urban/K8_E0.5.png" width="380"><br>K = 8</td>
</tr>
</table>

### Effect of the shadow enhancement level $E$ ($K = 4$)

$E = 0$ uses Zhang's WRM; as $E$ increases, the shadow areas found by the shadow detector become brighter and
clearer. Most images benefit from low values ($E = 0.25$), some improve further with higher $E$, and $E = 1$ can
create unnatural lighting in some areas.

#### Tree

<table>
<tr>
<td colspan="2" align="center"><img src="examples/results/0000_country/K4_E0.png" width="250"><br>E = 0</td>
<td colspan="2" align="center"><img src="examples/results/0000_country/K4_E0.25.png" width="250"><br>E = 0.25</td>
<td colspan="2" align="center"><img src="examples/results/0000_country/K4_E0.5.png" width="250"><br>E = 0.5</td>
</tr>
<tr>
<td colspan="3" align="center"><img src="examples/results/0000_country/K4_E0.75.png" width="380"><br>E = 0.75</td>
<td colspan="3" align="center"><img src="examples/results/0000_country/K4_E1.png" width="380"><br>E = 1</td>
</tr>
</table>

#### Wall

<table>
<tr>
<td colspan="2" align="center"><img src="examples/results/0005_oldbuilding/K4_E0.png" width="250"><br>E = 0</td>
<td colspan="2" align="center"><img src="examples/results/0005_oldbuilding/K4_E0.25.png" width="250"><br>E = 0.25</td>
<td colspan="2" align="center"><img src="examples/results/0005_oldbuilding/K4_E0.5.png" width="250"><br>E = 0.5</td>
</tr>
<tr>
<td colspan="3" align="center"><img src="examples/results/0005_oldbuilding/K4_E0.75.png" width="380"><br>E = 0.75</td>
<td colspan="3" align="center"><img src="examples/results/0005_oldbuilding/K4_E1.png" width="380"><br>E = 1</td>
</tr>
</table>

#### Road

<table>
<tr>
<td colspan="2" align="center"><img src="examples/results/0012_street/K4_E0.png" width="250"><br>E = 0</td>
<td colspan="2" align="center"><img src="examples/results/0012_street/K4_E0.25.png" width="250"><br>E = 0.25</td>
<td colspan="2" align="center"><img src="examples/results/0012_street/K4_E0.5.png" width="250"><br>E = 0.5</td>
</tr>
<tr>
<td colspan="3" align="center"><img src="examples/results/0012_street/K4_E0.75.png" width="380"><br>E = 0.75</td>
<td colspan="3" align="center"><img src="examples/results/0012_street/K4_E1.png" width="380"><br>E = 1</td>
</tr>
</table>

#### Apartment

<table>
<tr>
<td colspan="2" align="center"><img src="examples/results/0069_urban/K4_E0.png" width="250"><br>E = 0</td>
<td colspan="2" align="center"><img src="examples/results/0069_urban/K4_E0.25.png" width="250"><br>E = 0.25</td>
<td colspan="2" align="center"><img src="examples/results/0069_urban/K4_E0.5.png" width="250"><br>E = 0.5</td>
</tr>
<tr>
<td colspan="3" align="center"><img src="examples/results/0069_urban/K4_E0.75.png" width="380"><br>E = 0.75</td>
<td colspan="3" align="center"><img src="examples/results/0069_urban/K4_E1.png" width="380"><br>E = 1</td>
</tr>
</table>

### More examples

Three more scenes from the EPFL dataset are included in [`examples/`](examples) but not shown here:
**Mountain** (`0000_mountain`), **Building** (`0006_urban`) and **Forest** (`0050_forest`). Each folder in
[`examples/results/`](examples/results) has the same set of images:

| File | Setting |
|---|---|
| `wrm_star_E0.5.png` | Our mask WRM\* with $E = 0.5$ |
| `K1_E0.png` | $K = 1$, $E = 0$: Zhang et al. |
| `K1_E0.5.png`, `K2_E0.5.png`, `K4_E0.5.png`, `K8_E0.5.png` | Varying $K$ with $E = 0.5$ |
| `K4_E0.png`, `K4_E0.25.png`, `K4_E0.75.png`, `K4_E1.png` | Varying $E$ with $K = 4$ |

$\Delta_P$, $\Delta_L$ and $\Delta_S$ for every example and setting are in
[`examples/results/metrics.csv`](examples/results/metrics.csv).

### Quantitative evaluation

Since the goal is to transfer information from the NIR image into the VIS image, we use the **NIR image as the
reference** and report how much closer the enhanced image $EN$ gets to it compared to the original VIS image:

| Metric | Definition | Better when |
|---|---|---|
| $\Delta_P$ | $PSNR(EN, NIR) - PSNR(VIS, NIR)$ | $> 0$ |
| $\Delta_L$ | $LPIPS(EN, NIR) - LPIPS(VIS, NIR)$ | $< 0$ |
| $\Delta_S$ | $SSIM(EN, NIR) - SSIM(VIS, NIR)$ | $> 0$ |

Values for the four examples above (Table 1 of the paper):

| Image | $(E, K)$ | $\Delta_P$ | $\Delta_L$ | $\Delta_S$ |
|---|:-:|--:|--:|--:|
| Tree | (0, 1) | 0.1155 | -0.0006 | 0.0059 |
| | **(0.5, 4)** | **0.6578** | **-0.0045** | **0.0298** |
| Wall | (0, 1) | 0.5994 | -0.0166 | 0.0170 |
| | **(0.5, 4)** | **4.4950** | **-0.1023** | **0.1868** |
| Road | (0, 1) | -0.0080 | 0.0004 | -5.39E-5 |
| | **(0.5, 4)** | **0.8275** | **-0.0084** | **0.0492** |
| Apartment | (0, 1) | 0.0703 | -0.0003 | 0.0039 |
| | **(0.5, 4)** | **0.6429** | **-5.38E-5** | **0.0359** |

Over the full dataset (Fig. 5 of the paper), all three metrics improve as $K$ increases, and all improve
significantly for $E > 0$. Most images benefit from low shadow levels ($E = 0.25$), some improve further at higher
$E$, while $\Delta_L$ degrades at $E = 1$. The per-image metrics
used for the paper are in [`results/paper_metrics.csv`](results/paper_metrics.csv).

## Getting started

### 1. Install

Python 3.9+ is recommended.

```bash
git clone https://github.com/gvfonseca/FusionVisNirEnhancement.git
cd FusionVisNirEnhancement
pip install -r requirements.txt
```

The enhancement itself only needs `numpy`, `opencv-python`, `PyWavelets`, `scikit-image`, `scipy` and `Pillow`.
PyTorch and `lpips` are only needed for the LPIPS metric; `pandas`, `matplotlib` and `seaborn` only for plotting.

### 2. Enhance an image

```bash
python scripts/enhance.py --vis examples/inputs/0000_country_rgb.png \
                  --nir examples/inputs/0000_country_nir.png \
                          -K 4 -E 0.5 --out enhanced.png --wrm-out wrm.png --metrics
```

| Option | Meaning |
|---|---|
| `--vis`, `--nir` | Registered VIS (RGB) and NIR (grayscale) images of the same size |
| `-K` | Number of wavelet decomposition steps (default 4) |
| `-E` | Shadow enhancement level; `0` disables shadow enhancement (default 0.5) |
| `--out` | Enhanced output image |
| `--wrm-out` | Optional: save the weighted region mask WRM\* |
| `--metrics` | Optional: print $\Delta_P$, $\Delta_L$, $\Delta_S$ |

Use `-K 1 -E 0` to reproduce Zhang et al.

### 3. Use it from Python

From the repository root:

```python
from fusion import enhance, load_pair, save_rgb

vis, nir = load_pair("examples/inputs/0012_street_rgb.png", "examples/inputs/0012_street_nir.png")
out = enhance(vis, nir, K=4, E=0.5)          # RGB uint8 array, same size as the input
save_rgb("street_enhanced.png", out)

from fusion.metrics import nir_referenced_deltas
print(nir_referenced_deltas(vis, nir, out))  # delta_P, delta_L, delta_S and raw metrics
```

### 4. Evaluate an enhanced image

```bash
python scripts/evaluate.py --vis examples/inputs/0005_oldbuilding_rgb.png \
                   --nir examples/inputs/0005_oldbuilding_nir.png \
                   --enhanced examples/results/0005_oldbuilding/K4_E0.5.png
```

Add `--no-lpips` to skip LPIPS if PyTorch is not installed.

### 5. Reproduce the example results and Table 1

```bash
python scripts/reproduce_examples.py
```

This regenerates every image in `examples/results/` (all seven scenes, all $(K, E)$ settings) from
`examples/inputs/`, writes `examples/results/metrics.csv` and prints the Table 1 values. It takes about 20 minutes
on a CPU, mostly for LPIPS; add `--no-lpips` for a much faster run.

### 6. Reproduce the dataset-wide evaluation (Fig. 5)

1. Download the [EPFL RGB-NIR Scene Dataset](https://www.epfl.ch/labs/ivrl/research/downloads/rgb-nir-scene-dataset/)
   and extract it (folder `nirscene1/` with the `country`, `field`, `forest`, `indoor`, `mountain`, `oldbuilding`,
   `street`, `urban` and `water` scenes).
2. Run every image for every $(K, E)$ setting and record the metrics:

   ```bash
   python scripts/run_dataset.py --dataset path/to/nirscene1 --csv results/my_metrics.csv
   ```

   By default this uses $K \in \{1,2,3,4\}$ and $E \in \{0, 0.25, 0.33, 0.5, 0.75, 1\}$ (24 settings per image),
   which takes a few hours on a CPU. Use `-K`/`-E`/`--scenes` to run a subset, `--save-images DIR` to keep the
   enhanced images, and `--no-lpips` to skip LPIPS. An interrupted run resumes where it stopped.
3. Plot the KDE histograms of $\Delta_P$, $\Delta_L$, $\Delta_S$:

   ```bash
   python scripts/plot_kde.py --csv results/my_metrics.csv --out kde.png
   ```

   To plot the paper's numbers without re-running the dataset, use `--csv results/paper_metrics.csv`.

## Repository structure

```
FusionVisNirEnhancement/
├── fusion/                          # the algorithm as a Python package
│   ├── enhance.py                   # multi-step wavelet fusion: WRM*, Transfer Contrast, Transfer Texture
│   ├── shadow_detect.py             # NIR-based shadow detection (Rüfenacht et al.)
│   ├── metrics.py                   # NIR-referenced Delta_P, Delta_L, Delta_S
│   └── io.py                        # image loading / saving helpers
├── scripts/
│   ├── enhance.py                   # enhance one VIS/NIR pair
│   ├── evaluate.py                  # metrics for one enhanced image
│   ├── reproduce_examples.py        # regenerate examples/results and Table 1
│   ├── run_dataset.py               # run the whole EPFL dataset and record metrics
│   └── plot_kde.py                  # KDE histograms of the metrics (Fig. 5)
├── examples/
│   ├── inputs/                      # VIS/NIR pairs of the seven example scenes (EPFL RGB-NIR dataset)
│   └── results/
│       ├── <scene>/                 # WRM* and results for several (K, E) settings
│       └── metrics.csv              # Delta_P, Delta_L, Delta_S for every scene and setting
├── results/
│   └── paper_metrics.csv            # per-image metrics computed for the paper
└── requirements.txt
```

`results/paper_metrics.csv` has one row per image and $(K, E)$ setting, with columns `scene`, `image`, `K`, `E`,
`psnr_vis`, `psnr_enh`, `delta_P`, `ssim_vis`, `ssim_enh`, `delta_S`, `lpips_vis`, `lpips_enh`, `delta_L`
(the `*_vis` columns compare VIS to NIR, the `*_enh` columns compare the enhanced image to NIR). Empty cells are
values that were not recorded.

## Citation

If you use this code, please cite:

```bibtex
@inproceedings{fonseca2026fusion,
  title     = {Fusion of Visual and Near-Infrared Images Using Multi-Step Wavelet Transform and Shadow Enhancement},
  author    = {Fonseca, Gustavo V. B. and Moulin, Pierre},
  booktitle = {IEEE International Symposium on Multimedia (ISM)},
  year      = {2026}
}
```

## Acknowledgments

- Example images are from the [EPFL RGB-NIR Scene Dataset](https://www.epfl.ch/labs/ivrl/research/downloads/rgb-nir-scene-dataset/)
  (M. Brown and S. Süsstrunk, "Multi-spectral SIFT for scene category recognition", CVPR 2011).
- Base algorithm: X. Zhang, T. Sim and X. Miao, "Enhancing photographs with near infra-red images", CVPR 2008.
- Shadow detection: D. Rüfenacht, C. Fredembach and S. Süsstrunk, "Automatic and accurate shadow detection using
  near-infrared information", IEEE TPAMI, 2013.
