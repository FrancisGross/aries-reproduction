# Reproduction Results ARIES vs. MUSCLE on BAliBASE 3.0

## Results Primary Reproduction Target (ARIES vs. MUSCEL on BAliBASE RV11, n=38)

### Numerical Reproduction

| Source | Dataset | ARIES Mean SP | MUSCLE Mean SP | ARIES advantage (ΔSP) | Numerical Criteria of Success |
|---|---|---:|---:|---:|:---:|
| Reproduction | RV11 (38 alignments) | 0.772 | 0.685 | +0.087 | ±0.03 absolute SP points |
| Original paper (Nov. 2026) | RV11 (38 alignments) | 0.790 | 0.685 | +0.105 | – |

</br>The numerical reproduction was successful. While the mean SP score of MUSCLE was reproduced to the reported precision, the mean SP score of ARIES was 0.018 lower than reported in the paper. However, this difference is within the predefined criteria of success ±0.03 absolute SP points. </br>


<p align="center">
  <img src="documentation/images/v-plot_aries_vs_muscle_rv11.jpg" width="400">
</p>



### Statistical Evaluation

A one-sided paired Wilcoxon signed-rank test was performed to evaluate whether ARIES outperforms MUSCLE on the BAliBASE RV11 subset.

| Statistical measure     |   Result |
|-------------------------|---------:|
| Number of alignments    |       38 |
| ARIES better            |       30 |
| MUSCLE better           |        5 |
| Equal SP scores         |        3 |
| Wilcoxon test statistic |    550.0 |
| Significance level (α)  |     0.05 |
| p-value                 | 0.000059 |

Since the p-value is below the significance level of 0.05, the null hypothesis (H₀) is rejected.

### Scientific Conclusion

The results support the hypothesis that ARIES outperforms MUSCLE on the BAliBASE RV11 subset. Therefore, this reproduction supports the paper's claim that ARIES performs better than MUSCLE on protein families with low sequence identity.


---

## Results Secondary Reproduction Target (ARIES vs. MUSCLE on all BAliBASE families, n=218)

### Numerical Reproduction

| Source | Dataset | ARIES Mean SP | MUSCLE Mean SP | ARIES Advantage (ΔSP) | Numerical Criteria of Success |
|---|---|---:|---:|---:|:---:|
| Reproduction | BAliBASE (218 alignments) | 0.874 | 0.870 | +0.004 | ±0.03 absolute SP points |
| Original paper (Nov. 2026) | BAliBASE (218 alignments) | 0.88 | 0.87 | ≈ +0.01 | – |

The numerical reproduction was successful. The mean SP score of MUSCLE was reproduced to the reported precision, while the mean SP score of ARIES was slightly lower than reported in the paper. Both results are within the criteria of success ±0.03 absolute SP points.</br>


<p align="center">
  <img src="documentation/images/v-plot_aries_vs_muscle_all.jpg" width="400">
</p>



### Statistical Evaluation

A one-sided paired Wilcoxon signed-rank test was performed to evaluate whether ARIES outperforms MUSCLE on the complete BAliBASE dataset.

| Statistical measure     |   Result |
|-------------------------|---------:|
| Number of alignments    |      218 |
| ARIES better            |      114 |
| MUSCLE better           |       97 |
| Equal SP scores         |        7 |
| Wilcoxon test statistic |  12113.0 |
| Significance level (α)  |     0.05 |
| p-value                 | 0.147459 |

Since the p-value is above the significance level of 0.05, the null hypothesis (H₀) cannot be rejected.

### Scientific Conclusion

Although ARIES achieves a slightly higher mean SP score, the difference is not statistically significant. Therefore, the reproduction does not confirm the paper's claim that ARIES significantly outperforms MUSCLE on the complete BAliBASE 3.0 dataset.