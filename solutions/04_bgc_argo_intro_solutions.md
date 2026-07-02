# 04 — BGC-Argo Intro — Solution Key

Snippets assume the notebook ran top to bottom: `bgc_raw`, `filter_bgc_variable`,
`BGC_STRICT_QC_FLAGS`, `BGC_VIEWER_GREEN_QC_FLAGS`, `PROFILE_VARIABLE` (`"DOXY"`),
`TARGET_FLOAT` (`6903822`) are in scope. Several sub-tasks are web-viewer
inspection with no fixed answer — model responses given.

---

## Interpretation Check

**Does the viewer show more points than the QC-filtered notebook? Which flags
explain the difference?**
Yes — the BGC-Argo map viewer groups flags `1, 2, 5, 8` as "green/acceptable",
while a strict notebook filter keeps only `1, 2`. The extra points are flags `5`
(value changed by adjustment) and `8` (estimated/interpolated). For
**adjusted** variables this matters a lot (see chlorophyll below); for a clean
real-time variable it may make no difference.

**Which BGC variables are available for the multi-sensor float `6903825`, and which is best covered?**
`6903825` carries DOXY, CHLA, BBP700, NITRATE, and PAR. DOXY and CHLA are the
best covered (most profiles, several levels each); NITRATE and BBP700 are
patchier, and PAR is daylight-limited.

**Which cycles look like real profiles?**
Cycles with many vertical levels and a wide pressure span under strict QC — use
the §2/§3 coverage tools to spot them.

**Oxygen-only (`6903822`) vs multi-sensor (`6903825`) — scientifically and logistically?**
Scientifically, one variable (oxygen) can flag a feature but can't separate
production from ventilation; several variables let you cross-check biology (Chl,
nitrate, particles). Logistically, more sensors mean more calibration and QC,
more power draw, and often a shorter mission — richer data, harder to sustain.

---

## Student Task

### ✅ Core

**1–2. BGC-Argo viewer inspection.**
Open-web task (https://maps.biogeochemical-argo.com/bgcargo/). Model record per
float: WMO, region, sensor list, latest cycle/date, and a yes/no on whether the
profile panels look dense enough for a classroom plot. No fixed answer — this
builds the habit of checking provenance before plotting.

**3. Compare raw, strict-QC, and viewer-like QC counts (as in §2).**

```python
strict = filter_bgc_variable(bgc_raw, PROFILE_VARIABLE, good_flags=BGC_STRICT_QC_FLAGS)
viewer = filter_bgc_variable(bgc_raw, PROFILE_VARIABLE, good_flags=BGC_VIEWER_GREEN_QC_FLAGS)
print(f"raw={len(bgc_raw):,}  strict={len(strict):,}  viewer={len(viewer):,}")
```

Expected for `6903822` **DOXY** (bundled backup): **raw = strict = viewer =
32,534**. For this oxygen float the data are clean (all good values already flag
`1`/`2`), so adding `5`/`8` changes nothing. The teaching point lands harder on
the multi-sensor float: `6903825` **CHLA** gives strict = **95,412** vs viewer =
**114,818** — chlorophyll is delivered adjusted, so ~19k good points carry flag
`5`/`8` and a strict filter throws them away. (The multi-sensor float 6903825 in §7–8 shows the same effect for chlorophyll.)

**4. Describe one strong-coverage oxygen cycle in words.**
Pick a cycle with many strict-QC levels from surface to depth and describe its
oxygen *shape*: typically high near the surface (in equilibrium with the
atmosphere), a subsurface structure tied to the pycnocline, and a deeper
minimum/recovery. Keep it descriptive — mechanism comes later.

### 🚀 Stretch

**5. Swap in another multi-sensor WMO.**

```python
MULTI_SENSOR_FLOAT = 6903825                      # worked example
MULTI_SENSOR_VARIABLES = ["DOXY", "CHLA", "BBP700", "NITRATE", "DOWNWELLING_PAR"]
# pick another multi-sensor WMO from the viewer and update both lines, then rerun §7–8
```

**6. Use the layer-time-series / seasonal-profile / multi-variable Hovmöller to
decide which variables are usable.**
Model answer: a variable is "usable" for a real comparison if it has continuous
strict-QC coverage across enough cycles and depths — for `6903825` that's
typically DOXY and CHLA, with NITRATE and BBP700 patchier. Judge by coverage,
not by whether a single profile happens to look nice.
