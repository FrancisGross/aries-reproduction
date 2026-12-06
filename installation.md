# Reproduction and Installation guide

This guide describes to run ARIES reproduction on a FIDS remote workstation at the University of Regensburg. 

## Available workstation hardware on FIDS

- Linux workstation
- CPU: Intel Xeon W3-2435 (16 logical cores)
- RAM: 64 GB
- GPU: NVIDIA RTX 4500 Ada (24 GB VRAM)

## Installation instructions

1. Open your VPN tunnel to the university network, Campus IT will support you if necessary, make sure the VPN connection is active before continuing
2. Conntect to a FIDS remote workstation via SSH
   - open a terminal on your local machine
   - connect to one of the available FIDS workstations, further information [FIDS](https://fids-admin.git-pages.uni-regensburg.de/fids-it-info/fids-services/cip-pools.html), choose one of the workstation names for SSH, enter your password if required
     
```bash
    ssh <your_username>@<workstation_name>.ur.de 
``` 

4. Change directory to /loctmp, since storage is low on /home/$USER and check if there is a minimum of 40 GB free to use

```bash
    cd /loctmp 
``` 


```bash
    df -h  /loctmp 
``` 
5. Change workstation if available storage is too low, check out storage on the other workstations, enter password when required and change workstation 

```bash
    ssh <workstation_name>.ur.de 'df -h /loctmp'
``` 

```bash
    exit
    ssh <your_username>@<workstation_name>.ur.de 
``` 

6. Create your own directory on the local SSD, $USER contains your username in bash, change directory to user

```bash
    mkdir -p /loctmp/$USER
    cd /loctmp/$USER
``` 

7. Prepare temp storage, due to limited storage on system /tmp or the /home directory and set environment variables for software installation 

```bash
    mkdir -p /loctmp/$USER/tmp
    export TMPDIR=/loctmp/$USER/tmp
    export PIP_CACHE_DIR=/loctmp/$USER/pip_cache
``` 

8. Download and install miniforge

```bash
    wget https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-Linux-x86_64.sh
``` 
   
```bash
    bash Miniforge3-Linux-x86_64.sh -b -p /loctmp/$USER/miniforge3
``` 

9. Initalize conda

```bash
   cd /loctmp/$USER/miniforge3/bin
   ./conda init
   source ~/.bashrc
``` 

10. Clone ARIES from GitHub

```bash
   cd /loctmp/$USER
   git clone https://github.com/Singh-Lab/ARIES.git
   cd ARIES
``` 

- to use the same ARIES version as in this reproduction run, use the the git hash

```bash
   git checkout 891571bd9d2e435d25c98d7694511f954b6866f7
``` 
      
- check the current commit, the output hash should be the same

```bash
   git rev-parse HEAD
``` 

11. Create the ARIES environment and activate

```bash
   mamba env create -f environment.yml
``` 

- activate (ARIES)

```bash
   conda activate ARIES
``` 

12. Install the ARIES package into the python environment

```bash
   pip install .
``` 

13. Check [PyTorch](https://docs.pytorch.org/docs/2.15/index.html) and CUDA - nvidia GPU available

```bash
   python -c "import torch; print(torch.__version__); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0))"
``` 
- the output for the reproduction installation was:

    - 2.6.0+cu124
    - True
    - NVIDIA RTX 4500 Ada Generation
    
    <br>or for a quick check, type into bash:

```bash
   nvidia-smi
```



14. Prepare the Hugging Face cache for the PLM ESM-2 650M as recommended in the Hugging Face documentation for the /facebook/esm2_t33_650M_UR50D model

```bash
    export HF_HOME=/loctmp/$USER/huggingface
```    

15. Run ARIES for a first test with default parameter settings on BAliBASE dataset

```bash
    aries --input ./datasets/BAliBASE/inputs --output-dir ./outputs/BAliBASE
```  

16. Check your first results, in dir /loctmp/username/ARIES/outputs/BAliBASE

```bash
   cd /loctmp/$USER/ARIES/outputs/BAliBASE
   ls -lh
```  

- count the generated files, result should be 172 files

```bash
   find . -type f | wc -l
```  

- have a look at the first aligned dataset BB11001.fasta

```bash
    cat BB11001.fasta
``` 

17. Run ARIES on FIDS workstation with parameter settings reported in the REAMDME.md for reproduction

```bash
    aries --input ./datasets/BAliBASE/inputs --output-dir ./outputs/BAliBASE --maxlen 8000 -w 9 -r 400
```  

All files in ./outputs/BAliBASE are being overwritten each new run!


18. Check ARIES run results

- list files and check date, time, should fit your run


```bash
   cd /loctmp/$USER/ARIES/outputs/BAliBASE
   ls -lh
```  

 - count the generated files, result should be 218 files

```bash
   find . -type f | wc -l
```  

19. Download and install MUSCLE 5.1 on workstation

- install MUSCLE
```bash
    conda create -n muscle51 -c conda-forge -c bioconda --strict-channel-priority "muscle==5.1"
``` 
- check MUSCLE version, should be 5.1
```bash
    conda run -n muscle51 muscle -version
``` 
- in case of error, check the error message, available disk space and network connection, try again

20. Create a working directory for MUSCLE on workstation and cd
```bash
   mkdir -p /loctmp/$USER/MUSCLE
   cd /loctmp/$USER/MUSCLE
``` 

21. Clone frist ARIES git and second aries-reproduction git (within ARIES clone) on your local machine (also recommended for using analysis jupyter notebook later on) and upload run_muscle.py script
- **IMPORTANT: open a new terminal und your local machine!**

```bash
    git clone https://github.com/Singh-Lab/ARIES.git
    cd ARIES
    git checkout 891571bd9d2e435d25c98d7694511f954b6866f7
    git clone https://github.com/FrancisGross/aries-reproduction.git
    cd aries-reproduction
```     
- upload the run_muscle.py script to the MUSCLE directory on the workstation
```bash
    scp run_muscle.py <your_username>@<workstation_name>.ur.de:/loctmp/username/MUSCLE/
```     

22. Run MUSCLE using run_muscle.py script on the workstation in /loctmp/$USER/MUSCLE
- **IMPORTANT: go back to your terminal on FIDS workstation!**

```bash
    cd /loctmp/$USER/MUSCLE
    python3 run_muscle.py
```  
- the script runs MUSCLE with default parameter settings on all 218 BAliBASE input files and automatically saves the results

23. Check the MUSCLE results, should be 218 .fasta files, check date and time of runnig

```bash
    cd outputs/BAliBASE
    ls -lht
    ls *.fasta | wc -l
```  

24. Create local directories for the alignment files in aries-reproduction gitclone on your local machine
- **IMPORTANT: open your local terminal and move to the aries-reproduction repository!**
  
- create directories
```bash
    cd aries-reproduction
    mkdir -p ARIES_outputs MUSCLE_outputs
```    

- download ARIES alignments, .fasta files, from workstation
```bash
    scp '<your_username>@<workstation_name>.ur.de:/loctmp/<username>/ARIES/outputs/BAliBASE/*.fasta' ARIES_outputs/
```   

- download MUSCLE alignments, .fasta files, from workstation
```bash
    scp '<your_username>@<workstation_name>.ur.de:/loctmp/<username>/MUSCLE/outputs/BAliBASE/*.fasta' MUSCLE_outputs/
```   

25. Check the downloaded alignment files, both should contain 218 .fasta files

```bash
    ls ARIES_outputs/*.fasta | wc -l
    ls MUSCLE_outputs/*.fasta | wc -l
```  

26. Run analysis on local machine in aries-reproduction clone, either linux (x86-64) or macOS (Apple Silicon)

- **IMPORTANT: next steps run in terminal on your local machine, you can exit the FIDS workstation!**

- create conda environment (linux)

```bash
    conda env create -f environment.yml
```  
  
- create conda environment (macOS)

```bash
    conda env create -f environment-osx-arm64.yml
```  

- alternatively, you can use Mamba instead of Conda by replacing conda with mamba
- if conda or mamba is not installed, you will find installation [here](https://github.com/conda-forge/miniforge), miniforge includes both, Conda and Mamba
    
27. Activate the ARIES environment

```bash
    conda activate ARIES
```     

28. With the ARIES environment activated, install and register the ARIES jupyter kernel

```bash
    conda install -c conda-forge ipykernel
```

```bash
    python3 -m ipykernel install --user --name aries --display-name "Python (ARIES)"
```

29. Optional: install JupyterLab

```bash
    conda install -c conda-forge jupyterlab
```

- alternatively, Jupyter Notebook or Visual Studio Code 

30. Start JupyterLab and open the analysis notebook

- **IMPORTANT: you need to be in the aries-reproduction directory and the ARIES environment is activated**

```bash
    jupyter lab
```

- open ARIESvsMUSCLE_analysis.ipynb in JupyterLab

- the registered Python (ARIES) kernel should be selected automatically, if not, select it manually

31. Run the analysis and check the results

- restart the kernel and run all cells of the notebook, e.g. by selecting Kernel => Restart Kernel and Run All Cells
- after execution check:
  - all cells have been executed without errors
  - the calculated scores, statistical results and plots match the provided repro reference results
- the reproduction and analysis of ARIES vs. MUSCLE is now done

32. Troubleshooting

- if any errors occur during this reproduction and analysis process:
  - check error messages
  - check linux, conda etc. forums
  - use AI tools for assistance
- finally start over and carefully revisit all the crucial steps and try again