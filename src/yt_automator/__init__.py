"""YoutubeAutomator modular package bootstrap."""

from __future__ import annotations

import sys
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parent
REPO_ROOT = PACKAGE_ROOT.parent.parent
SUBPACKAGES = ("core", "intelligence", "content", "media", "upload", "app")


def bootstrap_paths() -> None:
    """Add subpackage directories so existing module imports resolve cleanly."""
    for sub in SUBPACKAGES:
        path_str = str(PACKAGE_ROOT / sub)
        if path_str not in sys.path:
            sys.path.insert(0, path_str)


bootstrap_paths()
