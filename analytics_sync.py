"""Analytics sync launcher for YoutubeAutomator."""

from __future__ import annotations

import runpy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
import yt_automator  # noqa: E402,F401

if __name__ == "__main__":
    runpy.run_path(
        str(Path(__file__).resolve().parent / "src" / "yt_automator" / "intelligence" / "analytics_sync.py"),
        run_name="__main__",
    )
