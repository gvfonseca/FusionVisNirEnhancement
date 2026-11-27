# Forest (`0050_forest`)

[← Back to the main README](../../../README.md#results)

VIS/NIR pair `0050_forest` from the EPFL RGB-NIR Scene Dataset. Not shown in the paper. Click any image to view it at full resolution.

## Comparison

<table>
<tr>
<td colspan="2" align="center"><a href="../../inputs/0050_forest_rgb.png"><img src="../../inputs/0050_forest_rgb.png" width="250"></a><br>VIS</td>
<td colspan="2" align="center"><a href="../../inputs/0050_forest_nir.png"><img src="../../inputs/0050_forest_nir.png" width="250"></a><br>NIR</td>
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
| (0, 1) | 0.1772 | -0.0052 | 0.0150 |
| (0.5, 1) | 0.5533 | -0.0097 | 0.0403 |
| (0.5, 2) | 0.9964 | -0.0192 | 0.0686 |
| **(0.5, 4)** | **1.5370** | **-0.0301** | **0.0944** |
| (0.5, 8) | 2.3696 | -0.0356 | 0.1135 |
| (0, 4) | 0.7990 | -0.0169 | 0.0523 |
| (0.25, 4) | 1.3763 | -0.0267 | 0.0843 |
| (0.75, 4) | 1.6873 | -0.0315 | 0.1020 |
| (1, 4) | 1.8257 | -0.0312 | 0.1072 |
