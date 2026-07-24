"""Shared helpers for the AdriaClimPlus Argo hands-on notebooks."""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any


SAMPLE_CORE_PROFILES = "core_argo_teaching_sample.csv"
SAMPLE_BGC_PROFILES = "bgc_argo_teaching_sample.csv"
CORE_FLOAT_BACKUPS = {
    "6903822": {
        "filename": "core_6903822_2022_2025.csv",
        "description": "strict-QC temperature and salinity backup for WMO 6903822, 2022-2025",
    },
    "6903825": {
        "filename": "core_6903825_2022_2026.csv",
        "description": "strict-QC temperature and salinity backup for WMO 6903825, 2022-2026",
    }
}
BGC_FLOAT_BACKUPS = {
    "6903822": {
        "filename": "bgc_6903822_doxy_2022_2025.csv",
        "variables": ("DOXY",),
        "description": "strict-QC dissolved oxygen backup for WMO 6903822, 2022-2025",
    },
    "6903825": {
        "filename": "bgc_6903825_multi_2022_2026.csv",
        "variables": ("DOXY", "CHLA", "BBP700", "NITRATE", "DOWNWELLING_PAR"),
        "description": "QC-retaining multi-sensor BGC backup for WMO 6903825, 2022-2026",
    }
}
BGC_VARIABLES = ("CHLA", "BBP700", "DOXY", "NITRATE", "DOWNWELLING_PAR")
COASTLINE_FALLBACK = "central_mediterranean_ne10m.json"

GEOGRAPHIC_REGION_FILTERS = {
    "adriatic_ionian": {
        "description": "Adriatic-Ionian teaching mask excluding the Tyrrhenian west of Italy.",
        "lon_range": (12.0, 22.0),
        "lat_range": (34.0, 46.0),
        # Approximate western water boundary following the Italian peninsula.
        # This keeps the northern Adriatic but removes Tyrrhenian profiles that
        # fall inside the broad ArgoPy request rectangle.
        "west_boundary": (
            (34.0, 14.0),
            (37.0, 15.0),
            (39.0, 15.8),
            (40.5, 16.1),
            (41.5, 15.0),
            (42.6, 13.8),
            (44.0, 12.4),
            (46.0, 12.0),
        ),
    }
}


def find_project_root(start: str | Path | None = None) -> Path:
    """Find the repository root from a notebook or script location."""
    current = Path(start or Path.cwd()).resolve()
    for candidate in [current, *current.parents]:
        if (candidate / "environment.yml").exists() and (candidate / "notebooks").exists():
            return candidate
    return current


def _writable_cache_root(project_root: Path) -> Path:
    preferred = project_root / ".course-cache"
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        test_file = preferred / ".write-test"
        test_file.write_text("ok", encoding="utf-8")
        test_file.unlink()
        return preferred
    except OSError:
        fallback = Path(tempfile.gettempdir()) / "adriaclimplus-argo-cache"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


def setup_course_environment(
    project_root: str | Path | None = None,
    api_timeout: int | None = None,
    trust_env: bool | None = None,
) -> Path:
    """Configure writable cache directories for notebooks and ArgoPy."""
    root = find_project_root(project_root)
    cache_root = _writable_cache_root(root)

    mpl_cache = cache_root / "matplotlib"
    xdg_cache = cache_root / "xdg"
    argopy_cache = cache_root / "argopy"
    for path in [mpl_cache, xdg_cache, argopy_cache]:
        path.mkdir(parents=True, exist_ok=True)

    os.environ.setdefault("MPLCONFIGDIR", str(mpl_cache))
    os.environ.setdefault("XDG_CACHE_HOME", str(xdg_cache))

    try:
        import argopy

        options: dict[str, Any] = {"cachedir": str(argopy_cache)}
        if api_timeout is not None:
            options["api_timeout"] = int(api_timeout)
        if trust_env is not None:
            options["trust_env"] = bool(trust_env)
        argopy.set_options(**options)
    except Exception:
        # The import check notebook reports package failures separately.
        pass

    return root


def sample_core_profiles_path(project_root: str | Path | None = None) -> Path:
    root = find_project_root(project_root)
    return root / "data" / "sample" / SAMPLE_CORE_PROFILES


def sample_core_float_backup_path(wmo: int | str, project_root: str | Path | None = None) -> Path | None:
    """Return a bundled WMO-specific core backup path when one is available."""
    root = find_project_root(project_root)
    backup = CORE_FLOAT_BACKUPS.get(str(wmo))
    if backup is None:
        return None
    return root / "data" / "sample" / str(backup["filename"])


def sample_bgc_profiles_path(project_root: str | Path | None = None) -> Path:
    root = find_project_root(project_root)
    return root / "data" / "sample" / SAMPLE_BGC_PROFILES


def sample_bgc_float_backup_path(wmo: int | str, project_root: str | Path | None = None) -> Path | None:
    """Return a bundled WMO-specific BGC backup path when one is available."""
    root = find_project_root(project_root)
    backup = BGC_FLOAT_BACKUPS.get(str(wmo))
    if backup is None:
        return None
    return root / "data" / "sample" / str(backup["filename"])


def _force_teaching_sample() -> bool:
    value = os.environ.get("ADRIACLIMPLUS_FORCE_SAMPLE", "").strip().lower()
    return value in {"1", "true", "yes", "on"}


def load_sample_core_profiles(project_root: str | Path | None = None):
    """Load the small offline teaching sample used when live data fail."""
    import pandas as pd

    path = sample_core_profiles_path(project_root)
    df = pd.read_csv(path, parse_dates=["TIME"])
    return normalise_core_profile_dataframe(df)


def load_core_float_backup(
    wmo: int | str,
    project_root: str | Path | None = None,
) -> tuple[Any | None, str | None]:
    """Load a bundled WMO-specific core backup when available."""
    import pandas as pd

    backup = CORE_FLOAT_BACKUPS.get(str(wmo))
    path = sample_core_float_backup_path(wmo, project_root)
    if backup is None or path is None or not path.exists():
        return None, None

    df = pd.read_csv(path, parse_dates=["TIME"])
    df = normalise_core_profile_dataframe(df)
    message = (
        f"Using bundled core float backup: data/sample/{path.name} "
        f"({len(df):,} measurement rows; {backup['description']})."
    )
    return df, message


def load_sample_bgc_profiles(project_root: str | Path | None = None):
    """Load the small offline BGC teaching sample used when live data fail."""
    import pandas as pd

    path = sample_bgc_profiles_path(project_root)
    df = pd.read_csv(path, parse_dates=["TIME"])
    return normalise_bgc_profile_dataframe(df)


def load_bgc_float_backup(
    wmo: int | str,
    params: list[str] | tuple[str, ...] = BGC_VARIABLES,
    project_root: str | Path | None = None,
) -> tuple[Any | None, str | None]:
    """Load a bundled WMO-specific BGC backup if it covers the requested variables."""
    import pandas as pd

    backup = BGC_FLOAT_BACKUPS.get(str(wmo))
    path = sample_bgc_float_backup_path(wmo, project_root)
    if backup is None or path is None or not path.exists():
        return None, None

    requested = {str(parameter).upper() for parameter in params}
    available = {str(parameter).upper() for parameter in backup["variables"]}
    if not requested.issubset(available):
        return None, None

    df = pd.read_csv(path, parse_dates=["TIME"])
    df = normalise_bgc_profile_dataframe(df)
    message = (
        f"Using bundled BGC float backup: data/sample/{path.name} "
        f"({len(df):,} measurement rows; {backup['description']})."
    )
    return df, message


def geographic_region_mask(
    table: Any,
    region: str = "adriatic_ionian",
    lon_col: str = "LONGITUDE",
    lat_col: str = "LATITUDE",
):
    """Return a boolean mask for a named teaching region."""
    import numpy as np
    import pandas as pd

    if region not in GEOGRAPHIC_REGION_FILTERS:
        available = ", ".join(sorted(GEOGRAPHIC_REGION_FILTERS))
        raise ValueError(f"Unknown region filter {region!r}. Available filters: {available}")

    region_def = GEOGRAPHIC_REGION_FILTERS[region]
    lon = pd.to_numeric(table[lon_col], errors="coerce")
    lat = pd.to_numeric(table[lat_col], errors="coerce")
    lon_min, lon_max = region_def["lon_range"]
    lat_min, lat_max = region_def["lat_range"]

    mask = lon.between(lon_min, lon_max) & lat.between(lat_min, lat_max)

    west_boundary = region_def.get("west_boundary")
    if west_boundary:
        boundary_lats = np.array([point[0] for point in west_boundary], dtype=float)
        boundary_lons = np.array([point[1] for point in west_boundary], dtype=float)
        min_lat = boundary_lats.min()
        max_lat = boundary_lats.max()
        west_limit = np.interp(
            lat.to_numpy(dtype=float),
            boundary_lats,
            boundary_lons,
            left=np.nan,
            right=np.nan,
        )
        within_boundary_lats = lat.between(min_lat, max_lat)
        mask = mask & within_boundary_lats & lon.ge(west_limit)

    return mask.fillna(False)


def filter_geographic_region(
    table: Any,
    region: str = "adriatic_ionian",
    lon_col: str = "LONGITUDE",
    lat_col: str = "LATITUDE",
):
    """Filter rows to a named teaching region and reset the row index."""
    mask = geographic_region_mask(table, region=region, lon_col=lon_col, lat_col=lat_col)
    return table.loc[mask].copy().reset_index(drop=True)


def try_fetch_core_profiles(
    box: list[Any],
    project_root: str | Path | None = None,
    src: str | None = None,
    api_timeout: int | None = None,
    trust_env: bool | None = None,
) -> tuple[Any | None, str]:
    """Try a live ArgoPy core profile request and return a dataframe if it works."""
    setup_course_environment(project_root, api_timeout=api_timeout, trust_env=trust_env)

    try:
        from argopy import DataFetcher as ArgoDataFetcher

        fetcher_kwargs = {}
        if src is not None:
            fetcher_kwargs["src"] = src
        ds = ArgoDataFetcher(**fetcher_kwargs).region(box).to_xarray()
        df = argo_dataset_to_dataframe(ds)
    except Exception as exc:
        return None, f"Live ArgoPy request failed: {type(exc).__name__}: {exc}"

    if df.empty:
        return None, "Live ArgoPy request returned no rows."
    return df, f"Live ArgoPy request succeeded with {len(df):,} measurement rows."


def try_fetch_bgc_profiles(
    box: list[Any],
    params: list[str] | tuple[str, ...] = BGC_VARIABLES,
    project_root: str | Path | None = None,
    src: str = "erddap",
    api_timeout: int | None = None,
    trust_env: bool | None = None,
) -> tuple[Any | None, str]:
    """Try a live ArgoPy BGC request and return a dataframe if it works."""
    setup_course_environment(project_root, api_timeout=api_timeout, trust_env=trust_env)

    try:
        from argopy import DataFetcher as ArgoDataFetcher

        ds = ArgoDataFetcher(src=src, ds="bgc", params=list(params)).region(box).to_xarray()
        df = bgc_dataset_to_dataframe(ds, params=params)
    except Exception as exc:
        return None, f"Live BGC-Argo request failed: {type(exc).__name__}: {exc}"

    if df.empty:
        return None, "Live BGC-Argo request returned no rows."
    return df, f"Live BGC-Argo request succeeded with {len(df):,} measurement rows."


def try_fetch_core_float(
    wmo: int | str,
    project_root: str | Path | None = None,
    src: str | None = None,
    api_timeout: int | None = None,
    trust_env: bool | None = None,
) -> tuple[Any | None, str]:
    """Try a live ArgoPy core request for one float."""
    setup_course_environment(project_root, api_timeout=api_timeout, trust_env=trust_env)

    try:
        from argopy import DataFetcher as ArgoDataFetcher

        fetcher_kwargs = {}
        if src is not None:
            fetcher_kwargs["src"] = src
        ds = ArgoDataFetcher(**fetcher_kwargs).float(int(wmo)).to_xarray()
        df = argo_dataset_to_dataframe(ds)
    except Exception as exc:
        return None, f"Live ArgoPy float {wmo} request failed: {type(exc).__name__}: {exc}"

    if df.empty:
        return None, f"Live ArgoPy float {wmo} request returned no rows."
    return df, f"Live ArgoPy float {wmo} request succeeded with {len(df):,} measurement rows."


def try_fetch_bgc_float(
    wmo: int | str,
    params: list[str] | tuple[str, ...] = BGC_VARIABLES,
    project_root: str | Path | None = None,
    src: str = "erddap",
    api_timeout: int | None = None,
    trust_env: bool | None = None,
) -> tuple[Any | None, str]:
    """Try a live ArgoPy BGC request for one float."""
    setup_course_environment(project_root, api_timeout=api_timeout, trust_env=trust_env)

    try:
        from argopy import DataFetcher as ArgoDataFetcher

        ds = ArgoDataFetcher(src=src, ds="bgc", params=list(params)).float(int(wmo)).to_xarray()
        df = bgc_dataset_to_dataframe(ds, params=params)
    except Exception as exc:
        return None, f"Live BGC-Argo float {wmo} request failed: {type(exc).__name__}: {exc}"

    if df.empty:
        return None, f"Live BGC-Argo float {wmo} request returned no rows."
    return df, f"Live BGC-Argo float {wmo} request succeeded with {len(df):,} measurement rows."


def load_core_profiles_with_fallback(
    box: list[Any],
    project_root: str | Path | None = None,
    src: str | None = None,
    api_timeout: int | None = None,
    trust_env: bool | None = None,
) -> tuple[Any, str]:
    """Load live Argo data if possible, otherwise load the offline sample."""
    if _force_teaching_sample():
        sample_df = load_sample_core_profiles(project_root)
        return sample_df, (
            "Using offline teaching sample because ADRIACLIMPLUS_FORCE_SAMPLE=1: "
            f"data/sample/{SAMPLE_CORE_PROFILES} ({len(sample_df):,} measurement rows)."
        )

    live_df, message = try_fetch_core_profiles(
        box=box,
        project_root=project_root,
        src=src,
        api_timeout=api_timeout,
        trust_env=trust_env,
    )
    if live_df is not None:
        return live_df, message

    sample_df = load_sample_core_profiles(project_root)
    fallback = (
        f"{message}\n"
        f"Using offline teaching sample: data/sample/{SAMPLE_CORE_PROFILES} "
        f"({len(sample_df):,} measurement rows)."
    )
    return sample_df, fallback


def load_core_float_with_fallback(
    wmo: int | str,
    project_root: str | Path | None = None,
    src: str | None = None,
    api_timeout: int | None = None,
    trust_env: bool | None = None,
    min_live_rows: int = 1,
    min_live_profiles: int = 1,
) -> tuple[Any, str]:
    """Load live Argo data for one float if possible, otherwise load the offline sample.

    A live request that succeeds but returns fewer than ``min_live_rows`` rows or
    ``min_live_profiles`` profiles is treated as insufficient coverage and falls
    back to the bundled backup, so a truncated live response does not silently
    produce empty plots (mirrors load_bgc_float_with_fallback).
    """
    if _force_teaching_sample():
        backup_df, backup_message = load_core_float_backup(wmo, project_root=project_root)
        if backup_df is not None and backup_message is not None:
            return backup_df, (
                "Using bundled core float backup because ADRIACLIMPLUS_FORCE_SAMPLE=1: "
                f"{backup_message.removeprefix('Using bundled core float backup: ')}"
            )

        sample_df = load_sample_core_profiles(project_root)
        return sample_df, (
            "Using offline teaching sample because ADRIACLIMPLUS_FORCE_SAMPLE=1: "
            f"data/sample/{SAMPLE_CORE_PROFILES} ({len(sample_df):,} measurement rows)."
        )

    live_df, message = try_fetch_core_float(
        wmo=wmo,
        project_root=project_root,
        src=src,
        api_timeout=api_timeout,
        trust_env=trust_env,
    )
    if live_df is not None:
        live_profiles = live_df[["PLATFORM_NUMBER", "CYCLE_NUMBER"]].drop_duplicates().shape[0]
        if len(live_df) >= min_live_rows and live_profiles >= min_live_profiles:
            return live_df, message

        message = (
            f"{message}\n"
            f"Live Argo float {wmo} request was below the teaching coverage threshold "
            f"({len(live_df):,} rows, {live_profiles:,} profiles; "
            f"required at least {min_live_rows:,} rows and {min_live_profiles:,} profiles)."
        )

    backup_df, backup_message = load_core_float_backup(wmo, project_root=project_root)
    if backup_df is not None and backup_message is not None:
        return backup_df, f"{message}\n{backup_message}"

    sample_df = load_sample_core_profiles(project_root)
    fallback = (
        f"{message}\n"
        f"Using offline teaching sample: data/sample/{SAMPLE_CORE_PROFILES} "
        f"({len(sample_df):,} measurement rows)."
    )
    return sample_df, fallback


def load_bgc_profiles_with_fallback(
    box: list[Any],
    params: list[str] | tuple[str, ...] = BGC_VARIABLES,
    project_root: str | Path | None = None,
    src: str = "erddap",
    api_timeout: int | None = None,
    trust_env: bool | None = None,
) -> tuple[Any, str]:
    """Load live BGC-Argo data if possible, otherwise load the offline sample."""
    if _force_teaching_sample():
        sample_df = load_sample_bgc_profiles(project_root)
        return sample_df, (
            "Using offline teaching sample because ADRIACLIMPLUS_FORCE_SAMPLE=1: "
            f"data/sample/{SAMPLE_BGC_PROFILES} ({len(sample_df):,} measurement rows)."
        )

    live_df, message = try_fetch_bgc_profiles(
        box=box,
        params=params,
        project_root=project_root,
        src=src,
        api_timeout=api_timeout,
        trust_env=trust_env,
    )
    if live_df is not None:
        return live_df, message

    sample_df = load_sample_bgc_profiles(project_root)
    fallback = (
        f"{message}\n"
        f"Using offline teaching sample: data/sample/{SAMPLE_BGC_PROFILES} "
        f"({len(sample_df):,} measurement rows)."
    )
    return sample_df, fallback


def load_bgc_float_with_fallback(
    wmo: int | str,
    params: list[str] | tuple[str, ...] = BGC_VARIABLES,
    project_root: str | Path | None = None,
    src: str = "erddap",
    api_timeout: int | None = None,
    trust_env: bool | None = None,
    min_live_rows: int = 1,
    min_live_profiles: int = 1,
) -> tuple[Any, str]:
    """Load live BGC-Argo data for one float if possible, otherwise load the offline sample."""
    if _force_teaching_sample():
        backup_df, backup_message = load_bgc_float_backup(wmo, params=params, project_root=project_root)
        if backup_df is not None and backup_message is not None:
            return backup_df, (
                "Using bundled BGC float backup because ADRIACLIMPLUS_FORCE_SAMPLE=1: "
                f"{backup_message.removeprefix('Using bundled BGC float backup: ')}"
            )

        sample_df = load_sample_bgc_profiles(project_root)
        return sample_df, (
            "Using offline teaching sample because ADRIACLIMPLUS_FORCE_SAMPLE=1: "
            f"data/sample/{SAMPLE_BGC_PROFILES} ({len(sample_df):,} measurement rows)."
        )

    live_df, message = try_fetch_bgc_float(
        wmo=wmo,
        params=params,
        project_root=project_root,
        src=src,
        api_timeout=api_timeout,
        trust_env=trust_env,
    )
    if live_df is not None:
        live_profiles = live_df[["PLATFORM_NUMBER", "CYCLE_NUMBER"]].drop_duplicates().shape[0]
        has_enough_rows = len(live_df) >= min_live_rows
        has_enough_profiles = live_profiles >= min_live_profiles
        if has_enough_rows and has_enough_profiles:
            return live_df, message

        message = (
            f"{message}\n"
            f"Live BGC-Argo float {wmo} request was below the teaching coverage threshold "
            f"({len(live_df):,} rows, {live_profiles:,} profiles; "
            f"required at least {min_live_rows:,} rows and {min_live_profiles:,} profiles)."
        )

    backup_df, backup_message = load_bgc_float_backup(wmo, params=params, project_root=project_root)
    if backup_df is not None and backup_message is not None:
        return backup_df, f"{message}\n{backup_message}"

    sample_df = load_sample_bgc_profiles(project_root)
    fallback = (
        f"{message}\n"
        f"Using offline teaching sample: data/sample/{SAMPLE_BGC_PROFILES} "
        f"({len(sample_df):,} measurement rows)."
    )
    return sample_df, fallback


def load_core_and_oxygen_together(
    wmo: int | str | None = None,
    box: list[Any] | None = None,
    project_root: str | Path | None = None,
    src: str = "erddap",
    api_timeout: int | None = None,
    trust_env: bool | None = None,
    oxygen_param: str = "DOXY",
    min_live_rows: int = 1,
    min_live_profiles: int = 1,
) -> tuple[Any | None, str]:
    """Load temperature, salinity, pressure AND oxygen in a single aligned request.

    A BGC-Argo fetch already carries the physical core variables (``TEMP``, ``PSAL``,
    ``PRES``) next to the requested BGC parameter, so one request returns them all on the
    *same* profiles and levels — no separate core + BGC download to line up afterwards.

    Pass **exactly one** of:

    - ``wmo`` — a single float. Works offline: if a live request fails or is truncated
      (or ``ADRIACLIMPLUS_FORCE_SAMPLE=1``), the same table is rebuilt by joining the
      bundled core (T/S) and BGC (oxygen) backups on float / cycle / pressure.
    - ``box`` — a region and time span
      ``[lon_min, lon_max, lat_min, lat_max, pres_min, pres_max, "start", "end"]``.
      **Live only** — a region has no float-specific offline backup.

    Returns ``(dataframe, message)``. The dataframe has ``PLATFORM_NUMBER``,
    ``CYCLE_NUMBER``, ``TIME``, ``LATITUDE``, ``LONGITUDE``, ``PRES``, ``TEMP``, ``PSAL``,
    ``oxygen_param`` and the matching ``*_QC`` columns. Standalone convenience helper; the
    existing ``load_*_with_fallback`` loaders are unchanged.
    """
    import pandas as pd

    if (wmo is None) == (box is None):
        raise ValueError("Pass exactly one of wmo=... or box=... .")

    keep = [
        "PLATFORM_NUMBER", "CYCLE_NUMBER", "TIME", "LATITUDE", "LONGITUDE",
        "PRES", "PRES_QC", "TEMP", "TEMP_QC", "PSAL", "PSAL_QC",
        oxygen_param, f"{oxygen_param}_QC",
    ]

    def _tidy(dataset: Any) -> Any:
        available = [name for name in keep if name in dataset]
        out = dataset[available].to_dataframe().reset_index(drop=True)
        out["TIME"] = pd.to_datetime(out["TIME"], errors="coerce", format="mixed")
        out["PLATFORM_NUMBER"] = out["PLATFORM_NUMBER"].astype(str)
        out["CYCLE_NUMBER"] = out["CYCLE_NUMBER"].astype(int)
        for column in ["PRES", "TEMP", "PSAL", "LATITUDE", "LONGITUDE", oxygen_param]:
            if column in out:
                out[column] = pd.to_numeric(out[column], errors="coerce")
        return out.sort_values(["PLATFORM_NUMBER", "CYCLE_NUMBER", "PRES"]).reset_index(drop=True)

    # --- REGION: live only (no float-specific backup to fall back to) ---
    if box is not None:
        if _force_teaching_sample():
            return None, (
                "A region request has no float-specific offline backup. Run with live access "
                "(unset ADRIACLIMPLUS_FORCE_SAMPLE), or pass a single float via wmo=... for the "
                "bundled offline sample."
            )
        setup_course_environment(project_root, api_timeout=api_timeout, trust_env=trust_env)
        try:
            from argopy import DataFetcher as ArgoDataFetcher

            dataset = ArgoDataFetcher(src=src, ds="bgc", params=[oxygen_param]).region(list(box)).to_xarray()
            region = _tidy(dataset)
        except Exception as exc:
            return None, f"Live BGC-Argo region request failed: {type(exc).__name__}: {exc}"
        n_profiles = region[["PLATFORM_NUMBER", "CYCLE_NUMBER"]].drop_duplicates().shape[0]
        note = "" if (len(region) >= min_live_rows and n_profiles >= min_live_profiles) else " (below the requested coverage threshold)"
        return region, (
            f"Live BGC-Argo region request (T, S, PRES + {oxygen_param}) returned "
            f"{len(region):,} rows across {n_profiles:,} profiles{note}."
        )

    # --- FLOAT: live, with offline backup fallback ---
    def _combine_backups(reason: str) -> tuple[Any | None, str]:
        core_df, _ = load_core_float_backup(wmo, project_root=project_root)
        bgc_df, _ = load_bgc_float_backup(wmo, params=[oxygen_param], project_root=project_root)
        if core_df is None or bgc_df is None:
            return None, f"{reason}\nNo bundled core + BGC backup available for float {wmo}."
        keys = ["PLATFORM_NUMBER", "CYCLE_NUMBER", "PRES"]
        oxygen_columns = [c for c in [*keys, oxygen_param, f"{oxygen_param}_QC"] if c in bgc_df]
        combined = core_df.merge(bgc_df[oxygen_columns], on=keys, how="left")
        return combined, (
            f"{reason}\n"
            f"Using bundled core + BGC backups joined on float/cycle/pressure for float {wmo} "
            f"({len(combined):,} rows with T, S, PRES + {oxygen_param})."
        )

    if _force_teaching_sample():
        return _combine_backups(
            f"Combining T/S/{oxygen_param} from bundled backups because ADRIACLIMPLUS_FORCE_SAMPLE=1"
        )

    setup_course_environment(project_root, api_timeout=api_timeout, trust_env=trust_env)
    try:
        from argopy import DataFetcher as ArgoDataFetcher

        dataset = ArgoDataFetcher(src=src, ds="bgc", params=[oxygen_param]).float(int(wmo)).to_xarray()
        live = _tidy(dataset)
    except Exception as exc:
        return _combine_backups(f"Live BGC-Argo request failed: {type(exc).__name__}: {exc}")

    live_profiles = live[["PLATFORM_NUMBER", "CYCLE_NUMBER"]].drop_duplicates().shape[0]
    if len(live) >= min_live_rows and live_profiles >= min_live_profiles:
        return live, (
            f"Live BGC-Argo request (T, S, PRES + {oxygen_param}) for float {wmo} "
            f"succeeded with {len(live):,} measurement rows."
        )
    return _combine_backups(
        f"Live BGC-Argo float {wmo} request was below the teaching coverage threshold "
        f"({len(live):,} rows, {live_profiles:,} profiles)."
    )

def argo_dataset_to_dataframe(ds: Any):
    """Convert an ArgoPy xarray Dataset to a tidy dataframe."""
    keep = [
        "PLATFORM_NUMBER",
        "CYCLE_NUMBER",
        "TIME",
        "LATITUDE",
        "LONGITUDE",
        "PRES",
        "TEMP",
        "PSAL",
        "PRES_QC",
        "TEMP_QC",
        "PSAL_QC",
    ]
    available = [name for name in keep if name in ds]
    df = ds[available].to_dataframe().reset_index(drop=True)
    return normalise_core_profile_dataframe(df)


def bgc_dataset_to_dataframe(ds: Any, params: list[str] | tuple[str, ...] = BGC_VARIABLES):
    """Convert an ArgoPy BGC xarray Dataset to a tidy dataframe."""
    metadata = [
        "PLATFORM_NUMBER",
        "CYCLE_NUMBER",
        "TIME",
        "LATITUDE",
        "LONGITUDE",
        "PRES",
        "PRES_QC",
    ]
    requested = []
    for parameter in params:
        requested.extend([parameter, f"{parameter}_QC"])

    available = [name for name in [*metadata, *requested] if name in ds]
    df = ds[available].to_dataframe().reset_index(drop=True)
    return normalise_bgc_profile_dataframe(df)


def normalise_core_profile_dataframe(df: Any):
    """Standardize dtypes and sorting for profile tables."""
    import pandas as pd

    result = df.copy()
    result["TIME"] = pd.to_datetime(result["TIME"], format="mixed")
    result["PLATFORM_NUMBER"] = result["PLATFORM_NUMBER"].astype(str)
    result["CYCLE_NUMBER"] = result["CYCLE_NUMBER"].astype(int)
    for column in ["PRES", "TEMP", "PSAL", "LATITUDE", "LONGITUDE"]:
        if column in result:
            result[column] = pd.to_numeric(result[column], errors="coerce")
    return result.sort_values(["PLATFORM_NUMBER", "CYCLE_NUMBER", "PRES"]).reset_index(drop=True)


def normalise_bgc_profile_dataframe(df: Any):
    """Standardize dtypes and sorting for BGC profile tables."""
    import pandas as pd

    result = df.copy()
    result["TIME"] = pd.to_datetime(result["TIME"], format="mixed")
    result["PLATFORM_NUMBER"] = result["PLATFORM_NUMBER"].astype(str)
    result["CYCLE_NUMBER"] = result["CYCLE_NUMBER"].astype(int)

    numeric_columns = ["PRES", "LATITUDE", "LONGITUDE", *BGC_VARIABLES]
    for column in numeric_columns:
        if column in result:
            result[column] = pd.to_numeric(result[column], errors="coerce")

    return result.sort_values(["PLATFORM_NUMBER", "CYCLE_NUMBER", "PRES"]).reset_index(drop=True)


def profile_summary(df: Any):
    """Return one row per profile with location, time, and point count."""
    grouped = df.groupby(["PLATFORM_NUMBER", "CYCLE_NUMBER"], as_index=False)
    summary = grouped.agg(
        TIME=("TIME", "first"),
        LATITUDE=("LATITUDE", "first"),
        LONGITUDE=("LONGITUDE", "first"),
        N_LEVELS=("PRES", "count"),
        PRES_MIN=("PRES", "min"),
        PRES_MAX=("PRES", "max"),
    )
    return summary.sort_values(["PLATFORM_NUMBER", "CYCLE_NUMBER"]).reset_index(drop=True)


def select_profile(
    df: Any,
    platform_number: str | None = None,
    cycle_number: int | None = None,
):
    """Select one profile by platform/cycle, or return the first available profile."""
    summary = profile_summary(df)
    if platform_number is None or cycle_number is None:
        first = summary.iloc[0]
        platform_number = str(first["PLATFORM_NUMBER"])
        cycle_number = int(first["CYCLE_NUMBER"])

    mask = (df["PLATFORM_NUMBER"].astype(str) == str(platform_number)) & (
        df["CYCLE_NUMBER"].astype(int) == int(cycle_number)
    )
    return df.loc[mask].sort_values("PRES").reset_index(drop=True)


def _normalise_qc_values(values: Any):
    """Return QC flags as compact strings, handling CSV-read numeric flags like 1.0."""
    qc_values = values.astype(str).str.strip()
    qc_values = qc_values.str.replace(r"\.0$", "", regex=True)
    return qc_values.replace({"nan": "", "None": "", "<NA>": ""})


def filter_good_qc(
    df: Any,
    variables: tuple[str, ...] = ("PRES", "TEMP", "PSAL"),
    good_flags: tuple[str, ...] = ("1", "2"),
) -> Any:
    """Keep rows where available QC flags are marked good or probably good."""
    result = df.copy()
    mask = None
    good_flags = tuple(str(flag).strip() for flag in good_flags)

    for variable in variables:
        qc_column = f"{variable}_QC"
        if qc_column not in result:
            continue

        qc_values = _normalise_qc_values(result[qc_column])
        variable_mask = qc_values.isin(good_flags)
        mask = variable_mask if mask is None else (mask & variable_mask)

    if mask is None:
        return result.reset_index(drop=True)
    return result.loc[mask].reset_index(drop=True)


def filter_bgc_variable(
    df: Any,
    variable: str,
    good_flags: tuple[str, ...] = ("1", "2"),
) -> Any:
    """Return rows with finite data and acceptable QC for one BGC variable."""
    result = df.copy()
    if variable not in result:
        return result.iloc[0:0].reset_index(drop=True)

    mask = result[variable].notna()
    good_flags = tuple(str(flag).strip() for flag in good_flags)

    for qc_column in ("PRES_QC", f"{variable}_QC"):
        if qc_column not in result:
            continue
        qc_values = _normalise_qc_values(result[qc_column])
        mask = mask & qc_values.isin(good_flags)

    return result.loc[mask].reset_index(drop=True)


def surface_salinity_anomalies(
    df: Any,
    surface_range: tuple[float, float] = (0, 10),
    reference_range: tuple[float, float] = (20, 50),
) -> Any:
    """Compute a simple near-surface salinity anomaly for each profile."""
    import pandas as pd

    rows: list[dict[str, Any]] = []
    for (platform, cycle), profile in df.groupby(["PLATFORM_NUMBER", "CYCLE_NUMBER"]):
        surface_values = profile.loc[
            profile["PRES"].between(surface_range[0], surface_range[1]), "PSAL"
        ].dropna()
        reference_values = profile.loc[
            profile["PRES"].between(reference_range[0], reference_range[1]), "PSAL"
        ].dropna()
        surface = surface_values.median()
        reference = reference_values.median()
        summary_row = {
            "PLATFORM_NUMBER": str(platform),
            "CYCLE_NUMBER": int(cycle),
            "TIME": profile["TIME"].iloc[0],
            "LATITUDE": profile["LATITUDE"].iloc[0],
            "LONGITUDE": profile["LONGITUDE"].iloc[0],
            "N_SURFACE": int(surface_values.count()),
            "N_REFERENCE": int(reference_values.count()),
            "SURFACE_PSAL": surface,
            "REFERENCE_PSAL": reference,
            "SURFACE_MINUS_REFERENCE_PSAL": surface - reference,
        }
        rows.append(summary_row)

    result = pd.DataFrame(rows)
    result["VALID_METRIC"] = result["SURFACE_MINUS_REFERENCE_PSAL"].notna()
    return result.sort_values(
        "SURFACE_MINUS_REFERENCE_PSAL", ascending=False
    ).reset_index(drop=True)


def describe_source(source_message: str) -> None:
    """Print a compact data-source message in notebooks."""
    print(source_message)


def available_bgc_variables(df: Any, variables: tuple[str, ...] = BGC_VARIABLES) -> list[str]:
    """Return BGC variables present in a dataframe with at least one finite value."""
    available: list[str] = []
    for variable in variables:
        if variable in df and df[variable].notna().any():
            available.append(variable)
    return available


def coastline_fallback_path(project_root: str | Path | None = None) -> Path:
    root = find_project_root(project_root)
    return root / "data" / "coastlines" / COASTLINE_FALLBACK


def _segment_intersects_extent(segment: list[list[float]], extent: tuple[float, float, float, float]) -> bool:
    lon_min, lon_max, lat_min, lat_max = extent
    seg_lon_min = min(point[0] for point in segment)
    seg_lon_max = max(point[0] for point in segment)
    seg_lat_min = min(point[1] for point in segment)
    seg_lat_max = max(point[1] for point in segment)
    return not (seg_lon_max < lon_min or seg_lon_min > lon_max or seg_lat_max < lat_min or seg_lat_min > lat_max)


def _draw_packaged_coastlines(ax: Any, extent: tuple[float, float, float, float] | None = None) -> int:
    path = coastline_fallback_path()
    if not path.exists():
        return 0

    data = json.loads(path.read_text(encoding="utf-8"))
    count = 0
    for segment in data.get("segments", []):
        if len(segment) < 2:
            continue
        if extent is not None and not _segment_intersects_extent(segment, extent):
            continue
        lon, lat = zip(*segment)
        ax.plot(lon, lat, color="0.20", linewidth=0.65, zorder=1)
        count += 1
    return count


def make_map_axis(fig: Any, extent: tuple[float, float, float, float] | None = None):
    """Create a map axis with Cartopy coastlines or a simple Matplotlib fallback."""
    try:
        import cartopy.crs as ccrs
        import cartopy.feature as cfeature

        projection = ccrs.PlateCarree()
        ax = fig.add_subplot(1, 1, 1, projection=projection)
        if extent is not None:
            ax.set_extent(extent, crs=projection)
        ax.add_feature(cfeature.LAND, facecolor="0.92", edgecolor="none", zorder=0)
        ax.add_feature(cfeature.COASTLINE, linewidth=0.8, edgecolor="0.25", zorder=1)
        ax.add_feature(cfeature.BORDERS, linewidth=0.4, edgecolor="0.45", zorder=1)
        gl = ax.gridlines(draw_labels=True, linewidth=0.4, color="0.75", alpha=0.7)
        gl.top_labels = False
        gl.right_labels = False
        return ax, projection, True
    except Exception as exc:
        ax = fig.add_subplot(1, 1, 1)
        if extent is not None:
            ax.set_xlim(extent[0], extent[1])
            ax.set_ylim(extent[2], extent[3])
        if _draw_packaged_coastlines(ax, extent=extent) == 0:
            ax.text(
                0.01,
                0.01,
                f"Coastline unavailable ({type(exc).__name__})",
                transform=ax.transAxes,
                fontsize=8,
                color="0.35",
                va="bottom",
            )
        return ax, None, False


def map_transform(transform: Any | None) -> dict[str, Any]:
    """Return a transform keyword for Cartopy axes, or an empty dict otherwise."""
    return {"transform": transform} if transform is not None else {}
