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

The repository includes `data/sample/core_argo_teaching_sample.csv`, a tiny Argo-like teaching sample. It is not an official Argo observation and should not be used as scientific evidence.

Before the school, prepare at least one offline real-data sample so the notebooks can run even if live data access is slow.
