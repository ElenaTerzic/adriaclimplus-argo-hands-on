# Installation Guide

This hands-on uses Python, JupyterLab (or VS Code), ArgoPy, xarray, and common
scientific plotting packages. The recommended setup is **Miniforge** with packages
from **conda-forge**.

> **Please complete the setup before the summer school.** If your internet is slow
> on the day, a fully working environment plus the bundled offline sample data means
> you can still follow every notebook.

---

## Before The Summer School — Checklist

Do these once, on the laptop you will bring:

1. Install **Miniforge** (Section A).
2. Create the course environment: `mamba env create -f environment.yml`.
3. Register the Jupyter kernel (one command, Section A.4).
4. Open `notebooks/00_check_installation.ipynb` and **Run All** — every cell should pass.
5. Run the **offline pre-flight** (Section "Confirm The Offline Path") so you know the
   notebooks work even with no internet.

If all five pass, you are ready. If anything fails, see **Common Problems** at the
bottom and/or send us the output of `python scripts/check_environment.py`.

> **Tip when copying commands:** paste only the command itself. Do **not** paste any
> trailing `# explanation` text — some shells (notably zsh on macOS) treat `#` as a
> normal character on a pasted line and will error.

---

## Option A — Recommended: Miniforge

Miniforge is a small, free installer that uses conda-forge by default and includes
`mamba` (a fast environment solver). Do **not** use a base Anaconda install for this
course — it defaults to Anaconda's commercial channel (see Common Problems).

### 1. Install Miniforge

Download the installer for your system from:

<https://conda-forge.org/download/>

**macOS** (Apple Silicon *and* Intel are both supported):

- The download page gives you the correct `Miniforge3-MacOSX-*.sh` file.
- In Terminal, run the installer it downloaded, for example:

  ```bash
  bash ~/Downloads/Miniforge3-MacOSX-arm64.sh
  ```

  (use the `x86_64` file on Intel Macs). Accept the license and, when asked,
  allow it to run `conda init`. **Close and reopen Terminal afterwards.**

**Windows:**

- Run the downloaded `Miniforge3-Windows-x86_64.exe` and accept the defaults.
- Afterwards, use the **"Miniforge Prompt"** from the Start menu for all commands
  below (not the regular Command Prompt).

**Linux:**

  ```bash
  bash ~/Downloads/Miniforge3-Linux-x86_64.sh
  ```

  Allow `conda init`, then open a new terminal.

To confirm it worked, open a fresh terminal and run:

```bash
mamba --version
```

### 2. Create The Course Environment

From the folder that contains this repository (the one with `environment.yml`):

```bash
mamba env create -f environment.yml
```

If `mamba` is not found, `conda env create -f environment.yml` also works.

### 3. Activate The Environment

```bash
mamba activate adriaclimplus-argo
```

### 4. Register The Jupyter Kernel

```bash
python -m ipykernel install --user --name adriaclimplus-argo --display-name "AdriaClimPlus Argo"
```

### 5. Open The Notebooks

**VS Code:** open this folder, open `notebooks/00_check_installation.ipynb`, and in the
top-right kernel picker choose **"AdriaClimPlus Argo"** (or the `adriaclimplus-argo`
environment).

**JupyterLab:**

```bash
jupyter lab
```

Open `notebooks/00_check_installation.ipynb` and select the kernel named
**AdriaClimPlus Argo**.

---

## Option B — Existing conda Installation

Only use this if you already run a recent **Miniforge/Miniconda** (not base Anaconda).
The steps are the same, but make sure conda-forge is your channel — `environment.yml`
already pins `conda-forge` and excludes the `defaults` channel, so you should be fine:

```bash
conda env create -f environment.yml
conda activate adriaclimplus-argo
python -m ipykernel install --user --name adriaclimplus-argo --display-name "AdriaClimPlus Argo"
```

If you see a warning about Anaconda's commercial `defaults` channel, see Common Problems.

---

## Option C — Google Colab Fallback

Use Colab only if a local install is impossible. Open a notebook in Colab and run this
as the first cell (Colab already ships numpy/pandas/xarray/matplotlib, so we install
only the extras):

```python
!pip install -r requirements-colab.txt
```

Cartopy is intentionally not installed on Colab; the notebooks fall back to packaged
coastlines automatically, so maps still render. If you hit a numpy/binary error right
after installing, use **Runtime -> Restart session** and run the cell again.

Note: Colab cannot use the bundled offline data unless you also upload the repository,
so it is an online-only fallback.

---

## Check Your Installation

Run the script:

```bash
python scripts/check_environment.py
```

Or open and **Run All** in:

```text
notebooks/00_check_installation.ipynb
```

The check should:

- import the required libraries and print their versions;
- configure a writable course cache for ArgoPy and plotting;
- create a simple plot;
- load the small offline teaching sample;
- optionally perform a small live ArgoPy request if internet access is available.

A failure on the *optional live request* does **not** mean your install is broken — it
usually just means the data server or your network is slow.

---

## Confirm The Offline Path (Pre-Flight)

This is your wobbly-wifi insurance. The notebooks automatically fall back to bundled
sample data when a live request fails. To prove that path works on purpose, force it:

**macOS / Linux:**

```bash
ADRIACLIMPLUS_FORCE_SAMPLE=1 jupyter lab
```

**Windows (Miniforge Prompt):**

```bat
set ADRIACLIMPLUS_FORCE_SAMPLE=1
jupyter lab
```

Then open `notebooks/01_argopy_first_profiles.ipynb` and **Run All**. You should see a
message like *"Using offline teaching sample…"* and the figures should still render. If
that works, you are guaranteed to be able to follow along even with no internet.

---

## Common Problems

### `mamba` (or `conda`) Is Not Found

You either skipped Miniforge or did not reopen the terminal after install. Open a fresh
terminal (on Windows, the **Miniforge Prompt**). If you only have an old base Anaconda,
install Miniforge as in Option A rather than reusing it.

### Warning About Anaconda's `defaults` / Commercial Channel

If you see a message about `repo.anaconda.com` or Anaconda's Terms of Service, conda is
pulling from the commercial `defaults` channel. This course uses **conda-forge only**
(`environment.yml` lists `conda-forge` and `nodefaults`), so a clean Miniforge install
will not hit it. To clean up a machine that has `defaults` configured globally:

```bash
conda config --remove channels defaults
conda config --add channels conda-forge
conda config --set channel_priority strict
```

### A Pasted Command Errors With Strange "package does not exist" Messages

Your shell treated a trailing `# comment` as part of the command. Copy only the command
text, without any `#` explanation after it. (On zsh you can also run
`setopt interactive_comments` once to allow inline comments.)

### Jupyter Opens With The Wrong Python, Or "Kernel Not Found"

Make sure the environment is active and the kernel is registered:

```bash
conda activate adriaclimplus-argo
python -m ipykernel install --user --name adriaclimplus-argo --display-name "AdriaClimPlus Argo"
```

Then, in VS Code or JupyterLab, explicitly select the **AdriaClimPlus Argo** kernel.

### Map Plots Look Plain / Cartopy Warnings

The notebooks use Cartopy for nice coastlines but fall back to a simple packaged
coastline if Cartopy is unavailable. Plain maps are expected in that case and are not an
error.

### Data Download Is Slow Or Fails

Argo servers, ERDDAP, or your local network can be temporarily slow. Use the bundled
offline sample (see "Confirm The Offline Path"). To force the offline sample for a whole
session, start Jupyter with `ADRIACLIMPLUS_FORCE_SAMPLE=1` as shown above.

### Windows Path Problems

Use the **Miniforge Prompt** (from the Start menu), not the regular Command Prompt.

Clone the repository to a **short, simple path** such as
`C:\Users\yourname\adriaclimplus-argo-hands-on`. Avoid spaces and special characters, and
in particular avoid **OneDrive-synced folders** (e.g. `C:\Users\yourname\OneDrive\...`):
OneDrive can lock or relocate files mid-run and occasionally triggers long-path errors. If
a command fails with a path or permission error, move the folder somewhere simple and retry.

The offline-mode environment variable also uses Windows syntax — `set ADRIACLIMPLUS_FORCE_SAMPLE=1`
(in the Miniforge Prompt), not the `VAR=1 command` form used on macOS/Linux.

---

## For Maintainers — Keep Notebooks Output-Free

Committed notebooks carry no execution outputs, so diffs stay readable. This is
enforced with [`nbstripout`](https://github.com/kynan/nbstripout) (already in
`environment.yml`). Activate it once per clone:

```bash
nbstripout --install
```

After that, Git strips outputs automatically on every commit — you can run and
save notebooks freely, and the committed `.ipynb` files stay clean.

## What To Send If You Need Help

Please send:

- your operating system;
- the command you ran;
- a screenshot or copy of the error message;
- the output of:

```bash
python scripts/check_environment.py
```
