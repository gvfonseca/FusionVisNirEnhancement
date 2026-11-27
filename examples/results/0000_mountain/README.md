# Mountain (`0000_mountain`)

[← Back to the main README](../../../README.md#results)

VIS/NIR pair `0000_mountain` from the EPFL RGB-NIR Scene Dataset. Not shown in the paper. Click any image to view it at full resolution.

## Comparison

<table>
<tr>
<td colspan="2" align="center"><a href="../../inputs/0000_mountain_rgb.png"><img src="../../inputs/0000_mountain_rgb.png" width="250"></a><br>VIS</td>
<td colspan="2" align="center"><a href="../../inputs/0000_mountain_nir.png"><img src="../../inputs/0000_mountain_nir.png" width="250"></a><br>NIR</td>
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
| (0, 1) | 0.0883 | -0.0137 | 0.0049 |
| (0.5, 1) | 0.6817 | -0.0115 | 0.0276 |
| (0.5, 2) | 1.1197 | -0.0242 | 0.0526 |
| **(0.5, 4)** | **1.7295** | **-0.0439** | **0.0811** |
| (0.5, 8) | 2.7689 | -0.0487 | 0.0984 |
| (0, 4) | 0.4784 | -0.0231 | 0.0263 |
| (0.25, 4) | 1.4894 | -0.0411 | 0.0700 |
| (0.75, 4) | 1.9555 | -0.0417 | 0.0905 |
| (1, 4) | 2.1643 | -0.0373 | 0.0980 |
