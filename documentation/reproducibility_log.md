# reproducibility log

## 18\. Oct 2026
- downloaded the paper to reproduce
- skimmed through the content to get an overview


## 20\. - 25\. Oct 2026
- read and analysed assigned paper
- familiarized with protein multi sequence alignment
- investigated the ARIES pipeline based on PLM embeddings
- identified the main claims of the paper
  1. better performance in the "twilight zone", low sequence identity
  2. better performance on large datasets
- explored the authors' github repository, avaliable datasets and their use in the paper, python scripts and CLI commands for running
- considered focusing on the claim "better performance in twilight zone" as reporoduction target
- pre selected the BAliBASE 3.0 dataset because the paper reports it is a challenging benchmark that also includes protein families with low sequence identity (hint in the paper: BAliBASE subset RV11 with very low sequence identity, probably a reproduction focus)
- considered to run ARIES vs. ClustalO because the github CLI reference showed by the parameter --compare clustalo that ARIES already is able to run it as a balsine competitor
- checked hardware, macbook M1 git and conda already installed, z book workstation nvidia GPU limited by 8 GB VRAM, git and conda already installed, both machines have python and JupyterLab installed
- git clone of the paper's github repository in a new project directory, following the Quickstart instructions 1) to 3) on the ARIES github repository on macbook and z book
- additionally created a jupyter lab kernel for ARIES
- explored the [BAliBASE](https://github.com/Singh-Lab/ARIES/tree/main/datasets/BAliBASE) dataset on ARIES github, found input data (FASTA files), curated aligned reference output data (.aln files) and xml data, for more details on the data create a dataset.md (still to do!)
- checked out GPU hardware available and reviewed BB11001.fasta as an example of the BAliBASE dataset with jupyter lab notebook ESM2_BB11001_Experiment.ipynb. CUDA, tokenizing and embedding calculation works. Reviewing the BAliBASE dataset showed 218 alignements in total. After filtering maxlen <= 1022 the experiment showed that 172 alignments remained on the contrary to 168 alignemnts reported in the paper. This difference has to be investigated.


## 30\. - 31\. Oct 2026

- perparing the reproduction plan, deadline Nov. 1, 2026
-  reproduce the results for BAliBASE with ARIES vs. ClustalO as shown in
Appendix D, Figure 8 and Figure 9
- scores SP and TC as reported in the paper
- ARIES parameter settings should follow the reported parameter in the paper
- created a reproduction project repository on my github account
- uploaded the written reproduction plan to GRIPS


## 05\. - 11\. Nov 2026

- git push README.md and renamed the empty log file to reproducibility_log.md
- investigated ARIES github commits on BAliBASE dataset to identify whether changes were made to BAliBASE before the paper was released on Jan. 02, 2026. Probably a difference in the number of alignments (168 vs 172 vs 218) occurs.
  - "git log --format="%h : %ad : %s" --date=short -- datasets/BAliBASE/inputs/" showed the following commits on BAliBASE:
    -  5e4332f : 2026-02-06 : refactoring and adding package code
    -  68333cf : 2025-11-24 : adding reference datasets
    -  51e96b8 : 2025-11-24 : adding reference datasets
- found out changes were made on BAliBASE before paper release, latest commit-id before: 68333cf
  - "git ls-tree -r --name-only 68333cf -- datasets/BAliBASE/inputs | grep -c '\.fasta$'" showed 172 input alignments, already more than 168 reported in the paper ?? perhaps another filtering ??
- received feedback on reproduction plan
 - "check Benjamini correction, seems to name Holm Bonferroni instead; ...", but Benjamini is right for the assigned January paper!
 - checked other versions of the paper, found out moere releases:
   - release Jan. 02, 2026, reported 168 BAliBASE alignments, default parameter settings
   - release Mar. 13, 2026, reported 218 BAliBASE alignments, changed parameter settings
   - release Oct. 01, 2026, reported 218 BALiBASE alignments (172 untiled and 46 tiled), changed parameter settings
- checked use of FIDS workstation instead of HP Z book
  - University VPN works fine
  - SSH works fine, 4 workstations are available
  - checked storage space on each workstation, but SSD storage ist limited
  - chose the workstation with most free storage space available
  - tested  git clone ARIES, worked fine
  - tested miniforge conda / mamba installation, error: not enough system tmp, perhaps a greater problem also for python env install, pytorch, cuda and huggingface cache for esm2-650m model
  - used debianforum.de, google etc. to solve the problem, created an user /tmp dir on the /loctmp SSD, used the hugging face doc for model cache
  - set the environment variables TMPDIR, PIP_CACHE_DIR and HF_HOME and reloaded the ~/.bashrc
  - removed old installation files, installed new miniforge3, conda init, worked fine
  - new git clone ARIES, created and activated ARIES environment and pip install . for python version of ARIES, worked fine
  - tested an ARIES run, worked fine, calculation took about 10 minutes (for comparison on the Z book same calculation took 50 minutes)
  - a storage wipe for the available workstations was announced for Friday 13th of November 2026, further work on the stations was postponed 
- started to convert paper log to digital log
- git commit and push of digital log, version until Oct. 31, 2026
- git commit and push oft the experimantal jupyter lab notebook and the January paper release as a .pdf file
- mail to ARIES author Prof. Mona Singh, qustions on the project

  
## 12\. - 15\. Nov 2026

- received response from the authors, sent a full version of the Oct 1, 2026 release in GenomeResearch, the authors have recommended to use this version for reproduction, confirmed that the currently available datasets and scripts were the foundation for the latest release of their results
- final decision to reproduce Oct 1, 2026 released paper
- read and checked the paper differences, especially the parameter settings
- decision to reproduce ARIES vs. MUSCLE, the best competitor against ARIES in the low sequence identity dataset 
- refined and updated the reproducion plan (not the final version, to be discussed with the seminar supervisor)
- created a data.md and described the BAliBASE dataset 
- updated the reproduction github
- after SSD wipe of the FIDS workstation, reconnected and searched for a workstation with enough storage
- decided to use remote workstation 4, created an user dir on /loctmp with enough storage
- followed and updated the installation guide, refreshed Linux bash terminal commands on debianforum.de
- run ARIES test on default parameter settings, worked fine
- checked the ARIES generated output files, looked fine, .fasta files with gaps and aligned sequences
- updated installation.md
- git commit to reproduction github, readme.md, data.md, installation.md, environment.yml, reproducibility_log.md
- current setup status is: ARIES installed with all dependencies, test run done on default parameter settings (not the reproduction settings!), output files checked, ready to start with reproduction
- to do before deadline: create git tag deliverable-2 and submit on GRIPS the github url and the full commit hash corresponding to the tag 


## 18\. Nov 2026

- received another email from the authors of the paper: new link to latest paper version released on Nov. 13, 2026 on bioRxiv, this is the recommended paper version and link I should use in my reproduction project
- update reproduction github: data.md (the commit hash) after changes of the ARIES githu by the ARIES authors, but no changes on BAliBASE dataset
- update READEME.md on reproduction github: latest link to the released paper from Nov. 13, 2026 as recommended by the ARIES authors
- check out running MUSCLE on the FIDS workstation for benchmark ARIES vs. MUSCLE, just with one BAliBASE example file BB11001.fasta, run successful
- update log and commit


## 19\. Nov - 06\. Dez 2026

- for reproduction MUSCLE on all BAliBASE datasets a jupyter notebook was created and exported to a py script for running on the FIDS workstation terminal, since MUSCLE computes one alignment, a loop was needed to align and store all datasets, run script: run_muscle.py on FIDS workstation
- after checking all MUSCLE aligned .fasta files, 218 files were downloaded on analysis macbook
- checked the parameter setting for ARIES reproduction run as reported in the assigned paper (Nov 2026 release)
- differences to default parameter settings in the py scripts found
- all parameter are reported without a value for maxlen
- if --maxlen is not set, default is <= 1022 residues, if it is set higher than 1022, ARIES uses tiling, but what if it is set to 2000 and there are sequence lengths that are higher than 2000 in the datasets?
- found hint in run aries.py line 150:<br>
  p.add_argument("--maxlen", type=int, default=1022, help="Max sequence length to include from dataset.<span style="color: red;"> Any alignments including sequenes longer than this will be skipped.</span> Sequences longer than 1022 will be processed via PLM tiling.")
- what value for maxlen should be used for reproduction? the maxlen value used for the ARIES run is not reported in the paper
- what could be a good value, find the longest sequence of BAliBASE dataset
- created a BAliBASE_exploration jupyter notebook, found out the longest sequence is 7923 residues, probably maxlen = 8000 is fine
- but to be sure and get confirmation about the used value, mail to the authors
- another issue on maxlen could be the tiling process, longer sequences have to be divided for being able to be processed in the ESM-2 PLM
- checked paper and scripts due to paper release changes since Jan 1, 2026, more than once, to find out how tiling is computed
- in the paper the authors reported in Appendix E, page 47: "... To work around this constraint, we adopt a tiling strategy that partitions long protein sequences into overlapping segments, thereby preserving contextual continuity across tile boundaries (Brandes et al. 2023). Each tile is processed independently by the PLM, and the resulting representations are subsequently aggregated using a position-weighted average."
- identified the tiling process in the forward function of the plm_wrapper.py, lines 94 to 154
- most relevant lines for merging the tiles by averaging, lines 144 to 146:
  -   embedding[start_idx: end_idx] += enc_embeddings[tid][:tile_length].to(device) => sum the embeddings at each residue position
  -   num_tiles[start_idx: end_idx] += 1 => count the number of contributing tiles at each residue position
  -   embedding = embedding / num_tiles[:, None] => averaging, divide the summed embeddings by the number of contributing tiles at each residue position

- seemed to be an arithmetic average, understood "position-weighted average" as not simply taking the arithmetic mean of the overlapping embeddings, but assigning different weights ti them depending on the residue's position within each tile (e.g. 0.3 x embedding from tile 1 + 0.7 x embedding from tile 2), assumption was that embeddings closer to the center of a tile might receive a higher weight than embeddings closer to its boundaries, due to differences in the available sequence context, did the authors use the available plm_wrapper.py on the current github or another version? Email to the authors
- noticed that the sequences are padded before being passed to the ESM-2, is the tiling threshold of 1022 amino acids applied before or after padding? Email to the authors
- response from the authors: 

  "Here are the answers to your questions:
  1. Any maxlen >= the longest sequence length is fine here. 8000 would be appropriate.
  2. Yes, you are interpreting the tile representation correctly. Tile representations are averaged equally at each residue, with no weighting based on position within the tile. The plm_wrapper.py script on GitHub is the one used in our paper.
  3. The tiling threshold applies after padding."

- parameter settings of released paper and used scripts clarified
- final parameter settings differing from default are set to:
  - w = 9
  - λ = 400
  - maxlen = 8000

- ARIES run on FIDS workstation with reproduction parameter settings, command:

```bash
   aries --input ./datasets/BAliBASE/inputs --output-dir ./outputs/BAliBASE --maxlen 8000 -w 9 -r 400
```
- runtime error occured: >>RuntimeError: Data processing error: CAS service error: IO Error: No space left on device (os error 28) OSError: Can't load the model for
'facebook/esm2_t33_650M_UR50D'<< 
- fixed error with ChatGPT hint, as suspected: TMPDIR, PIP_CACHE, HF_HOME were set non-persistent in ~/.bashrc
- set persistent in ~/.bashrc
- update installation.md section 7. and 14.
```   
   echo 'export TMPDIR=/loctmp/$USER/tmp' >> ~/.bashrc   
   echo 'export PIP_CACHE_DIR=/loctmp/$USER/pip_cache' >> ~/.bashrc   
   source ~/.bashrc  
   echo 'export HF_HOME=/loctmp/$USER/huggingface' >> ~/.bashrc  
   source ~/.bashrc
```

- ARIES run again on FIDS workstation with reproduction parameter settings, command:
  
```bash
aries --input ./datasets/BAliBASE/inputs --output-dir ./outputs/BAliBASE --maxlen 8000 -w 9 -r 400
``` 

- aries run took 16 min 58 sec, check number of .fasta files, families: "ls *.fasta | wc -l" , checked: 218 .fasta available

- download all ARIES run .fasta files on BAliBASE on analysis macbook, command
```
   scp -r <user>@<workstation>:</tmp_dir></user>/ARIES/outputs/BAliBASE .
```
  
- checked all files available, fine
- created a ARIESvsMUSCLE_analysis.ipynb jupyter notebook for reproduction of the paper results, analysis ran on macbook
- started analysing and reproducing the results
- problem occured: on RV11 MUSCLE mean SP score could be reproduced identically but not ARIES mean SP
- what could be the problem?
- checked all other RV families, ARIES was not reproducible identically for all RVs, however, MUSCLE was
- results:


| Method | RV11 | RV12 | RV20 | RV30 | RV40 | RV50 |
|---|---:|---:|---:|---:|---:|---:|
| ARIES reported | 0.790 | 0.929 | 0.917 | 0.839 | 0.900 | 0.905 |
| ARIES reproduction | 0.772 | 0.910 | 0.923 | 0.859 | 0.885 | 0.890 |
| MUSCLE reported | 0.685 | 0.942 | 0.912 | 0.855 | 0.910 | 0.911 |
| MUSCLE reproduction | 0.685 | 0.942 | 0.912 | 0.855 | 0.910 | 0.911 |

- checked environment, fine
- checked parameter settings, fine
- checked used datasets, fine
- checked functions used from ARIES scripts, fine
- checked the PLM, fine
- perhaps differences in the GPU the authors used with the PLM, not clarifiable by paper
- email to supervisor, if it is necessary to clarify with the authors by email
- decision: no further emails, take it as it is
- check with local GPU if there are differences within the output data
- yes, there was a difference between 8 files depending on the used GPU when generating the aligments, but no differences between calculated SP scores on XML core-block alignments
- nevertheless, not really explainable where these discrepancies derive from
- further analysis and statistical testing
- Test:  one-sided paired Wilcoxon signed-rank test, checked how it works and what ist tested and what does it show
- problem with formulated hypotheses because the Wilcoxon signed-rank test does not directly compare arithmetic means but evaluates the signed ranks of the paired SP score differences
- the hypotheses have to be slightly adjusted, email to supervisor to be scheduled
- since RV11 is defined as the primary reproduction target and the overall BAliBASE dataset as a secondary, supplementary target, both hypotheses are evaluated separately at a significance level of α = 0.05, therefore, no Holm–Bonferroni correction as in the paper is applied, and the reported p-values will remain unadjusted, the significance level of α = 0.05 applies to each test individually
- analysed and tested on all BAliBASE families
- all results within the numerical reproduction criteria
- p-value for RV11 fine, H<sub>0</sub> rejected
- p-value for all BAliBASE not fine, H<sub>0</sub> not rejectable
- all results reported to README.md and results.md, also available in the ran jupyter notebook
- update README.md, main parameter settings table for better understanding
- update results.md with discrepancy between reported results and reproduction results
- update installation.md, used ChatGPT and Google to fix technical issues
- checked all, used ChatGPT and Google to improve language and presentation on github
- to do: commit and push latest version to git and tag deliverable-3 and hash



