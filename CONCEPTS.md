# Concepts & Glossary

A quick reference for the terms and abbreviations used in this hands-on. You do not
need to memorise these — skim the section you need when a notebook uses an unfamiliar
word. Terms are grouped roughly in the order you meet them.

## Argo basics

- **Argo** — a global array of autonomous profiling floats that drift with the ocean,
  diving to ~2000 m and rising every ~10 days while measuring the water column.
- **BGC-Argo** — "biogeochemical" Argo: floats carrying extra sensors (oxygen,
  chlorophyll, nitrate, pH, light, particles) on top of the physical core sensors.
- **Float** — one instrument/platform. Identified by a **WMO number** (e.g. `6903822`),
  a unique 7-digit ID.
- **Cycle** — one dive-and-surface trip of a float. Each cycle produces one **profile**.
- **Profile** — a single vertical series of measurements (one value per depth level)
  from one cycle.
- **Trajectory** — the path a float drifts along over many cycles.
- **GDAC / ERDDAP** — the data servers Argo is distributed from. `ArgoPy` fetches from
  them for us.
- **`Sprof` file** — the "synthetic profile" NetCDF file that holds a BGC float's
  variables aligned on a common set of levels.
- **ArgoPy** — the Python library we use to find and download Argo/BGC-Argo data.

## Measurement terms

- **PRES** — pressure, in **decibars (dbar)**. In the ocean, 1 dbar ≈ 1 m of depth, so
  we use pressure as a stand-in for depth (surface at the top, deep at the bottom).
- **TEMP** — in-situ temperature (°C).
- **PSAL** — practical salinity (a unitless number, ~38 in the Mediterranean).
- **sigma0 (σ₀)** — potential density anomaly (kg m⁻³); set by temperature *and*
  salinity. Denser water sits below lighter water.
- **Mixed layer** — the well-mixed near-surface layer of roughly uniform properties.
- **Thermocline / halocline / pycnocline** — the depth ranges where temperature /
  salinity / density change most sharply with depth.

## BGC variables

- **DOXY** — dissolved oxygen (µmol kg⁻¹).
- **Oxygen saturation** — `100 × DOXY / O₂_solubility`; above 100 % is supersaturated.
  Intuition: the share of the water's oxygen "ceiling" that is actually filled. That
  ceiling (solubility) is set mainly by **temperature** — warm water holds less, the
  flat-warm-soda effect — with a small salinity term.
- **AOU** (apparent oxygen utilisation) — `O₂_solubility − DOXY`; the **"missing oxygen"**
  below the ceiling. `≈ 0` means a low reading is *just* warm water (physics); *positive*
  means something removed it (respiration, or no resupply from the surface). It is the
  tool that tells a physical low-oxygen reading apart from a real biological / ventilation
  loss.
- **CHLA** — chlorophyll-a fluorescence (mg m⁻³); a proxy for phytoplankton.
- **BBP700** — particle backscattering at 700 nm (m⁻¹); a proxy for particle load.
- **NITRATE** — nitrate concentration (µmol kg⁻¹); a nutrient.

> **Scope note.** The core oxygen workflow in this course uses `DOXY` and ΔO₂
> (surface − reference) directly. **Oxygen saturation** and **AOU** are included
> above as glossary/context terms only — they are *not* part of the core
> notebooks and enter an analysis solely if an instructor or group project adds
> them. `CHLA` is optional supporting context; `NITRATE`, `BBP700`, and PAR are
> exploratory stretch variables.
- **DOWNWELLING_PAR** — photosynthetically available radiation (light) reaching depth.

## Quality control (QC)

- **QC flags** — each measurement carries a flag: `1` good, `2` probably good,
  `3` probably bad, `4` bad, `5` changed (a correction was applied — e.g. a
  non-photochemical-quenching correction for chlorophyll), `8` interpolated /
  estimated (e.g. high-latitude interpolation of position and time, common for
  floats under sea ice), `9` missing. Accepting `5`/`8` (the "viewer-like" set)
  is a deliberate, variable-aware choice, not a claim that they are always as
  good as measured values.
- **Why we filter to `1` and `2`** — these are the safe "use it" values for analysis.
  The BGC-Argo web viewer often *shows* `1/2/5/8` together, which is why it can look
  denser than our QC-filtered notebooks (see notebook 04).
- **Data mode** — `R` real-time (automated), `A` adjusted, `D` delayed-mode
  (expert-reviewed, best quality).

## This course's concepts

- **ΔS (delta-S)** — our near-surface salinity metric:
  `median PSAL(0–10 dbar) − median PSAL(20–50 dbar)`. Positive ⇒ the surface layer is
  saltier than the shallow reference layer.
- **Surface saline lakes** — near-surface layers with a salinity maximum, the
  phenomenon this course is built around (see the README link).
- **ΔO₂ (delta-O2)** — the oxygen analogue of ΔS, over the same two depth layers.

## Python & tools you'll see

- **DataFrame** — a table (rows = measurements, columns = variables) from the `pandas`
  library; the main object we pass around.
- **`groupby`** — pandas operation that splits a table into groups (e.g. one per
  profile) so we can summarise each.
- **Kernel** — the Python that runs a notebook's cells. Use **"AdriaClimPlus Argo"**.
- **`course_helpers`** — the shared module in `scripts/` with the data-loading, QC, and
  plotting helpers the notebooks import.
- **`sys.path`** — the list of folders Python imports from; the first cell of each
  notebook adds `scripts/` to it so `import course_helpers` works.
