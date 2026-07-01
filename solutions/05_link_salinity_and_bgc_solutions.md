# 05 — Link Salinity and BGC — Solution Key

Snippets assume the notebook ran top to bottom: `salinity_metrics`,
`SALINITY_THRESHOLD` (`0.15`), `SURFACE_MINUS_REFERENCE_PSAL`, the merged
oxygen table, and `threshold_sensitivity` (§7) are in scope. Float is `6903822`;
the ΔS metric is identical to notebook 04, so counts match.

---

## Interpretation Check

**1. Are candidate profiles oxygen-covered in the same cycles, or are there
gaps?**
Mostly covered: for `6903822`, 89 of the candidate/SSL cycles and 170 non-event
cycles have surface oxygen, so the comparison is well populated. Always check
per-cycle, though — a salinity candidate with no oxygen cycle can't be used.

**2. Does positive `DeltaS` correspond to lower surface oxygen?**
Yes. Grouping by event status, surface O₂ (0–10 dbar) is **227 µmol kg⁻¹ for
non-events vs 208 for high-ΔS events** — the salty surface caps are
lower-oxygen.

**3. Does positive `DeltaS` correspond to more negative `DeltaO2`?**
Yes, and more strikingly: `DeltaO2` (surface − reference) is **−1 µmol kg⁻¹ for
non-events vs −36 for high-ΔS events**. The salty cap sits over relatively
oxygen-rich subsurface water, so the surface-minus-reference oxygen difference
goes sharply negative.

**4. How sensitive are the count and contrast to the threshold?**
The candidate count falls smoothly with threshold (see §7 table below) but never
collapses, and the oxygen contrast persists across reasonable thresholds — so
the relationship is robust, not an artefact of `0.15`.

**5. Is the event/comparison pair close enough in time?**
Use the `LOCAL_COMPARISON_MAX_DAYS = 15` window: a pair separated by more than
~2 weeks risks comparing different seasons, so prefer the closest-in-time
comparison cycle (the §8 selection already sorts by `DT_DAYS`).

**6. If the reference layer is oxygen-rich, what else would you need?**
To call it biological production vs ventilation vs a pycnocline O₂ maximum you'd
need chlorophyll/nitrate/BBP (biology), density/mixed-layer (ventilation), and
ideally repeat profiles — oxygen alone is ambiguous.

---

## Student Task

### ✅ Core

**1. Inspect `6903822` in the BGC map viewer.**
Open-web task: record trajectory, popup variables, and latest cycle. No fixed
answer.

**2. Compare `DeltaS` with surface oxygen and with `DeltaO2` (§6). Which is
clearer?**

```python
for col in ["O2_SURFACE", "DELTA_O2"]:
    ns = merged.loc[~merged["CANDIDATE_EVENT"], col].median()
    ev = merged.loc[merged["CANDIDATE_EVENT"], col].median()
    print(f"{col}: non-event {ns:.1f} vs event {ev:.1f}")
```

`DeltaO2` is the **clearer** discriminator: the event/non-event gap is large
(−36 vs −1) relative to its spread, whereas surface O₂ (208 vs 227) overlaps
more because it also carries the seasonal temperature/solubility signal.
`DeltaO2` partly removes that by differencing against the reference layer.

**3. One careful conclusion that does not overclaim.**
Model: *"For float 6903822, profiles with a saltier near-surface layer
(ΔS ≥ 0.15) tend to have lower surface oxygen and a markedly more negative
surface-minus-reference oxygen difference. This is consistent with a warm,
stratified surface cap that limits ventilation, but the data alone do not
establish the mechanism — biological and mixing evidence would be needed to go
further."*

### 🚀 Stretch

**4–5. Threshold sensitivity (§7) + local profile (§8).**

```python
threshold_sensitivity[["THRESHOLD", "N_CANDIDATE"]]
```

Expected `N_CANDIDATE` (same ΔS metric as notebook 04):

| THRESHOLD | candidates |
|-----------|-----------:|
| 0.10 | 52 |
| 0.15 | 30 |
| 0.20 | 24 |
| 0.30 | 19 |

Weakening the threshold adds borderline cases but the strong events survive
every setting. In §8, the local profile shows the saltier, lower-oxygen surface
layer over a fresher, more oxygenated reference layer.

**6. Find a float with O₂ + Chl/nitrate/BBP and test the reference-layer O₂
maximum.**
Use `STRETCH_FLOAT = 6903825` (multi-sensor). Model answer: a subsurface oxygen
maximum that *co-locates with a chlorophyll maximum and a nitrate drawdown* is
evidence for biological production; if it sits at the pycnocline with no biology
signal it's more likely physical. Oxygen saturation and AOU (from co-located
T/S) would let you check this more rigorously. The full inside/outside-SSL
multi-variable comparison (with plots) is built out in the capstone, notebook 06.
