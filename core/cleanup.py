"""Cleanup utility for removing dummy executable files."""

import glob
import logging
import os
import sys
from typing import Tuple

from config.constants import CLEUP_MAX_FILE_SIZE_BYTES, CLEUP_KEYWORDS
from core.dummy_registry import DummyRegistry
from core.path_resolver import get_exe_creation_dir
from core.settings_manager import SettingsManager

logger = logging.getLogger(__name__)


class Cleanup:
    """Handles cleanup of dummy executable files."""

    def __init__(self):
        settings_manager = SettingsManager()
        self.target_dir = get_exe_creation_dir(settings_manager)
        self.current_app_name = self._get_current_app_name()
        self.registry = DummyRegistry()

    def _get_current_app_name(self) -> str:
        """Get the current application name to exclude from cleanup."""
        if getattr(sys, "frozen", False):
            return os.path.basename(sys.executable).lower()
        return os.path.basename(__file__).lower()

    def clean_dummies(self) -> Tuple[int, int]:
        """Clean up dummy executable files using registry.

        Returns:
            Tuple of (deleted_count, skipped_count)
        """
        deleted_count = 0
        skipped_count = 0

        self.registry.cleanup_orphaned_entries()
        registered_dummies = self.registry.get_registered_dummies()

        for filepath in registered_dummies:
            if os.path.exists(filepath):
                try:
                    os.remove(filepath)
                    self.registry.unregister_dummy(filepath)
                    deleted_count += 1
                except Exception as e:
                    logger.error(f"Failed to delete {filepath}: {e}")
                    skipped_count += 1
            else:
                self.registry.unregister_dummy(filepath)

        try:
            for exe_file in glob.glob(os.path.join(self.target_dir, "*.exe")):
                if os.path.basename(exe_file).lower() == self.current_app_name:
                    continue

                if exe_file in registered_dummies:
                    continue

                if self.registry.is_registered(exe_file):
                    continue

                try:
                    stat = os.stat(exe_file)
                    if stat.st_size < CLEUP_MAX_FILE_SIZE_BYTES:
                        if any(keyword in exe_file.lower() for keyword in CLEUP_KEYWORDS):
                            os.remove(exe_file)
                            deleted_count += 1
                except Exception:
                    skipped_count += 1
        except Exception as e:
            logger.error(f"Error scanning for orphaned dummies: {e}")

        return deleted_count, skipped_count
