# 01 — First Profiles with ArgoPy — Solution Key

Snippets assume the notebook ran top to bottom: `profiles`, `ADRIATIC_BOX`,
`select_profile`, `np`, `pd`, `plt` are in scope. Counts depend on the data
path — see the note under task 2.

---

## Student Task

### ✅ Core

**1. Change the region/time window in `ADRIATIC_BOX` and rerun.**

```python
# [lon_min, lon_max, lat_min, lat_max, pres_min, pres_max, date_start, date_end]
ADRIATIC_BOX = [12, 20, 38, 46, 0, 500, "2020-01-01", "2020-12-31"]  # original
# e.g. a smaller northern-Adriatic box, one season:
ADRIATIC_BOX = [12, 16, 43, 46, 0, 500, "2020-06-01", "2020-09-30"]
profiles, source_message = load_core_profiles_with_fallback(ADRIATIC_BOX, PROJECT_ROOT)
print(source_message)
```

**2. How many platforms and profiles are returned?**

```python
n_platforms = profiles["PLATFORM_NUMBER"].nunique()
n_profiles = profiles.groupby(["PLATFORM_NUMBER", "CYCLE_NUMBER"]).ngroups
print(f"{n_platforms} platforms, {n_profiles} profiles")
```

*Numbers are path-dependent.* The bundled **offline teaching sample** for the
default 2020 Adriatic box returns **9 platforms / 30 profiles** (5,076 rows). A
**live ArgoPy** request for the same box returns substantially more — that
contrast (offline teaching subset vs. full live archive) is itself worth
pointing out to students, and `source_message` tells them which path they hit.

**3. Is one profile's near-surface (0–10 dbar) layer saltier, fresher, or
similar to 20–50 dbar?**

```python
prof = select_profile(profiles)                 # first profile, or pass platform/cycle
surf = prof.loc[prof["PRES"].between(0, 10), "PSAL"].median()
ref  = prof.loc[prof["PRES"].between(20, 50), "PSAL"].median()
print(f"surface {surf:.3f} - reference {ref:.3f} = {surf - ref:+.3f}")
```

Model answer: report the sign. A *positive* difference means the near-surface
layer is **saltier** than the shallow subsurface — the seed of the
surface-saline-lake idea developed in notebook 04. Most winter/mixed profiles
come out near zero; summer profiles are where positive values appear.

**4. Make one figure you'd show the group.**
A clean single- or two-profile T/S-vs-pressure plot with an inverted y-axis,
axis labels with units, and a title naming the float and date. The exact figure
in the notebook body already models this; students should reproduce it for a
profile *they* chose and be able to say one sentence about its structure.

### 🚀 Stretch

**5. Compare two regions/years.**
Run task 1 twice with different boxes, capture `(n_platforms, n_profiles)` and
the near-surface salinity contrast for each, and note the differences. Expected
qualitative finding: profile counts vary with float coverage and season;
near-surface salinity structure is flatter in winter (well mixed) and more
stratified/saltier at the surface in summer.

**6. Seasonal pattern from the map colour (profile date).**
The trajectory map colours points by date. Model answer: students should
describe whether sampling clusters in space by season (e.g. floats drifting
through the basin so that summer and winter profiles occupy different
sub-regions) — and be careful to separate *where the float happened to be* from
any real seasonal signal, since one drifting float confounds space and time.
