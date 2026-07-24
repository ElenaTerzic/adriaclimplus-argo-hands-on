# AdriaClimPlus Argo Hands-On

Course material for a 2.5-day hands-on summer school module on using ArgoPy, Argo, and BGC-Argo data to investigate near-surface salinity anomalies and possible biogeochemical responses in the Adriatic and Mediterranean Sea.

## Working Theme

**From Float to Finding: Using ArgoPy and BGC-Argo to Detect Near-Surface Salinity and Biogeochemical Anomalies**

The module is designed as a mini research workflow. Students begin with core Argo data access, quality control, and standard visualizations, then learn how BGC-Argo coverage differs before moving toward event detection, profile interpretation, and a short group presentation built around a defensible scientific claim.

## Learning Goals

By the end of the hands-on, students should be able to:

- install and test a reproducible Python environment for Argo analysis;
- use ArgoPy to find and download Argo profile data;
- distinguish core Argo and BGC-Argo variables, including basic quality-control flags;
- plot float trajectories, vertical profiles, T-S diagrams, and time-pressure sections;
- inspect BGC-Argo oxygen profiles and variable-specific coverage;
- define a near-surface salinity anomaly using transparent criteria;
- compare physical anomalies with BGC-Argo oxygen (`DOXY` and ΔO₂) as the core link, with chlorophyll as optional supporting context and nitrate, backscatter, and PAR as exploratory stretch variables;
- present a short analysis with uncertainties and limitations.

## Suggested Schedule

### Day 1 - Core Argo And Physical Context

- Introduction to Argo, BGC-Argo, and the summer school research question.
- Install check and first ArgoPy fetch.
- Core Argo quality control, profile structure, trajectory maps, and T/S profile plotting.
- Time-pressure sections and T-S diagrams for physical context.
- BGC-Argo introduction: variables, oxygen profiles, sparse coverage, and variable-specific QC.

### Day 2 - BGC-Argo And Mini-Project Sprint

- BGC-Argo variables and interpretation.
- Candidate near-surface salinity anomaly detection.
- Comparing salinity anomalies with BGC oxygen structure where coverage allows.
- Group work: event definition, figures, uncertainty checks.
- Short work-in-progress updates.

### Day 3 - Synthesis Half-Day

- Final analysis and figure polishing.
- Group presentations.
- Discussion: robust evidence, limitations, and next research steps.

## Repository Structure

```text
.
├── README.md
├── INSTALL.md
├── CONCEPTS.md
├── RECAP.md            # short wrap-up of what the course found (read at the end)
├── environment.yml
├── requirements-colab.txt
├── notebooks/
│   ├── 00_check_installation.ipynb
│   ├── 00b_pandas_refresher.ipynb
│   ├── 01_argopy_first_profiles.ipynb
│   ├── 02_visualizing_core_argo.ipynb
│   ├── 03_detect_surface_salinity_anomalies.ipynb
│   ├── 04_bgc_argo_intro.ipynb
│   ├── 05_link_salinity_and_bgc.ipynb
│   ├── 06_surface_saline_lakes.ipynb
│   ├── 07_group_project_template.ipynb
│   └── fetch_your_own_data.ipynb   # recipe: fetch T/S/O2 for your own float or region
├── data/
│   └── README.md
├── figures/
├── slides/
├── scripts/
│   └── check_environment.py
└── solutions/
```

## Quick Start

Install Miniforge or Mambaforge, then run:

```bash
mamba env create -f environment.yml
mamba activate adriaclimplus-argo
python -m ipykernel install --user --name adriaclimplus-argo --display-name "AdriaClimPlus Argo"
jupyter lab
```

Then open:

```text
notebooks/00_check_installation.ipynb
```

Full installation instructions are in [INSTALL.md](INSTALL.md).

## Instructor Notes

- Keep a small offline sample dataset in `data/sample/` before the school.
- Keep larger NetCDF/Zarr files outside GitHub, for example on Zenodo, OSF, institutional storage, or a shared drive.
- Use `solutions/` for instructor-only versions until you are ready to publish.
- Before the school, tag a stable release such as `v2026-summer-school`.
