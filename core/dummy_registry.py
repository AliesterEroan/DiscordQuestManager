"""Dummy executable registry for safe cleanup tracking."""

import json
import os
from datetime import datetime
from typing import Dict, List

from core.path_resolver import get_data_dir, save_json_atomic, backup_file


class DummyRegistry:
    """Tracks dummy executables created by the application."""

    def __init__(self):
        self.registry_file = self._get_registry_file_path()
        self.registry: Dict[str, Dict] = {}
        self._load_registry()

    def _get_registry_file_path(self) -> str:
        """Get the path to the registry file."""
        data_dir = get_data_dir()
        return os.path.join(data_dir, "dummy_registry.json")

    def _load_registry(self) -> None:
        """Load registry from file."""
        if os.path.exists(self.registry_file):
            try:
                with open(self.registry_file, "r") as f:
                    self.registry = json.load(f)
            except (json.JSONDecodeError, IOError):
                self.registry = {}

    def _save_registry(self) -> None:
        """Save registry to file with atomic write and backup."""
        # Create backup before saving
        try:
            backup_file(self.registry_file, max_backups=3)
        except Exception:
            pass  # Silently fail backup, continue with save
        
        # Atomic write
        try:
            save_json_atomic(self.registry, self.registry_file)
        except Exception:
            pass  # Silently fail save, try next time

    def register_dummy(self, exe_path: str, game_name: str, exe_name: str) -> None:
        """Register a dummy executable."""
        self.registry[exe_path] = {
            "created_by": "DiscordQuestManager",
            "created_at": datetime.now().isoformat(),
            "game_name": game_name,
            "exe_name": exe_name,
        }
        self._save_registry()

    def unregister_dummy(self, exe_path: str) -> None:
        """Unregister a dummy executable."""
        if exe_path in self.registry:
            del self.registry[exe_path]
            self._save_registry()

    def is_registered(self, exe_path: str) -> bool:
        """Check if an executable is registered as a dummy."""
        return exe_path in self.registry

    def get_registered_dummies(self) -> List[str]:
        """Get all registered dummy paths."""
        return list(self.registry.keys())

    def cleanup_orphaned_entries(self) -> int:
        """Remove registry entries for files that no longer exist."""
        removed = 0
        for exe_path in list(self.registry.keys()):
            if not os.path.exists(exe_path):
                del self.registry[exe_path]
                removed += 1

        if removed > 0:
            self._save_registry()

        return removed
