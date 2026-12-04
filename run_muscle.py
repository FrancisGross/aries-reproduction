#!/usr/bin/env python
# coding: utf-8

# ## MUSCLE 5.1 - BAliBASE Benchmark for ARIES reproduction project

# In[ ]:


# imports

import os
from pathlib import Path
import subprocess


# In[ ]:


# define server paths
BASE_DIR = Path("/loctmp") / os.environ["USER"]

INPUT_DIR = BASE_DIR / "ARIES/datasets/BAliBASE/inputs"
MUSCLE_BIN = BASE_DIR / "miniforge3/envs/muscle51/bin/muscle"
OUTPUT_DIR = BASE_DIR / "MUSCLE/outputs/BAliBASE"

# create output directory if it does not exist
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# In[ ]:


# all BAliBASE input files, expected 218 files
input_files = sorted(INPUT_DIR.glob("*.fasta"))

print(f"Number of input files: {len(input_files)}")

if len(input_files) != 218:
    raise RuntimeError("Expected 218 BAliBASE input files.")


# In[2]:


# run MUSCLE for each BAliBASE input file on MUSCLE default parameter settings as reported in the ARIES paper
for input_file in input_files:
    
    
    output_file = OUTPUT_DIR / input_file.name
    
    print(f"Aligning: {input_file.name}")
    
    subprocess.run(
        [
            str(MUSCLE_BIN),
            "-align", str(input_file),
            "-output", str(output_file)
        ],
        check=True
    )


# In[ ]:


# check MUSCLE output files
output_files = sorted(OUTPUT_DIR.glob("*.fasta"))

print(f"Number of input files: {len(input_files)}")
print(f"Number of output files: {len(output_files)}")

# compare input and output filenames
input_names = {file.name for file in input_files}
output_names = {file.name for file in output_files}

if input_names == output_names:
    print("All expected alignment files are present.")
else:
    print("Warning: Input and output filenames do not match.")
    print("Missing files:", input_names - output_names)
    print("Unexpected files:", output_names - input_names)


# In[ ]:


# check and have a look on alignment
if output_files:
    have_a_look_alignment = output_files[0]
    
    
    print(f"\nExample alignment: {have_a_look_alignment.name}")
    print(have_a_look_alignment.read_text())



# In[ ]:


# output directory for download
print(f"\nMUSCLE alignments are stored in: \n{OUTPUT_DIR}")

print("\nThe alignment files can be downloaded for further\n analysis, scoring and visualization. \n")


# In[ ]:




