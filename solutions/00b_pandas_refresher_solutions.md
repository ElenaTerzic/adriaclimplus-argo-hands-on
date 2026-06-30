# 00b — Pandas Refresher — Solution Key

Drills run on `data/sample/core_argo_teaching_sample.csv`, loaded into `df`
(5,076 rows, 11 columns, 9 platforms, 30 profiles). Numbers below are exact for
that file.

---

## Student Task

**1. Show only `TEMP` and `PSAL` for the first 5 rows.**

```python
df[["TEMP", "PSAL"]].head()
```

**2. Filter to rows deeper than 100 dbar and count them.**

```python
deep = df[df["PRES"] > 100]
len(deep)        # -> 2842
```

**3. Group by `PLATFORM_NUMBER` and find the median `TEMP` per float.**

```python
df.groupby("PLATFORM_NUMBER")["TEMP"].median()
```

Expected (°C, rounded):

| PLATFORM_NUMBER | median TEMP |
|-----------------|------------:|
| 3901976 | 15.49 |
| 3901978 | 14.76 |
| 6902848 | 15.30 |
| 6902945 | 15.54 |
| 6903250 | 14.64 |
| 6903262 | 15.42 |
| 6903263 | 14.75 |
| 6903781 | 14.67 |
| 6903783 | 14.68 |

All medians sit near 14.6–15.5 °C — these are whole-column medians dominated by
the cold deep water, not surface temperatures.

**4. Plot temperature vs pressure for one profile (invert the y-axis).**

```python
one = df[(df["PLATFORM_NUMBER"] == 6903262) & (df["CYCLE_NUMBER"] == df["CYCLE_NUMBER"].iloc[0])]
# or pick any single (platform, cycle) pair:
one = df.groupby(["PLATFORM_NUMBER", "CYCLE_NUMBER"]).get_group(
    list(df.groupby(["PLATFORM_NUMBER", "CYCLE_NUMBER"]).groups)[0]
)

import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(4, 5))
ax.plot(one["TEMP"], one["PRES"], marker="o")
ax.invert_yaxis()                         # pressure increases downward
ax.set_xlabel("Temperature [°C]"); ax.set_ylabel("Pressure [dbar]")
ax.set_title("Single temperature profile")
```

The inverted y-axis is the key habit: oceanographic profiles always show
pressure/depth increasing downward, so the surface is at the top.
