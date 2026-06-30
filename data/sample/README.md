# Sample Data

Place small pre-downloaded files here for classroom use.

The current `core_argo_teaching_sample.csv` and `bgc_argo_teaching_sample.csv` files are synthetic teaching fallbacks with Argo-like columns. They exist to keep the first notebooks runnable without internet access.

The file `bgc_6903822_doxy_2022_2025.csv` is a real strict-QC BGC-Argo backup for WMO 6903822 dissolved oxygen, used by notebook `03_bgc_argo_intro.ipynb` when live ArgoPy access fails. See `bgc_6903822_doxy_2022_2025_metadata.md` for provenance and processing notes.

The file `core_6903822_2022_2025.csv` is the matching strict-QC temperature/salinity backup for the same WMO and period, used by notebook `04_detect_surface_salinity_anomalies.ipynb`. See `core_6903822_2022_2025_metadata.md` for provenance and processing notes.

The file `bgc_6903825_multi_2022_2026.csv` is a real QC-retaining multi-sensor BGC-Argo backup for WMO 6903825, including `DOXY`, `CHLA`, `BBP700`, `NITRATE`, and `DOWNWELLING_PAR`. It preserves BGC-variable QC flags `1`, `2`, `5`, and `8`, so notebooks can compare strict and viewer-like filtering. It supports the optional website-to-notebook exploration in notebook `03_bgc_argo_intro.ipynb` and the BGC stretch (§8) of the capstone notebook `07_surface_saline_lakes.ipynb`. See `bgc_6903825_multi_2022_2026_metadata.md` for provenance and processing notes.

The file `core_6903825_2022_2026.csv` is the matching strict-QC temperature/salinity backup for WMO 6903825, used by the capstone notebook `07_surface_saline_lakes.ipynb` (§8) to run the SSL detector on the multi-sensor float. See `core_6903825_2022_2026_metadata.md` for provenance and processing notes.

Suggested samples:

- one core Argo float or regional subset;
- one BGC-Argo float with at least one useful variable such as `CHLA`, `BBP700`, `DOXY`, `NITRATE`, `PH_IN_SITU_TOTAL`, or `DOWNWELLING_PAR`;
- one compact event-case file used by the instructor if live downloads fail.

Do not add large raw NetCDF collections to GitHub.
