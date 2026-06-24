# Data Directory

This directory is for small, curated datasets used during the hands-on.

Recommended layout:

```text
data/
├── sample/      # small files that can be kept in GitHub
├── raw/         # downloaded source data, ignored by Git
├── interim/     # intermediate files, ignored by Git
└── processed/   # derived files, ignored by Git
```

## GitHub Data Policy

Keep only small sample files in GitHub. Larger Argo, BGC-Argo, CMEMS, or model output files should be hosted externally, for example on Zenodo, OSF, institutional storage, or a shared drive.

The repository includes tiny Argo-like teaching samples in `data/sample/`. They are not official Argo observations and should not be used as scientific evidence. The WMO-specific file `data/sample/bgc_6903822_doxy_2022_2025.csv` is a real BGC-Argo backup prepared for the oxygen notebook; see its metadata file before reusing it.

Before the school, prepare at least one offline real-data sample so the notebooks can run even if live data access is slow.
