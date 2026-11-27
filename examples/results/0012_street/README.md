# Road (`0012_street`)

[← Back to the main README](../../../README.md#results)

VIS/NIR pair `0012_street` from the EPFL RGB-NIR Scene Dataset. Shown in Fig. 2 and Fig. 4 of the paper. Click any image to view it at full resolution.

Much more detail is visible in the dark shrubbery behind the fence on the right, where the WRM\* strongly weights the NIR image.

## Comparison

<table>
<tr>
<td colspan="2" align="center"><a href="../../inputs/0012_street_rgb.png"><img src="../../inputs/0012_street_rgb.png" width="250"></a><br>VIS</td>
<td colspan="2" align="center"><a href="../../inputs/0012_street_nir.png"><img src="../../inputs/0012_street_nir.png" width="250"></a><br>NIR</td>
<td colspan="2" align="center"><a href="wrm_star_E0.5.png"><img src="wrm_star_E0.5.png" width="250"></a><br>WRM* (E = 0.5)</td>
</tr>
<tr>
<td colspan="3" align="center"><a href="K1_E0.png"><img src="K1_E0.png" width="380"></a><br>Zhang et al. (E = 0, K = 1)</td>
<td colspan="3" align="center"><a href="K4_E0.5.png"><img src="K4_E0.5.png" width="380"></a><br><b>Ours (E = 0.5, K = 4)</b></td>
</tr>
</table>

## Effect of the number of wavelet steps $K$ ($E = 0.5$)

<table>
<tr>
<td colspan="1" align="center"><a href="K1_E0.5.png"><img src="K1_E0.5.png" width="380"></a><br>K = 1</td>
<td colspan="1" align="center"><a href="K2_E0.5.png"><img src="K2_E0.5.png" width="380"></a><br>K = 2</td>
</tr>
<tr>
<td colspan="1" align="center"><a href="K4_E0.5.png"><img src="K4_E0.5.png" width="380"></a><br>K = 4</td>
<td colspan="1" align="center"><a href="K8_E0.5.png"><img src="K8_E0.5.png" width="380"></a><br>K = 8</td>
</tr>
</table>

## Effect of the shadow enhancement level $E$ ($K = 4$)

<table>
<tr>
<td colspan="2" align="center"><a href="K4_E0.png"><img src="K4_E0.png" width="250"></a><br>E = 0</td>
<td colspan="2" align="center"><a href="K4_E0.25.png"><img src="K4_E0.25.png" width="250"></a><br>E = 0.25</td>
<td colspan="2" align="center"><a href="K4_E0.5.png"><img src="K4_E0.5.png" width="250"></a><br>E = 0.5</td>
</tr>
<tr>
<td colspan="3" align="center"><a href="K4_E0.75.png"><img src="K4_E0.75.png" width="380"></a><br>E = 0.75</td>
<td colspan="3" align="center"><a href="K4_E1.png"><img src="K4_E1.png" width="380"></a><br>E = 1</td>
</tr>
</table>

## Metrics

NIR-referenced metrics (see [Quantitative evaluation](../../../README.md#quantitative-evaluation)), from [`metrics.csv`](../metrics.csv).

| $(E, K)$ | $\Delta_P$ | $\Delta_L$ | $\Delta_S$ |
|:-:|--:|--:|--:|
| (0, 1) | -0.0080 | 0.0004 | -5.39E-05 |
| (0.5, 1) | 0.3110 | 0.0055 | 0.0135 |
| (0.5, 2) | 0.4991 | -0.0009 | 0.0290 |
| **(0.5, 4)** | **0.8275** | **-0.0085** | **0.0492** |
| (0.5, 8) | 1.6962 | -0.0112 | 0.0638 |
| (0, 4) | 0.1522 | -0.0030 | 0.0094 |
| (0.25, 4) | 0.7352 | -0.0097 | 0.0453 |
| (0.75, 4) | 0.9048 | -0.0058 | 0.0509 |
| (1, 4) | 0.9663 | -0.0020 | 0.0506 |
