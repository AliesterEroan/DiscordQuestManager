"""Update manager for Discord Quest Manager."""

import json
import logging
import threading
import urllib.request
from typing import Callable, Optional, Dict, Any
try:
    from packaging import version as _pkg_version
except ImportError:  # `packaging` is a soft dependency - never block startup on it
    _pkg_version = None

from config.constants import APP_VERSION

logger = logging.getLogger(__name__)


def _parse_version(text: str):
    """Parse a version string, with or without `packaging` installed.

    ``packaging`` gives correct PEP 440 ordering. The fallback is a plain
    numeric tuple, which is enough to compare GitHub release tags such as
    ``1.2.1`` against ``1.2.0`` and keeps the app launching when the optional
    dependency is missing.
    """
    if _pkg_version is not None:
        return _pkg_version.parse(str(text))

    parts = []
    for chunk in str(text).split("."):
        digits = "".join(ch for ch in chunk if ch.isdigit())
        parts.append(int(digits) if digits else 0)
    while len(parts) < 3:
        parts.append(0)
    return tuple(parts)


class UpdateManager:
    """Manages application updates via GitHub API."""

    def __init__(self):
        self.current_version = APP_VERSION
        self.github_api_url = "https://api.github.com/repos/AliesterEroan/DiscordQuestManager/releases/latest"
        self.latest_release_info: Optional[Dict[str, Any]] = None
        self.update_available = False

    def check_for_updates_async(self, callback: Callable[[bool, Optional[str], Optional[str]], None]) -> None:
        """Check for updates asynchronously."""
        def check():
            try:
                req = urllib.request.Request(
                    self.github_api_url,
                    headers={"User-Agent": "DiscordQuestManager"}
                )
                with urllib.request.urlopen(req) as response:
                    if response.status == 200:
                        data = json.loads(response.read().decode("utf-8"))
                        self.latest_release_info = data

                        tag_name = data.get("tag_name", "")
                        latest_version = tag_name.lstrip("v")

                        try:
                            current = _parse_version(self.current_version)
                            latest = _parse_version(latest_version)
                            self.update_available = latest > current

                            download_url = None
                            for asset in data.get("assets", []):
                                if asset.get("name", "").endswith(".exe"):
                                    download_url = asset.get("browser_download_url")
                                    break

                            callback(self.update_available, latest_version, download_url)
                        except Exception:
                            callback(False, None, None)
                    else:
                        callback(False, None, None)
            except Exception:
                callback(False, None, None)

        threading.Thread(target=check, daemon=True).start()

    def get_release_notes(self) -> str:
        """Get release notes for the latest version."""
        if self.latest_release_info:
            return self.latest_release_info.get("body", "No release notes available.")
        return "No release information available."
