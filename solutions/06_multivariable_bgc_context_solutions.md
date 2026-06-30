# 06 — Multivariable BGC Context — Solution Key

Snippets assume the notebook ran top to bottom: `oxygen_context` (with `AOU`,
`O2_SATURATION`), `core`, `select_profile`, `SELECTED_CYCLE` (`200`),
`TARGET_FLOAT` (`6903825`), `feature_plot`, and the section-plot helpers are in
scope. This notebook is per-cycle inspection, so answers are mostly written; the
code shows how to find the cycles to compare.

---

## Interpretation Check

**1. Which variables have enough strict-QC coverage for a real comparison?**
For `6903825`, typically **DOXY and CHLA** are well covered; **NITRATE and
BBP700** are patchier; PAR is daylight-limited. Judge from the coverage/section
plots, not a single nice-looking profile.

**2. Surface, subsurface, or deep chlorophyll maximum?**
Read it off the profile: a **subsurface chlorophyll maximum** (SCM) sits at the
base of the mixed layer where light and nutrients overlap — common in
stratified summer. A surface maximum suggests a well-mixed, nutrient-replete
period; a deep maximum is unusual and worth questioning (QC?).

**3. Is oxygen near the Chl max supersaturated, undersaturated, or at
equilibrium?**
Near an active SCM you often see **supersaturation** (O₂_SATURATION > 100 %,
negative AOU) from photosynthesis. Equilibrium or undersaturation suggests
respiration dominates or the feature is not biologically active.

**4. Does nitrate near the Chl max support a biological interpretation?**
A **nitrate drawdown** (low nitrate) co-located with the Chl max supports
production (phytoplankton consuming nitrate). Flat or high nitrate complicates
it.

**5. Does BBP suggest a particle signal near high Chl?**
Elevated **BBP700** near the Chl max indicates particles/biomass, reinforcing a
biological reading. BBP without Chl can be detrital or mineral particles.

**6. What more would you need to claim production/respiration/ventilation?**
Repeat profiles over time, mixed-layer/density context, and ideally rate
measurements. One profile shows a *state*, not a *process*.

---

## Student Task

**1. Change `SELECTED_CYCLE` to another good-Chl cycle and rerun.**

```python
# find cycles with strong surface/near-surface chlorophyll coverage:
chl_cov = (oxygen_context.dropna(subset=["CHLA"])
           .groupby("CYCLE_NUMBER")["CHLA"].count().sort_values(ascending=False))
chl_cov.head(10)
SELECTED_CYCLE = int(chl_cov.index[0])   # then rerun the profile-plot cell
```

**2. Identify one shallow-Chl-max and one deep-Chl-max period.**

```python
def chl_max_depth(cycle):
    p = select_profile(oxygen_context, str(TARGET_FLOAT), cycle).dropna(subset=["CHLA"])
    return p.loc[p["CHLA"].idxmax(), "PRES"] if len(p) else float("nan")

depths = {c: chl_max_depth(c) for c in oxygen_context["CYCLE_NUMBER"].unique()}
import pandas as pd
s = pd.Series(depths).dropna().sort_values()
print("shallowest Chl-max cycles:\n", s.head(3))
print("deepest Chl-max cycles:\n", s.tail(3))
```

Expect shallow Chl maxima in well-mixed periods and deeper ones (SCM) during
summer stratification.

**3. Compare AOU near the Chl maximum for those periods.**

```python
feature_plot[["CYCLE_NUMBER", "CHLA_MAX_PRESSURE", "AOU_NEAR_CHLA_MAX"]].sort_values("CHLA_MAX_PRESSURE")
```

Model finding: AOU near the Chl max tends to be **lower (more negative)** when
the maximum is shallow and biologically active (net oxygen production), and
closer to zero or positive when the maximum is deeper and respiration/remineral­
isation is competing.

**4. Do nitrate and BBP strengthen or weaken a biological interpretation?**
Strengthen it when a Chl max coincides with nitrate drawdown *and* elevated BBP;
weaken it when Chl is high but nitrate is unchanged or BBP is flat (possible
sensor/QC artefact, or non-biological particles).

**5. Cautious two-sentence conclusion (one data, one uncertainty).**
Model: *"During the stratified period, float 6903825 shows a subsurface
chlorophyll maximum with negative AOU and a local nitrate drawdown, consistent
with active production. However, a single set of profiles cannot separate
production from accumulation or rule out sensor adjustment effects, so repeat
sampling and density context would be needed before claiming a rate."*
