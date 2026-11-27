# Tree (`0000_country`)

[← Back to the main README](../../../README.md#results)

VIS/NIR pair `0000_country` from the EPFL RGB-NIR Scene Dataset. Shown in Fig. 2 and Fig. 4 of the paper. Click any image to view it at full resolution.

The trees cast strong shadows onto the road and grass, and the bus stops behind them are in shadow. Our method makes the shadowed regions (tree bark, bus stop interior) much brighter and clearer, and the leaves gain definition from the NIR image.

## Comparison

<table>
<tr>
<td colspan="2" align="center"><a href="../../inputs/0000_country_rgb.png"><img src="../../inputs/0000_country_rgb.png" width="250"></a><br>VIS</td>
<td colspan="2" align="center"><a href="../../inputs/0000_country_nir.png"><img src="../../inputs/0000_country_nir.png" width="250"></a><br>NIR</td>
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
| (0, 1) | 0.1155 | -0.0006 | 0.0059 |
| (0.5, 1) | 0.1480 | 0.0025 | 0.0057 |
| (0.5, 2) | 0.3158 | -0.0004 | 0.0142 |
| **(0.5, 4)** | **0.6578** | **-0.0045** | **0.0298** |
| (0.5, 8) | 1.5513 | 0.0002 | 0.0515 |
| (0, 4) | 0.6090 | -0.0090 | 0.0302 |
| (0.25, 4) | 0.6442 | -0.0062 | 0.0310 |
| (0.75, 4) | 0.6690 | -0.0027 | 0.0278 |
| (1, 4) | 0.6776 | -0.0003 | 0.0253 |
