# 05 — Link Salinity and BGC — Solution Key

Snippets assume the notebook ran top to bottom: `salinity_metrics`,
`SALINITY_THRESHOLD` (`0.15`), `SURFACE_MINUS_REFERENCE_PSAL`, and the merged
oxygen table are in scope. Float is `6903822`;
the ΔS metric is identical to notebook 03, so counts match.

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

**4. Do the candidates cluster in particular seasons, and how could that bias a pooled contrast?**
Yes — candidates fall in the warm, stratified summer–autumn months. Because
surface oxygen is *also* naturally lower in summer (warmer, more stratified) and
higher in winter (mixing), a summary that pools all seasons partly reflects the
seasonal cycle, not the SSL effect alone. The season-matched local pairing (§7)
is the more honest comparison.

**5. Is the event/comparison pair close enough in time?**
Use the `LOCAL_COMPARISON_MAX_DAYS = 15` window: a pair separated by more than
~2 weeks risks comparing different seasons, so prefer the closest-in-time
comparison cycle (the §7 selection already sorts by `DT_DAYS`).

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

**4. Season of the candidates, and the pooled-summary caveat.**
Candidates fall in summer–autumn. The pooled candidate-vs-non-candidate summary
(§8) can *overstate* the SSL effect: summer is both when SSLs occur and when
surface oxygen is naturally lowest, so part of the contrast is the seasonal
cycle. Point this out rather than reporting the pooled gap as a clean SSL effect.

**5. Local profile plot (§7).**
The season-matched pair shows the saltier, lower-oxygen surface layer over a
fresher, more oxygenated reference layer — a like-for-like comparison because the
two profiles are within ~15 days, so the seasonal background is roughly shared.

**6. Timing of the surface vs reference-layer oxygen drops (§5).**
Open exploration: the surface-oxygen drop lines up with the salinity events, but
the *reference-layer* oxygen sometimes appears to drop a little later. Worth
*noticing and describing* (could an expanding cap gradually affect the layer
below?), but the record cannot prove it — a question for discussion, not a
result.
