"""Resolve notebook exports using the same environment setting as src/R/paths.R."""

import os
from pathlib import Path


def output_dir(*parts: str) -> Path:
    """Create an export directory relative to the project or the configured root."""
    root = Path(os.environ.get("LTEE_OUTPUT_DIR") or "outputs").expanduser()
    project_root = Path(__file__).resolve().parents[3]
    directory = (project_root / root).joinpath(*parts)
    directory.mkdir(parents=True, exist_ok=True)
    return directory
