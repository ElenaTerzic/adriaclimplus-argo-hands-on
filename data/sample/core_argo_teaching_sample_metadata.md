# Core Argo Teaching Sample

`core_argo_teaching_sample.csv` is a small, curated subset of **real** core Argo
profiles. It is the offline fallback for the regional notebooks (`00` and `01`), so they
stay runnable when a live ArgoPy request fails because of network, server, or
installation issues.

## Contents

- 30 profiles from 9 Argo floats in the Adriatic-Ionian region, calendar year 2020.
- Columns: `PLATFORM_NUMBER`, `CYCLE_NUMBER`, `TIME`, `LATITUDE`, `LONGITUDE`, `PRES`,
  `TEMP`, `PSAL`, and the matching `PRES_QC`, `TEMP_QC`, `PSAL_QC` flags.
- Pressure range 0-500 dbar; only good / probably-good QC (flags `1`, `2`) retained.

## Provenance

Fetched with ArgoPy for the box `[12, 20, 38, 46, 0-500 dbar, 2020]`, filtered to
good/probably-good QC and to the Adriatic-Ionian teaching mask, then subsampled to a
spread of floats and dates. It is a teaching subset, **not** a complete or official Argo
product, and should not be cited or used as scientific evidence.

To regenerate or extend it, re-run the regional ArgoPy fetch and re-apply the QC and
geographic filters from `scripts/course_helpers.py`.
