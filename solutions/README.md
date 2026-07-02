# Worked Solutions (Instructor Key)

One markdown answer key per student-facing notebook. Each key mirrors that
notebook's **Interpretation Check** and **Student Task** sections and gives:

- **Drop-in code** — snippets a student would add *after* the existing cells.
  They assume the notebook has already been run top to bottom, so variables and
  helper functions (`profiles`, `anomalies`, `THRESHOLD`,
  `surface_salinity_anomalies`, …) are already in scope. Paste into a new cell
  and run.
- **Model answers** — short written responses to the interpretation prompts, at
  the level we expect from students.

## Reference numbers

Counts quoted in the keys come from the **bundled offline backups** for the
course floats (forced with `ADRIACLIMPLUS_FORCE_SAMPLE=1`), so they are exactly
reproducible offline and match what students see when live ArgoPy access is
unavailable. Most backups are **strict-QC** (temperature/salinity and oxygen kept
at flags `1`/`2`); the multi-sensor `6903825` **BGC** backup is **QC-retaining** —
it keeps flags `1`, `2`, `5`, and `8` so notebooks can compare strict and
viewer-like filtering. A live ArgoPy run may return a few additional recent cycles, so
treat the numbers as the expected ballpark, not as a grading target — what
matters is that students can explain the *direction* and *robustness* of the
result.

## Scope

| Notebook | Key | Task type |
|----------|-----|-----------|
| 00b pandas refresher | `00b_..._solutions.md` | pandas drills |
| 01 first profiles | `01_..._solutions.md` | region/profile inspection |
| 02 visualizing core | `02_..._solutions.md` | plot reading |
| 03 surface salinity | `03_..._solutions.md` | threshold + robustness |
| 04 BGC intro | `04_..._solutions.md` | QC + sensor coverage |
| 05 link salinity & BGC | `05_..._solutions.md` | ΔS vs oxygen |
| 06 SSL capstone | `06_..._solutions.md` | detector + validation |

Notebook 07 is the open group-project template and has no fixed answer.
