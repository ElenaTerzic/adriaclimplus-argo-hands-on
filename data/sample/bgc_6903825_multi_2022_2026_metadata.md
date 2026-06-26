# BGC-Argo backup: float 6903825 multi-variable ascending profiles

Offline BGC-Argo backup for testing a multi-sensor float selected from the BGC-Argo viewer. The source file was downloaded from the Argo GDAC:

`https://data-argo.ifremer.fr/dac/coriolis/6903825/6903825_Sprof.nc`

The CSV stores tidy, measurement-level ascending (`DIRECTION = A`) profiles for WMO 6903825, pressure approximately 0-1200 dbar, and dates 2022-01-01 through 2026-12-31. Descending profiles were excluded so notebook profile IDs remain unique by WMO-cycle.

Variables use adjusted values and adjusted QC where available, falling back to raw values/QC only where adjusted values or adjusted QC are not usable. The backup retains BGC variable values with QC flags `1`, `2`, `5`, and `8`, while pressure QC remains restricted to `1` and `2`. Notebooks can then choose between strict BGC-variable QC (`1`, `2`) and a viewer-like mode (`1`, `2`, `5`, `8`).

- Variables included: `DOXY`, `CHLA`, `BBP700`, `NITRATE`, `DOWNWELLING_PAR`
- Variable source columns: `DOXY_ADJUSTED`, `CHLA_ADJUSTED`, `BBP700_ADJUSTED`, `NITRATE_ADJUSTED`, and raw `DOWNWELLING_PAR`
- Variable QC source columns: `DOXY_ADJUSTED_QC`, `CHLA_ADJUSTED_QC`, `BBP700_ADJUSTED_QC`, `NITRATE_ADJUSTED_QC`, and raw `DOWNWELLING_PAR_QC`
- Bundled measurement-level rows with viewer-like retained BGC QC: 116,666
- Bundled profiles: 261
- Retained QC counts: `DOXY`: `{'1': 101512, '8': 1799}`; `CHLA`: `{'1': 93441, '2': 1971, '5': 16980, '8': 2426}`; `BBP700`: `{'1': 84979, '8': 1918}`; `NITRATE`: `{'2': 9966, '8': 17}`; `DOWNWELLING_PAR`: `{'2': 94662, '8': 1683}`
- Strict-QC variable coverage (`1`, `2`): `DOXY`: `{'ROWS': 101512, 'PROFILES': 261, 'UPPER_PROFILES_0_150': 261}`; `CHLA`: `{'ROWS': 95412, 'PROFILES': 261, 'UPPER_PROFILES_0_150': 260}`; `BBP700`: `{'ROWS': 84979, 'PROFILES': 197, 'UPPER_PROFILES_0_150': 197}`; `NITRATE`: `{'ROWS': 9966, 'PROFILES': 261, 'UPPER_PROFILES_0_150': 261}`; `DOWNWELLING_PAR`: `{'ROWS': 94662, 'PROFILES': 261, 'UPPER_PROFILES_0_150': 261}`
- Viewer-like variable coverage (`1`, `2`, `5`, `8`): `DOXY`: `{'ROWS': 103311, 'PROFILES': 261, 'UPPER_PROFILES_0_150': 261}`; `CHLA`: `{'ROWS': 114818, 'PROFILES': 261, 'UPPER_PROFILES_0_150': 261}`; `BBP700`: `{'ROWS': 86897, 'PROFILES': 197, 'UPPER_PROFILES_0_150': 197}`; `NITRATE`: `{'ROWS': 9983, 'PROFILES': 261, 'UPPER_PROFILES_0_150': 261}`; `DOWNWELLING_PAR`: `{'ROWS': 96345, 'PROFILES': 261, 'UPPER_PROFILES_0_150': 261}`
- CDOM is present in the source file but is not included in this compact backup.
- Generated for AdriaClimPlus Argo hands-on course backup use.
