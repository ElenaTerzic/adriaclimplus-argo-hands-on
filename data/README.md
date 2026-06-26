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

The repository includes small offline teaching samples in `data/sample/`. `core_argo_teaching_sample.csv` is a curated subset of real core Argo profiles (9 Adriatic-Ionian floats, 2020); `bgc_argo_teaching_sample.csv` remains a tiny synthetic placeholder. None of the samples should be cited or used as scientific evidence. The WMO-specific files `data/sample/bgc_6903822_doxy_2022_2025.csv`, `data/sample/core_6903822_2022_2025.csv`, and `data/sample/bgc_6903825_multi_2022_2026.csv` are real Argo backups prepared for the oxygen, salinity, and optional multi-sensor BGC notebook exercises; see their metadata files before reusing them.

These samples, together with the real WMO-specific backups, let every notebook run offline. To force the offline path for testing, set `ADRIACLIMPLUS_FORCE_SAMPLE=1` (see INSTALL.md).
