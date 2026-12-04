"""Favorites and recent games management for Discord Quest Manager."""

import json
import os
from datetime import datetime
from typing import Dict, List, Tuple

from core.path_resolver import get_data_dir, save_json_atomic, backup_file


class FavoritesManager:
    """Manages favorites and recent games lists."""

    def __init__(self):
        self.favorites_file = self._get_favorites_file_path()
        self.data = self._load_default_data()
        self._load_data()

    def _get_favorites_file_path(self) -> str:
        """Get the path to the favorites file."""
        data_dir = get_data_dir()
        return os.path.join(data_dir, "favorites.json")

    def _load_default_data(self) -> Dict[str, List[Dict]]:
        """Load default data structure."""
        return {
            "favorites": [],
            "recent": [],
        }

    def _load_data(self) -> None:
        """Load data from file."""
        if os.path.exists(self.favorites_file):
            try:
                with open(self.favorites_file, "r") as f:
                    loaded = json.load(f)
                    self.data.update(loaded)
            except (json.JSONDecodeError, IOError):
                pass

    def _save_data(self) -> None:
        """Save data to file with atomic write and backup."""
        # Create backup before saving
        try:
            backup_file(self.favorites_file, max_backups=3)
        except Exception:
            pass  # Silently fail backup, continue with save
        
        # Atomic write
        try:
            save_json_atomic(self.data, self.favorites_file)
        except Exception:
            pass  # Silently fail save, try next time

    def add_favorite(self, game_name: str, exe_name: str) -> None:
        """Add a game to favorites."""
        for fav in self.data["favorites"]:
            if fav["game_name"] == game_name and fav["exe_name"] == exe_name:
                return

        self.data["favorites"].append({
            "game_name": game_name,
            "exe_name": exe_name,
            "added_at": datetime.now().isoformat(),
        })
        self._save_data()

    def remove_favorite(self, game_name: str, exe_name: str) -> None:
        """Remove a game from favorites."""
        self.data["favorites"] = [
            fav for fav in self.data["favorites"]
            if not (fav["game_name"] == game_name and fav["exe_name"] == exe_name)
        ]
        self._save_data()

    def add_recent(self, game_name: str, exe_name: str) -> None:
        """Add a game to recent list."""
        self.data["recent"] = [
            rec for rec in self.data["recent"]
            if not (rec["game_name"] == game_name and rec["exe_name"] == exe_name)
        ]

        self.data["recent"].insert(0, {
            "game_name": game_name,
            "exe_name": exe_name,
            "last_used": datetime.now().isoformat(),
        })

        self.data["recent"] = self.data["recent"][:10]
        self._save_data()

    def get_favorites(self) -> List[Tuple[str, str]]:
        """Get all favorites."""
        return [(fav["game_name"], fav["exe_name"]) for fav in self.data["favorites"]]

    def get_recent(self) -> List[Tuple[str, str]]:
        """Get recent games."""
        return [(rec["game_name"], rec["exe_name"]) for rec in self.data["recent"]]

    def clear_favorites(self) -> None:
        """Clear all favorites."""
        self.data["favorites"] = []
        self._save_data()

    def clear_recent(self) -> None:
        """Clear all recent games."""
        self.data["recent"] = []
        self._save_data()
