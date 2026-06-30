# 06 — Multivariable BGC Context — Solution Key

Snippets assume the notebook ran top to bottom: `oxygen_context` (with `AOU`,
`O2_SATURATION`), `core`, `filtered_by_variable`, `select_profile`,
`SELECTED_CYCLE` (`200`), `TARGET_FLOAT` (`6903825`), `chl_features`, and the
section helpers are in scope. This notebook is per-cycle inspection, so answers
are mostly written; the code shows how to find the cycles to compare. The
notebook is split into a **focused path (§1–4)** and an **optional deeper tail
(§5–7)** — this key follows the same split.

---

## Interpretation Check

### After the focused path (§1–4)

**1. Which variables have enough strict-QC coverage for a real comparison?**
Read it off the §2 coverage table/bars. For `6903825`, typically **DOXY and
CHLA** are well covered; **NITRATE and BBP700** are patchier (nitrate especially
is sampled coarsely — few levels per profile); PAR is daylight-limited. Judge
from coverage, not from one nice-looking profile.

**2. Is surface oxygen supersaturated, undersaturated, or near equilibrium?**
Use the §3 saturation/AOU columns for the selected profile: `O2_SATURATION > 100 %`
(equivalently negative `AOU`) is supersaturated — common at a productive surface;
`< 100 %` (positive AOU) is undersaturated. The point of §3 is that this answer
is *not* visible in raw `DOXY` alone, because solubility changes with T/S.

### After the deeper sections (§5–7)

**3. Surface, subsurface, or deep chlorophyll maximum?**
A **subsurface chlorophyll maximum** (SCM) sits at the base of the mixed layer
where light and nutrients overlap — common in stratified summer. A surface max
suggests a well-mixed, nutrient-replete period; a deep max is unusual and worth
a QC check.

**4. Is oxygen near the Chl max supersaturated, undersaturated, or at
equilibrium?**
Near an active SCM you often see **supersaturation** (negative AOU) from
photosynthesis. Equilibrium/undersaturation suggests respiration dominates or
the feature is not biologically active.

**5. Does nitrate near the Chl max support a biological interpretation?**
A **nitrate drawdown** (low nitrate) co-located with the Chl max supports
production. Flat or high nitrate complicates it.

**6. Does BBP suggest a particle signal near high Chl?**
Elevated **BBP700** near the Chl max indicates particles/biomass, reinforcing a
biological reading. BBP without Chl can be detrital or mineral particles.

**7. What more would you need to claim production/respiration/ventilation?**
Repeat profiles over time, mixed-layer/density context, and ideally rate
measurements. One profile shows a *state*, not a *process*.

---

## Student Task

### Focused path (§1–4)

**1. Change `SELECTED_CYCLE` to another good-Chl cycle and rerun the profile.**

```python
# find cycles with strong near-surface chlorophyll coverage:
chl_cov = (filtered_by_variable["CHLA"].dropna(subset=["CHLA"])
           .groupby("CYCLE_NUMBER")["CHLA"].count().sort_values(ascending=False))
chl_cov.head(10)
SELECTED_CYCLE = int(chl_cov.index[0])   # then rerun the §4 profile-plot cell
```

**2. Which variables have enough strict-QC data for a real comparison?**

```python
coverage[["VARIABLE", "VALID_ROWS", "PROFILES", "MEDIAN_LEVELS_PER_PROFILE"]]
```

Model answer: DOXY and CHLA pass (many profiles, several levels each); NITRATE
and BBP700 are usable only as coarse context (nitrate has few levels per
profile); PAR is daylight-limited. Coverage, not a single profile, decides
usability.

**3. Is the selected profile's surface supersaturated or undersaturated?**

```python
prof = select_profile(oxygen_context, str(TARGET_FLOAT), SELECTED_CYCLE)
surf = prof.loc[prof["PRES"].between(0, 10), ["O2_SATURATION", "AOU"]].median()
print(surf)   # O2_SATURATION > 100 (AOU < 0) -> supersaturated
```

Model answer: report the sign. Supersaturation (saturation > 100 %, AOU < 0) at
the surface is consistent with photosynthetic production and/or recent warming;
undersaturation points to respiration or mixing of low-oxygen water. The key
skill is that saturation/AOU — not raw DOXY — gives this answer.

### Go deeper (optional, §5–7)

**4. Identify one shallow-Chl-max and one deep-Chl-max period (§5/§6).**

```python
chl_features.sort_values("CHLA_MAX_PRES")[["CYCLE_NUMBER", "TIME", "CHLA_MAX_0_150", "CHLA_MAX_PRES"]]
# shallowest at the top, deepest at the bottom
```

Expect shallow Chl maxima in well-mixed periods and deeper ones (SCM) during
summer stratification.

**5. Compare AOU near the Chl maximum for those periods (§6).**

```python
chl_features[["CYCLE_NUMBER", "CHLA_MAX_PRES", "AOU_NEAR_CHLA_MAX", "O2_SATURATION_NEAR_CHLA_MAX"]] \
    .sort_values("CHLA_MAX_PRES")
```

Model finding: AOU near the Chl max tends to be **lower / more negative** when
the maximum is shallow and biologically active (net oxygen production), and
closer to zero or positive when it is deeper and respiration/remineralisation
competes.

**6. Do nitrate and BBP strengthen or weaken a biological interpretation (§7)?**
Strengthen when a Chl max coincides with nitrate drawdown *and* elevated BBP;
weaken when Chl is high but nitrate is unchanged or BBP is flat (possible
sensor/QC artefact or non-biological particles).

**7. Cautious two-sentence conclusion (one data, one uncertainty).**
Model: *"During the stratified period, float 6903825 shows a subsurface
chlorophyll maximum with negative AOU and a local nitrate drawdown, consistent
with active production. However, a single set of profiles cannot separate
production from accumulation or rule out sensor adjustment effects, so repeat
sampling and density context would be needed before claiming a rate."*
