# Installation Guide

This hands-on uses Python, JupyterLab, ArgoPy, xarray, and common scientific plotting packages. The recommended installation path is Miniforge/Mambaforge with packages from `conda-forge`.

Please complete the setup before the summer school if possible.

## Option A - Recommended: Miniforge Or Mambaforge

### 1. Install Miniforge

Download Miniforge for your operating system:

<https://conda-forge.org/download/>

After installation, open the terminal application provided by Miniforge.

- **macOS:** Terminal is fine after installation.
- **Windows:** use "Miniforge Prompt" or "Anaconda Prompt".
- **Linux:** use your normal terminal.

### 2. Create The Course Environment

From the folder containing this repository:

```bash
mamba env create -f environment.yml
```

If `mamba` is not available, use:

```bash
conda env create -f environment.yml
```

### 3. Activate The Environment

```bash
mamba activate adriaclimplus-argo
```

or:

```bash
conda activate adriaclimplus-argo
```

### 4. Register The Jupyter Kernel

```bash
python -m ipykernel install --user --name adriaclimplus-argo --display-name "AdriaClimPlus Argo"
```

### 5. Start JupyterLab

```bash
jupyter lab
```

Open:

```text
notebooks/00_check_installation.ipynb
```

Select the kernel named:

```text
AdriaClimPlus Argo
```

## Option B - Existing Conda Installation

If you already use Anaconda or Miniconda:

```bash
conda env create -f environment.yml
conda activate adriaclimplus-argo
python -m ipykernel install --user --name adriaclimplus-argo --display-name "AdriaClimPlus Argo"
jupyter lab
```

## Option C - Google Colab Fallback

Use Colab only if local installation fails. In Colab, run this in the first cell:

```python
!pip install -r requirements-colab.txt
```

Cartopy can be slow or fragile on Colab, so the notebooks should include non-Cartopy fallback plots where possible.

## Check Your Installation

You can run the script:

```bash
python scripts/check_environment.py
```

Or run the notebook:

```text
notebooks/00_check_installation.ipynb
```

The check should:

- import the required libraries;
- print Python and package versions;
- configure a writable course cache for ArgoPy and plotting;
- create a simple plot;
- optionally perform a small ArgoPy data request if internet access is available.

## Common Problems

### `mamba` Is Not Found

Use `conda` instead:

```bash
conda env create -f environment.yml
```

### Jupyter Opens With The Wrong Python

Make sure the environment is active:

```bash
conda activate adriaclimplus-argo
```

Then reinstall the kernel:

```bash
python -m ipykernel install --user --name adriaclimplus-argo --display-name "AdriaClimPlus Argo"
```

### Windows Path Problems

Use Miniforge Prompt or Anaconda Prompt. Avoid spaces and special characters in the folder path if possible.

### Data Download Is Slow Or Fails

This can happen because Argo servers, ERDDAP, or the local network are temporarily slow. During the school, we will also provide a small offline sample dataset in `data/sample/`.

The first notebooks automatically fall back to this sample if the live request fails.

To force the notebooks to use the offline sample immediately, start Jupyter from a terminal with:

```bash
ADRIACLIMPLUS_FORCE_SAMPLE=1 jupyter lab
```

On Windows Command Prompt, use:

```bat
set ADRIACLIMPLUS_FORCE_SAMPLE=1
jupyter lab
```

## What To Send If You Need Help

Please send:

- your operating system;
- the command you ran;
- a screenshot or copy of the error message;
- the output of:

```bash
python scripts/check_environment.py
```
