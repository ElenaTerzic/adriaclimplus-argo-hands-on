# 02 — Visualizing Core Argo — Solution Key

This notebook is mostly about *reading* plots, so most answers are written, not
numeric. Snippets assume `profiles`, `TARGET_FLOAT`, `REGIONAL_BOX`,
`HOVMOLLER_PRES_MAX`, `select_profile`, and `profile_curtain` are in scope. The
single-float example is WMO `6903822` (259 profiles, 2022–2025 backup).

---

## Interpretation Check

**Where did the float sample, and over what years?**
WMO `6903822` sampled the Adriatic/Ionian region across roughly 2022–2025 (read
the exact span off the trajectory-map colour bar and the profile dates).

**Which plot best shows vertical structure?**
The individual profile plots (variable vs pressure) — they show the shape of the
water column at one time.

**Which plot best shows temporal evolution?**
The Hovmöller / curtain section (time on x, pressure on y, colour = variable):
it shows how the vertical structure changes cycle to cycle.

**Do the data look dense enough for event detection?**
Yes for this float — a multi-year record with regular cycles and good vertical
sampling in the upper 200 dbar is enough to define and test a near-surface event
rule (which is exactly what notebook 04 does). Sparse or gappy floats would not
be.

---

## Student Task

### ✅ Core

**1. Set `TARGET_FLOAT = None` and rerun the regional example.**

```python
TARGET_FLOAT = None          # switch from single-float to regional load
REGIONAL_BOX = [12, 22, 34, 46, 0, 500, "2020-01-01", "2020-12-31"]
# rerun the load cell; it now calls load_core_profiles_with_fallback(REGIONAL_BOX, ...)
```

**2. Compare the single-float and regional trajectory plots.**
Model answer: the single-float map is one continuous drift track (one platform,
many cycles in time order); the regional map is a scatter of *many* floats over
the box, denser in space but each with fewer cycles. The single float is better
for a clean time series; the regional view is better for spatial coverage.

**3. Identify one cycle that looks vertically well sampled.**

```python
counts = (profiles.groupby(["PLATFORM_NUMBER", "CYCLE_NUMBER"])["PRES"]
                  .agg(["count", "min", "max"])
                  .sort_values("count", ascending=False))
counts.head()        # top rows = most levels; large (max-min) = good pressure span
```

A "well sampled" cycle has many levels *and* a wide pressure span (surface to a
few hundred dbar), so the profile plot is a smooth curve rather than a few
scattered points.

### 🚀 Stretch

**4. Describe one seasonal/vertical feature from the Hovmöller (§6) — without
"anomaly".**
Model answer: the upper layer warms and freshens (or salinifies) seasonally
while the deeper layer stays comparatively steady — a clear annual cycle in the
top ~50 dbar. Describe *what changes and when*, staying descriptive (warmer,
saltier, shallower mixed layer) rather than labelling anything an anomaly yet.

**5. T–S diagram (§7): water masses across the `sigma0` contours.**
Model answer: read the *cloud* of points (colour = pressure), not individual
profiles. Points on lighter (lower `sigma0`) contours are warm, buoyant surface
water; points on denser (higher `sigma0`) contours are cold and/or salty deep or
winter water. Describing the span of contours the data cover is the bridge to
the dense-water discussion below.

**6. Raise `HOVMOLLER_PRES_MAX` to see structure below 200 dbar.**

```python
HOVMOLLER_PRES_MAX = 1300     # e.g. for the Southern Adriatic Pit
# rerun §6; the curtain now extends to the deep basin
```

Below ~200 dbar the seasonal signal disappears and the deep water is nearly
uniform in T/S, except in convection years.

**7. Southern Adriatic Pit: find the deep dense-water and winter-water
signatures.**
Model answer: in the T–S diagram the **deep dense water** appears as a tight
cluster of cold, high-`sigma0` points near the bottom of the basin; the
**winter mixed water** shows as a low-temperature, low-to-moderate-salinity
cluster formed during convective winters (e.g. strong open-ocean convection
events). Both form in winter; the dense water is the product that ventilates the
deep basin. Tie the timing back to the trajectory dates.
