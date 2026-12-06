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

---


## Discrepancies Between Reported and Reproduced Results

### Numerical Discrepancies

The reported mean SP scores for MUSCLE could be reproduced
for all BAliBASE RV subsets to the reported precision.
However, the reproduced mean SP scores for ARIES differ
from the reported results across all six RV subsets.

| Method | RV11 | RV12 | RV20 | RV30 | RV40 | RV50 |
|---|---:|---:|---:|---:|---:|---:|
| ARIES reported | 0.790 | 0.929 | 0.917 | 0.839 | 0.900 | 0.905 |
| ARIES reproduction | 0.772 | 0.910 | 0.923 | 0.859 | 0.885 | 0.890 |
| MUSCLE reported | 0.685 | 0.942 | 0.912 | 0.855 | 0.910 | 0.911 |
| MUSCLE reproduction | 0.685 | 0.942 | 0.912 | 0.855 | 0.910 | 0.911 |



Despite these discrepancies, the predefined numerical
success criteria of ±0.03 absolute SP points were met
for both reproduction targets.

### Statistical Discrepancies

For the primary reproduction target (RV11), the
reproduced results support the paper's claim that
ARIES outperforms MUSCLE.

However, for the secondary reproduction target
(all BAliBASE), the statistical significance
reported in the paper could not be reproduced.

Although ARIES achieves a slightly higher mean SP score on all BAliBASE
than MUSCLE (0.874 vs. 0.870), the one-sided paired
Wilcoxon signed-rank test shows a p-value of 0.147459.
Therefore, the null hypothesis could not be rejected.

This differs from the paper, which reports a statistically
significant advantage of ARIES over MUSCLE on all BAliBASE 3.0 families.


### Investigation of GPU-related Differences in ARIES Alignments

After checking the reproduction environment, parameter settings, used datasets, functions used from ARIES scripts and the PLM, no differences from the settings described in the paper and confirmed by the authors were identified. Another explanation for the observed discrepancies could have been the use of different GPU hardware for the generation of protein embeddings by the PLM. Since the GPU used by the authors for the BAliBASE experiments could not be determined from the paper, an additional ARIES run was performed on a different local GPU.

Finally, the reproducibility of ARIES was evaluated across two computational environments using all 218 BAliBASE 3.0 files.

#### Computational environments

| Specification | FIDS workstation | Local HP ZBook |
|---|---|---|
| GPU | NVIDIA RTX 4500 Ada | NVIDIA RTX A4000 |
| GPU memory | 24 GB | 8 GB |
| BAliBASE families | 218 | 218 |

Both runs used the paper's ARIES parameter settings for reproduction.


#### Overall reproducibility results on different GPUs

The results showed that 210 of the 218 alignments (96.33%) were identical across both computational environments. Although the remaining eight alignments differed at the full-alignment level, all 218 core-block alignments and their corresponding SP scores were identical. Thus, the differences between the two tested computational environments do not explain the discrepancies between the reproduced and the paper SP scores.

#### Results of the remaining eight files with different alignments

| Subset | Families | Different full alignments | Different XML core-block alignments | Different SP Core Scores | Δ Mean SP (Local − FIDS) |
|---|---:|---:|---:|---:|---:|
| RV11 | 38 | 1 | 0 | 0 | 0.000 |
| RV12 | 44 | 0 | 0 | 0 | 0.000 |
| RV20 | 41 | 0 | 0 | 0 | 0.000 |
| RV30 | 30 | 1 | 0 | 0 | 0.000 |
| RV40 | 49 | 4 | 0 | 0 | 0.000 |
| RV50 | 16 | 2 | 0 | 0 | 0.000 |
| **Overall** | **218** | **8** | **0** | **0** | **0.000** |

</br>However, GPU-related effects cannot be ruled out entirely, as the GPU hardware used by the authors remains unknown and only two computational environments were investigated.

The exact reasons for the discrepancies in the reproduced ARIES results could not be identified.