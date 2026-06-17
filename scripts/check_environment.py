"""Basic environment check for the AdriaClimPlus Argo hands-on."""

from __future__ import annotations

import importlib
import platform
import sys

from course_helpers import setup_course_environment


PACKAGES = [
    "argopy",
    "xarray",
    "pandas",
    "numpy",
    "matplotlib",
    "scipy",
    "netCDF4",
    "erddapy",
    "gsw",
    "cmocean",
]


def main() -> int:
    project_root = setup_course_environment()

    print("Python:", sys.version.replace("\n", " "))
    print("Platform:", platform.platform())
    print("Project root:", project_root)
    print()

    failed: list[str] = []
    for package in PACKAGES:
        try:
            module = importlib.import_module(package)
        except Exception as exc:  # pragma: no cover - diagnostic script
            failed.append(package)
            print(f"[FAIL] {package}: {exc}")
            continue

        version = getattr(module, "__version__", "version not reported")
        print(f"[ OK ] {package}: {version}")

    if failed:
        print()
        print("Some imports failed:", ", ".join(failed))
        print("Please check INSTALL.md or send this output to the instructors.")
        return 1

    print()
    print("Core imports succeeded.")
    print("Next step: open notebooks/00_check_installation.ipynb.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
