# 06 — Surface Saline Lakes Capstone — Solution Key

Snippets assume the notebook ran top to bottom: `detect_ssl`, `ssl_table`
(one row per cycle with `IS_SSL`), `merged` (oxygen), the complexity constants
(`SSL_COMPLEXITY = 0.02`, …), and `MULTI_FLOAT` (`6903825`) are in scope.
Numbers are for WMO `6903822` (259 profiles) on the bundled backup.

---

## Interpretation Check

**1. In which season do SSLs occur? Does it match notebooks 02/03?**
**Summer–autumn.** At the default complexity (0.02), 83 of 89 SSLs fall in JJA
(42) and SON (41); only 4 in DJF and 2 in MAM. This matches the warm,
evaporative, stratified picture from notebooks 02 and 04 — SSLs are a
summer-cap phenomenon.

**2. How deep is a typical SSL base (`z_SG`)?**
**Shallow — median ≈ 28 dbar.** The saline cap is a thin near-surface feature,
well within the upper 50 dbar, consistent with the ≤ 200 dbar search limit
rarely binding.

**3. Do SSL caps have lower surface O₂ / more negative ΔO₂?**
**Yes, clearly.** Surface O₂ (0–10 dbar) median is **207.6 µmol kg⁻¹ inside SSLs
vs 227.1 outside**; ΔO₂ (surface − reference) is **−35.8 inside vs −1.2
outside**. The salty cap is both lower-oxygen at the surface and sits over
relatively oxygen-rich subsurface water. *(Caveat: these pool all seasons; since
SSLs are summer-only and summer O₂ is naturally lower, part of the surface-O₂ gap
is the seasonal cycle. ΔO₂, differenced within each profile, is the more robust
of the two measures.)*

**4. How much does the count change between complexity 0.02 and 0.10? Which
season is most affected?**
The count rises **89 → 99 → 100** as complexity relaxes from 0.02 → 0.05 → 0.10,
then saturates. The added detections are almost all in **summer/autumn** (JJA
42→47, SON 41→47); DJF/MAM stay at 4/2. So loosening the complexity gate admits
a few more borderline *summer* caps but does not change the seasonality.

**5. Why is a pooled SSL-vs-non-SSL oxygen boxplot hard to interpret, and what is fairer?**
Because SSLs occur only in summer, while the non-SSL group is dominated by winter
profiles that are naturally higher in oxygen (winter mixing) — so a pooled boxplot
conflates the SSL effect with the seasonal cycle. A fairer comparison restricts to
a single season (e.g. summer-only), or uses ΔO₂ (differenced within each profile)
rather than raw surface oxygen.

---

## Student Task

### ✅ Core

**1. Run the detector on `6903822` and report counts/seasons.**

```python
n_ssl = int(ssl_table["IS_SSL"].sum())
print(f"{n_ssl} SSLs of {len(ssl_table)} profiles")        # -> 89 of 259
ssl_table.loc[ssl_table["IS_SSL"], "SEASON"].value_counts()  # JJA 42, SON 41, DJF 4, MAM 2
```

**89 of 259 profiles** are SSLs, **93 % in summer–autumn**.

**2. Inspect one detected profile (§5) and explain each gate.**
Pick any `IS_SSL` cycle and walk the four gates: (a) **gradient base** — there
are ≥ 2 points with dS/dz ≤ −0.01 in the upper 200 dbar (salinity drops with
depth below the cap); (b) **z_SG** — the strongest-negative-gradient depth is
shallow (~28 dbar) and ≤ 200 dbar; (c) **surface contrast** — the 0–10 dbar
salinity exceeds the salinity at the base by > 0.05; (d) **complexity** — above
the base there is no positive gradient ≥ 0.02, so the cap is a clean single
feature, not a noisy staircase.

**3. Compare oxygen inside vs outside SSLs (§6) and write one careful sentence.**
Model: *"On float 6903822, profiles flagged as surface saline lakes have lower
surface oxygen (median 208 vs 227 µmol kg⁻¹) and a much more negative
surface-minus-reference oxygen difference (−36 vs −1), consistent with a warm,
stratified cap that suppresses ventilation — though the data do not by
themselves establish the mechanism."*

### 🚀 Stretch

**4. Change the complexity threshold (§7) and describe the response.**

```python
for cx in (0.02, 0.05, 0.10):
    n = sum(detect_ssl(prof, complexity=cx) is not None
            for _, prof in core.groupby(["PLATFORM_NUMBER", "CYCLE_NUMBER"]))
    print(f"complexity {cx}: {n} SSLs")
```

Expected: **89 / 99 / 100**. The count climbs then saturates; the new detections
are summer/autumn caps with slightly noisier structure above the base.
Seasonality is unchanged — the result is robust to the complexity choice.

**5. Run on the Southern Adriatic Pit region and compare.**
Set a `REGIONAL_BOX` and load it as in notebook 02, then apply `detect_ssl`
per profile. Model expectation: SSLs still concentrate in summer–autumn but
occurrence varies with how much of the region is the deep, salinifying pit
versus fresher shelf water — the regional run shows the feature is not unique to
one float.

**6. Restrict the oxygen comparison to summer profiles only.**
Filter both groups to summer (JJA, or summer–autumn) before comparing surface O₂
and ΔO₂ inside vs outside SSLs. If the contrast largely *survives* within-season,
that is stronger evidence the cap itself matters; if it mostly *disappears*, the
pooled result was mostly the seasonal cycle. Either way, report it cautiously —
one float, one region.
