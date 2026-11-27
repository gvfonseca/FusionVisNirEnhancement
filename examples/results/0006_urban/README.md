# Building (`0006_urban`)

[← Back to the main README](../../../README.md#results)

VIS/NIR pair `0006_urban` from the EPFL RGB-NIR Scene Dataset. Not shown in the paper. Click any image to view it at full resolution.

## Comparison

<table>
<tr>
<td colspan="2" align="center"><a href="../../inputs/0006_urban_rgb.png"><img src="../../inputs/0006_urban_rgb.png" width="250"></a><br>VIS</td>
<td colspan="2" align="center"><a href="../../inputs/0006_urban_nir.png"><img src="../../inputs/0006_urban_nir.png" width="250"></a><br>NIR</td>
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
| (0, 1) | 0.5345 | -0.0008 | 0.0020 |
| (0.5, 1) | 0.9244 | -0.0051 | 0.0075 |
| (0.5, 2) | 1.8037 | -0.0084 | 0.0137 |
| **(0.5, 4)** | **3.1089** | **-0.0112** | **0.0191** |
| (0.5, 8) | 5.4532 | -0.0131 | 0.0219 |
| (0, 4) | 1.2600 | -0.0026 | 0.0054 |
| (0.25, 4) | 2.9533 | -0.0092 | 0.0170 |
| (0.75, 4) | 3.2485 | -0.0127 | 0.0207 |
| (1, 4) | 3.3709 | -0.0135 | 0.0220 |
