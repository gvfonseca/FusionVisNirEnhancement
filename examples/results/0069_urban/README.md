# Apartment (`0069_urban`)

[← Back to the main README](../../../README.md#results)

VIS/NIR pair `0069_urban` from the EPFL RGB-NIR Scene Dataset. Shown in Fig. 2 and Fig. 4 of the paper. Click any image to view it at full resolution.

The wooden boards and supports around the second window from the right on the top floor are well defined in the NIR image but not in the VIS image; they become visible in our enhanced image.

## Comparison

<table>
<tr>
<td colspan="2" align="center"><a href="../../inputs/0069_urban_rgb.png"><img src="../../inputs/0069_urban_rgb.png" width="250"></a><br>VIS</td>
<td colspan="2" align="center"><a href="../../inputs/0069_urban_nir.png"><img src="../../inputs/0069_urban_nir.png" width="250"></a><br>NIR</td>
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
| (0, 1) | 0.0703 | -0.0003 | 0.0039 |
| (0.5, 1) | 0.1359 | 0.0019 | 0.0101 |
| (0.5, 2) | 0.3743 | 0.0004 | 0.0231 |
| **(0.5, 4)** | **0.6429** | **-4.98E-05** | **0.0359** |
| (0.5, 8) | 1.1124 | -0.0043 | 0.0458 |
| (0, 4) | 0.3711 | -0.0028 | 0.0174 |
| (0.25, 4) | 0.6248 | -0.0018 | 0.0348 |
| (0.75, 4) | 0.6547 | 0.0020 | 0.0353 |
| (1, 4) | 0.6603 | 0.0049 | 0.0334 |
