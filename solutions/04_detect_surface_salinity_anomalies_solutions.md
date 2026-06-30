# 04 — Detect Near-Surface Salinity Anomalies — Solution Key

Reference numbers are from the bundled strict-QC backup for WMO `6903822`
(259 profiles, 2022–2025). Run the notebook top to bottom first; the snippets
below assume `profiles`, `anomalies`, `events`, `THRESHOLD`,
`surface_salinity_anomalies`, `SURFACE_RANGE`, and `REFERENCE_RANGE` are in
scope.

---

## Interpretation Check

**1. Which profiles are candidate events under the starting rule?**
At `THRESHOLD = 0.15`, **30 of 259** profiles exceed the surface-minus-reference
salinity threshold. They are the red bars in §4 and cluster in the warm,
evaporative summer–autumn months — the same surface-saline-lake season seen in
notebooks 02 and 08. The strongest candidate reaches a surface-minus-reference
anomaly of about **+0.74**.

**2. Do candidates visibly differ from comparison profiles?**
Yes. In the §5 profile comparison, the candidate has a distinctly saltier
0–10 dbar layer than its 20–50 dbar reference, while the comparison profile is
nearly uniform or slightly fresher at the surface. The salinity offset is
visible to the eye, not just in the table — which is the point of always
returning to profile shape.

**3. 🚀 Is the event count stable across the §6 sensitivity test?**
Yes. Across the nine surface×reference combinations the candidate count stays in
the **15–41** range and never collapses to zero (see the §6 grid below). The
events are a real feature of the data, not an artefact of one specific layer
choice. Counts rise with a `50–100 dbar` reference (deeper, fresher reference =
larger contrast) and fall with the deepest `100–150 dbar` reference.

**4. What would make the definition more physically defensible?**
Anchoring the layers to the mixed-layer depth rather than fixed pressures;
requiring a minimum number of valid points in each layer; adding a density
(`sigma0`) and temperature check so we distinguish a genuine salinity feature
from a warm buoyant cap; and requiring temporal persistence across adjacent
cycles rather than accepting a single profile.

---

## Student Task

### ✅ Core

**1. Vary `THRESHOLD` and note how the candidate count changes.**

```python
col = "SURFACE_MINUS_REFERENCE_PSAL"
for t in [0.10, 0.15, 0.20, 0.30]:
    n = int((anomalies[col] >= t).sum())
    print(f"THRESHOLD {t:.2f}: {n} candidates of {len(anomalies)}")
```

Expected (bundled backup):

| THRESHOLD | candidates |
|-----------|-----------|
| 0.10 | 52 |
| 0.15 | 30 |
| 0.20 | 24 |
| 0.30 | 19 |

The count falls as the threshold tightens, but **does not drop to zero even at
0.30** — the strongest events (up to +0.74) are well above any reasonable
threshold. The choice of threshold trades sensitivity for confidence; it does
not create or destroy the phenomenon.

**2. Compare one candidate event and one non-event from the same float.**
This is exactly the §5 figure: it already picks the strongest candidate
(`event_rows.iloc[0]`) and a below-threshold profile (`non_event_rows.iloc[-1]`)
from the same float and overlays their `PSAL`/`TEMP` profiles with the surface
and reference layers shaded. To pick a specific pair instead:

```python
event_profile = select_profile(profiles, 6903822, 120)   # any candidate cycle
non_event_profile = select_profile(profiles, 6903822, 60) # any below-threshold cycle
```

**3. One figure + a paragraph on robustness.**
Model paragraph: *"At the starting threshold of 0.15 the detector flags 30 of
259 profiles as near-surface salinity events, concentrated in summer and autumn.
The events survive every reasonable change of layer definition (15–41 events
across nine combinations) and every threshold up to 0.30, so the result is
robust to methodological choices rather than an artefact of one rule. The
remaining open question is mechanism: the salty surface is real, but a density
check (stretch §7) shows it is also the *lightest* surface layer, so this is a
warm buoyant cap, not a dense one."*

### 🚀 Stretch

**4. Repeat the §6 sensitivity table and judge survival.**

```python
# Already computed as `sensitivity` in §6; the event-count grid:
sensitivity.pivot(index="SURFACE_RANGE", columns="REFERENCE_RANGE", values="N_EVENTS")
```

Expected N_EVENTS at `THRESHOLD = 0.15`:

| surface \ reference | 20–50 | 50–100 | 100–150 |
|---------------------|------:|-------:|--------:|
| 0–10 | 30 | 41 | 20 |
| 0–20 | 27 | 39 | 15 |
| 5–20 | 27 | 39 | 15 |

The events clearly survive: every cell is well above zero, and the count is
stable to within roughly a factor of two. The deeper `100–150 dbar` reference
gives the lowest counts because by that depth the reference layer is sometimes
inside the same saline structure, shrinking the contrast.

**5. Compare timing with notebook 03 oxygen patterns.**
The salinity candidates fall in the warm season, which coincides with the
seasonal surface-oxygen drawdown seen for the same float in notebook 03 (warmer
water holds less O₂, and a stratified buoyant cap limits ventilation). This is
the bridge into notebook 05, where ΔS is compared directly against surface
oxygen and ΔO₂ — but note the timing correlation alone does not prove a
mechanism.
