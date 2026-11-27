# Wall (`0005_oldbuilding`)

[← Back to the main README](../../../README.md#results)

VIS/NIR pair `0005_oldbuilding` from the EPFL RGB-NIR Scene Dataset. Shown in Fig. 2 and Fig. 4 of the paper. Click any image to view it at full resolution.

Shadows next to an extremely saturated area. Our method recovers information from the saturated region; the shadowed parts are darkened by the histogram matching step, a case left for future research.

## Comparison

<table>
<tr>
<td colspan="2" align="center"><a href="../../inputs/0005_oldbuilding_rgb.png"><img src="../../inputs/0005_oldbuilding_rgb.png" width="250"></a><br>VIS</td>
<td colspan="2" align="center"><a href="../../inputs/0005_oldbuilding_nir.png"><img src="../../inputs/0005_oldbuilding_nir.png" width="250"></a><br>NIR</td>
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
| (0, 1) | 0.5994 | -0.0166 | 0.0170 |
| (0.5, 1) | 1.2247 | -0.0341 | 0.0863 |
| (0.5, 2) | 2.5713 | -0.0658 | 0.1275 |
| **(0.5, 4)** | **4.4950** | **-0.1023** | **0.1868** |
| (0.5, 8) | 8.1879 | -0.0973 | 0.2098 |
| (0, 4) | 2.1619 | -0.0674 | 0.0647 |
| (0.25, 4) | 4.2394 | -0.0927 | 0.1648 |
| (0.75, 4) | 4.7027 | -0.1105 | 0.2034 |
| (1, 4) | 4.8540 | -0.1143 | 0.2112 |
