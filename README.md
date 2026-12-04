# ARIES-Reproduction

## Project Description

This project documents the reproduction of selected benchmark results of the paper:

**»Fast, accurate construction of multiple sequence alignments from protein language
embeddings«**, Minh Hoang, Isabel Armour-Garb and Mona Singh

Paper version as released on Nov. 13, 2026 in [bioRxiv](https://www.biorxiv.org/content/10.64898/2026.01.02.697423v4).

ARIES is a Multi Sequence Alignment (MSA) algorithm. The authors combine embeddings technology from protein language models (PLM) to construct a windowed reciprocal-weighted embedding similarity metrics. ARIES seems to achieve higher accuracy than existing approaches. The paper claims improvement for datasets with low sequence identity, called the twilight-zone. It also claims to scale well for large numbers of sequences.


### Reproduction target

Focus of this reproduction project is the performance of the **ARIES** framework, as provided in the [ARIES GitHub](https://github.com/Singh-Lab/ARIES), against the **MUSCLE** MSA algorithm on the **BAliBASE 3.0** dataset. More on BAliBASE you can find [here](data.md). Primary evaluation metric as defined in the paper in Appendix C, is the Sum-of-Pairs (SP) score which is subject of this reproduction.

<br>![Fig. 3 - ARIES performance](<documentation/images/Screenshot 2026_paper_repro ARIES outperforms.jpg>)

*Source: Screenshot from Fig. 3 in the assigned paper (Hoang et al., 2026), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

<br>**Numerical Reproduction:** 

Investigation of the paper's claim that ARIES outperforms the MUSCLE algorithm, the best performing algorithm on [BAliBASE 3.0](data.md) dataset in subset RV11 (low sequence identity). Primary target is to reproduce the SP score advantage of ARIES in subset RV11. Secondary target is to reproduce the SP score advantage in BAliBASE over all alignments.


---

SP score from ARIES paper, page 36 (S1):


Let $\mathcal{R}$ be the set of tuples $(i,j,u,v)$ specifying that residue $u$ of sequence $i$ aligns with residue $v$ in sequence $j$ in the reference alignment, and let $\mathcal{P}$ be the corresponding set for the predicted alignment.



$$
\mathrm{SP}(\mathcal{P}, \mathcal{R})
\triangleq
\frac{
\displaystyle\sum\limits_{(i,j,u,v)\in\mathcal{P}}
\mathbb{1}\left[(i,j,u,v)\in\mathcal{R}\right]
}{
|\mathcal{R}|
}
$$



The indicator function $\mathbb{1}[\cdot]$ equals $1$ if the condition is true and $0$ otherwise. In this case, it checks whether a residue pair in the predicted alignment $\mathcal{P}$ is also present in the reference alignment $\mathcal{R}$.


---

</br>
   Numerical Reference Results (BAliBASE 3.0)

| Dataset | ARIES Mean SP | MUSCLE Mean SP | ARIES advantage (ΔSP) |
|---|---:|---:|---:|
| BAliBASE (all 218 alignments) | 0.88 | 0.87 | ≈ +0.01 |
| RV11 (38 alignments) | 0.790 | 0.685 | +0.105 |

*Source: Based on Hoang et al. (2026), Figure 3b and Appendix E, Table S2.*



<u>Numerical Criteria of Success:</u>

  - Primary Target: ARIES Advantage on BAliBASE RV11

    Numerical success is achieved if the reproduced mean SP scores differ by no more than ±0.03 absolute SP points.

  - Secondary Target: ARIES Advantage on Overall BAliBASE (Figure 3b)

    Numerical success is achieved if the reproduced mean SP scores differ by no more than ±0.03 absolute SP points.

  
<br>**Scientific Conclusion:**

Investigation whether the reproduction supports the paper's claim that ARIES outperforms MUSCLE in terms of SP score.
- Primary Hypothesis (BAliBASE RV11):

  H<sub>0</sub> : ARIES does not achieve higher SP scores than MUSCLE on the BAliBASE RV11 subset
  
  H<sub>1</sub> : ARIES achieves higher SP scores than MUSCLE on the BAliBASE RV11 subset.
  

- Secondary Hypothesis (Overall BAliBASE):

  H<sub>0</sub> : ARIES does not achieve higher SP scores than MUSCLE across all 218 BAliBASE alignments.

  
  H<sub>1</sub> : ARIES achieves higher SP scores than MUSCLE across all 218 BAliBASE alignments.

<u>Criteria of Scientific Support:</u>

For each reproduction target, the paper's claim is considered supported if both of the following criteria are met:

- ARIES achieves a higher reproduced mean SP score than MUSCLE (ΔSP > 0).
- The one-sided paired Wilcoxon signed-rank test yields a statistically significant result (p-value < 0.05).

Both hypotheses are evaluated separately at a significance level of α = 0.05. No multiple testing correction is applied, and the reported p-values are unadjusted.

 ### ARIES Parameter Settings and Hardware Specifications for Reproduction

Installation intsructions and hardware requirements, ARIES python Scripts, datasets, CLI commands for running ARIES, default parameter settings and furhter information is available on the [ARIES GitHub](https://github.com/Singh-Lab/ARIES). 

<u>Reproduction Settings</u>:

For reproduction the **environment.yml** of the official ARIES GitHub is activated. It is also available on this repository. For running the ARIES software the parameter settings reported in the paper are used.


 **Main Parameter Settings for Reproduction**

| Parameter | Setting | Description |
|---|---|---|
| PLM | ESM-2, 650M parameters (default) | Pretrained transformer model |
| embedding layers | last ℓ = 9 layers (default)  | Layers used for concatinating residue representations |
| window span (w) | -w 9 | Window size for alignment scoring |
|reciprocal weight (λ) | -r 400 | Controls the strength of reciprocal reinforcement to reward mutually consistent residue correspondences |
| star alignment template | top ⌈ln N ⌉ medoids (default) | Number of selected template sequences for N input sequences |
| long-sequence handling | --maxlen 8000 (tiling for sequences > 1022 residues) | Enables processing sequences exceeding the model's input limit |
| MUSCLE 5.1 settings | default parameters | Baseline alignment algorithm |
| benchmark dataset | BAliBASE 3.0 | 218 reference alignments |
| primary subset | RV11 | 38 reference alignments |
| evaluation metric | SP score | evaluated against reference data |

<br>A GitHub clone of the ARIES repository is used. The currently available scripts and datasets were the foundation for the scientific work of the assigned paper released on Nov. 13, 2026, as the authors confirmed.


<br>**Hardware Specification for Reproduction**

- Linux workstation
- CPU: Intel Xeon W3-2435 (16 logical cores)
- RAM: 64 GB
- GPU: NVIDIA RTX 4500 Ada (24 GB VRAM)
- Storage: Shared SSD (up to 400 GB, subject to availability and usage by other users)

---

## Reproduction Results are available [here](results.md).




## Installation Instructions

**Detailed quickstart instructions for installation and software running is available in [installation.md](installation.md).**

---

## References

**Assigned paper:** Hoang et al. (2026) – Fast, accurate construction of multiple sequence alignments from protein language embeddings. [bioRxiv](https://www.biorxiv.org/content/10.64898/2026.01.02.697423v4)

**Official ARIES Repository:** Singh-Lab/ARIES on GitHub. (https://github.com/Singh-Lab/ARIES)

**MUSCLE Paper:** Edgar, R. C. (2022). *Muscle5: High-accuracy alignment ensembles enable unbiased assessments of sequence homology and phylogeny.* Nature Communications, 13, 6968. [DOI: 10.1038/s41467-022-34630-w](https://doi.org/10.1038/s41467-022-34630-w)

**MUSCLE Repository:** [https://github.com/rcedgar/muscle/releases/tag/v5.1](https://github.com/rcedgar/muscle/releases/tag/v5.1)