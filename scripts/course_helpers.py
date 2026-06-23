"""Shared helpers for the AdriaClimPlus Argo hands-on notebooks."""

from __future__ import annotations

import os
import tempfile
from pathlib import Path
from typing import Any


SAMPLE_CORE_PROFILES = "core_argo_teaching_sample.csv"
SAMPLE_BGC_PROFILES = "bgc_argo_teaching_sample.csv"
BGC_VARIABLES = ("CHLA", "BBP700", "DOXY", "NITRATE")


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


def sample_bgc_profiles_path(project_root: str | Path | None = None) -> Path:
    root = find_project_root(project_root)
    return root / "data" / "sample" / SAMPLE_BGC_PROFILES


def _force_teaching_sample() -> bool:
    value = os.environ.get("ADRIACLIMPLUS_FORCE_SAMPLE", "").strip().lower()
    return value in {"1", "true", "yes", "on"}


def load_sample_core_profiles(project_root: str | Path | None = None):
    """Load the small offline teaching sample used when live data fail."""
    import pandas as pd

    path = sample_core_profiles_path(project_root)
    df = pd.read_csv(path, parse_dates=["TIME"])
    return normalise_core_profile_dataframe(df)


def load_sample_bgc_profiles(project_root: str | Path | None = None):
    """Load the small offline BGC teaching sample used when live data fail."""
    import pandas as pd

    path = sample_bgc_profiles_path(project_root)
    df = pd.read_csv(path, parse_dates=["TIME"])
    return normalise_bgc_profile_dataframe(df)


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
) -> tuple[Any, str]:
    """Load live Argo data for one float if possible, otherwise load the offline sample."""
    if _force_teaching_sample():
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
        return live_df, message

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
) -> tuple[Any, str]:
    """Load live BGC-Argo data for one float if possible, otherwise load the offline sample."""
    if _force_teaching_sample():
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
        return live_df, message

    sample_df = load_sample_bgc_profiles(project_root)
    fallback = (
        f"{message}\n"
        f"Using offline teaching sample: data/sample/{SAMPLE_BGC_PROFILES} "
        f"({len(sample_df):,} measurement rows)."
    )
    return sample_df, fallback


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
    result["TIME"] = pd.to_datetime(result["TIME"])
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
    result["TIME"] = pd.to_datetime(result["TIME"])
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


def filter_good_qc(
    df: Any,
    variables: tuple[str, ...] = ("PRES", "TEMP", "PSAL"),
    good_flags: tuple[str, ...] = ("1", "2"),
) -> Any:
    """Keep rows where available QC flags are marked good or probably good."""
    result = df.copy()
    mask = None

    for variable in variables:
        qc_column = f"{variable}_QC"
        if qc_column not in result:
            continue

        qc_values = result[qc_column].astype(str).str.strip()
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

    for qc_column in ("PRES_QC", f"{variable}_QC"):
        if qc_column not in result:
            continue
        qc_values = result[qc_column].astype(str).str.strip()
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


SIMPLIFIED_CENTRAL_MED_COASTLINES = (
    # Western and southern Italian coastline, including the Adriatic side.
    (
        (12.2, 45.6),
        (12.3, 45.0),
        (12.4, 44.4),
        (12.8, 43.7),
        (13.2, 43.0),
        (13.8, 42.2),
        (14.4, 41.5),
        (15.0, 41.1),
        (15.7, 40.7),
        (16.2, 40.2),
        (16.6, 39.6),
        (17.2, 40.0),
        (17.9, 40.5),
        (18.4, 40.1),
        (18.4, 39.6),
        (17.9, 39.1),
        (17.1, 38.8),
        (16.3, 39.0),
        (15.6, 39.7),
        (14.9, 40.6),
        (14.2, 41.1),
        (13.5, 42.0),
        (12.9, 43.0),
        (12.5, 44.0),
        (12.2, 45.0),
    ),
    # Eastern Adriatic and Ionian coastline.
    (
        (13.5, 45.6),
        (13.7, 45.2),
        (14.1, 44.8),
        (14.7, 44.4),
        (15.3, 43.8),
        (16.0, 43.2),
        (16.7, 42.8),
        (17.4, 42.5),
        (18.1, 42.4),
        (18.6, 42.1),
        (18.8, 41.7),
        (19.1, 41.3),
        (19.4, 40.9),
        (19.6, 40.5),
        (19.9, 40.1),
        (20.3, 39.7),
        (20.7, 39.2),
        (20.8, 38.7),
    ),
    # Sicily.
    (
        (12.2, 38.2),
        (13.0, 38.1),
        (13.9, 38.0),
        (14.8, 37.9),
        (15.6, 38.0),
        (15.3, 38.3),
        (14.4, 38.3),
        (13.5, 38.1),
        (12.6, 38.1),
        (12.2, 38.2),
    ),
    # Ionian islands / nearby Greek coastline, simplified.
    (
        (19.6, 39.8),
        (19.9, 39.5),
        (20.3, 39.2),
        (20.6, 38.8),
        (20.7, 38.4),
        (20.5, 38.0),
    ),
)


def _draw_simplified_coastlines(ax: Any) -> None:
    for coastline in SIMPLIFIED_CENTRAL_MED_COASTLINES:
        lon, lat = zip(*coastline)
        ax.plot(lon, lat, color="0.25", linewidth=0.9, zorder=1)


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
        _draw_simplified_coastlines(ax)
        ax.text(
            0.01,
            0.01,
            f"Simplified coastline (Cartopy unavailable: {type(exc).__name__})",
            transform=ax.transAxes,
            fontsize=8,
            color="0.35",
            va="bottom",
        )
        return ax, None, False


def map_transform(transform: Any | None) -> dict[str, Any]:
    """Return a transform keyword for Cartopy axes, or an empty dict otherwise."""
    return {"transform": transform} if transform is not None else {}
