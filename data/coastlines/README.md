# Coastline Data

`central_mediterranean_ne10m.json` is a clipped subset of the Natural Earth
1:10 m coastline dataset for the Mediterranean and Adriatic plotting regions
used in the notebooks.

Natural Earth data are public domain. See:

<https://www.naturalearthdata.com/>

The subset is stored as plain JSON line segments so the notebooks can draw a
reasonable coastline fallback with Matplotlib even when Cartopy or Shapely
cannot be imported in a student's Python environment.
