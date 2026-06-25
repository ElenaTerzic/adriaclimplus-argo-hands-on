# BGC-Argo backup: float 6903825 multi-variable ascending profiles

Offline BGC-Argo backup for testing a multi-sensor float selected from the BGC-Argo viewer. The source file was downloaded from the Argo GDAC:

`https://data-argo.ifremer.fr/dac/coriolis/6903825/6903825_Sprof.nc`

The CSV stores tidy, measurement-level ascending (`DIRECTION = A`) profiles for WMO 6903825, pressure 0-1200 dbar, and dates 2022-01-01 through 2026-12-31. Descending profiles were excluded so notebook profile IDs remain unique by WMO-cycle.

Variables use adjusted values and adjusted QC where available, falling back to raw values/QC only where adjusted values or adjusted QC are not provided. Values are retained only when their own QC flag is 1 or 2, and pressure QC is also 1 or 2. Rows with no strict-QC retained variable were dropped.

- Variables included: ['DOXY', 'CHLA', 'BBP700', 'NITRATE', 'DOWNWELLING_PAR']
- Variable QC source columns: {'DOXY': 'DOXY_ADJUSTED_QC', 'CHLA': 'CHLA_ADJUSTED_QC', 'BBP700': 'BBP700_ADJUSTED_QC', 'NITRATE': 'NITRATE_ADJUSTED_QC', 'DOWNWELLING_PAR': 'DOWNWELLING_PAR_QC'}
- Raw QC counts before strict filtering: {'DOXY': {'1': 102807, '3': 1793, '4': 220, '8': 1799}, 'CHLA': {'1': 93441, '2': 4586, '5': 17121, '8': 2429}, 'BBP700': {'1': 87719, '3': 27639, '4': 298, '8': 1921}, 'NITRATE': {'2': 10089, '3': 5, '4': 51, '8': 17}, 'DOWNWELLING_PAR': {'2': 95137, '8': 1685}}
- Bundled strict-QC measurement-level rows: 115,878
- Bundled strict-QC profiles: 261
- Strict-QC variable coverage: {'DOXY': {'ROWS': 101116, 'PROFILES': 261, 'UPPER_PROFILES_0_150': 261}, 'CHLA': {'ROWS': 95412, 'PROFILES': 261, 'UPPER_PROFILES_0_150': 260}, 'BBP700': {'ROWS': 84870, 'PROFILES': 197, 'UPPER_PROFILES_0_150': 197}, 'NITRATE': {'ROWS': 9966, 'PROFILES': 261, 'UPPER_PROFILES_0_150': 261}, 'DOWNWELLING_PAR': {'ROWS': 94277, 'PROFILES': 261, 'UPPER_PROFILES_0_150': 261}}
- CDOM is present in the source file but has no strict-QC usable rows, so it is not included in this backup.
- Generated for AdriaClimPlus Argo hands-on course backup use.
