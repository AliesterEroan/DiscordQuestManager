"""Theme management for Discord Quest Manager."""

import json
import logging
import os
from typing import Dict, Callable, Optional

from utils.icon_handler import IconHandler

logger = logging.getLogger(__name__)


class ThemeManager:
    """Manages theme switching and color management using JSON files."""

    def __init__(self):
        self.current_theme = "mocha"
        self.colors = {}
        self.on_theme_change_callback: Optional[Callable] = None
        self.icon_handler = IconHandler()
        self.themes_dir = os.path.join(os.path.dirname(__file__), "themes")
        self._is_changing = False  # Prevent recursive theme changes
        # Load initial theme
        self.colors = self._load_theme_from_json("mocha")

    def _load_theme_from_json(self, theme_name: str) -> Dict[str, str]:
        """Load theme colors from JSON file."""
        theme_file = os.path.join(self.themes_dir, f"{theme_name}.json")

        if not os.path.exists(theme_file):
            logger.warning(f"Theme file not found: {theme_file}, falling back to mocha")
            theme_file = os.path.join(self.themes_dir, "mocha.json")

        try:
            with open(theme_file, "r") as f:
                theme_data = json.load(f)
                colors = theme_data.get("colors", {})
                logger.info(f"Loaded {len(colors)} colors from {theme_name}.json")
                return colors
        except Exception as e:
            logger.error(f"Failed to load theme from {theme_file}: {e}")
            return self._load_theme_from_json("mocha")

    def set_theme(self, theme: str, custom_colors: Optional[Dict[str, str]] = None) -> None:
        """Set the current theme with protection against recursive changes."""
        # Prevent recursive theme changes
        if self._is_changing:
            logger.warning("Theme change already in progress, ignoring")
            return
        
        self._is_changing = True
        logger.info(f"set_theme called with theme: {theme}, custom_colors: {custom_colors is not None}")

        try:
            if theme == "custom" and custom_colors:
                logger.info(f"Setting custom theme with {len(custom_colors)} colors")
                self.current_theme = "custom"
                self.colors = custom_colors.copy()
                self._save_custom_theme(custom_colors)
            elif theme == "custom":
                logger.info("Loading custom theme from JSON file")
                self.current_theme = "custom"
                self.colors = self._load_theme_from_json("custom")
            else:
                logger.info(f"Setting built-in theme: {theme}")
                self.current_theme = theme
                self.colors = self._load_theme_from_json(theme)

            logger.info(f"Theme set to: {self.current_theme} with {len(self.colors)} colors")

            if self.on_theme_change_callback:
                logger.info("Calling theme change callback")
                try:
                    self.on_theme_change_callback(self.current_theme)
                except Exception as e:
                    logger.error(f"Theme change callback failed: {e}")
            else:
                logger.warning("No theme change callback registered")
        finally:
            self._is_changing = False

    def _save_custom_theme(self, colors: Dict[str, str]) -> None:
        """Save custom theme colors to JSON file."""
        custom_file = os.path.join(self.themes_dir, "custom.json")
        theme_data = {
            "theme_name": "custom",
            "display_name": "Catppuccin Frappé",
            "colors": colors
        }

        try:
            with open(custom_file, "w") as f:
                json.dump(theme_data, f, indent=2)
            logger.info(f"Saved custom theme to {custom_file}")
        except Exception as e:
            logger.error(f"Failed to save custom theme: {e}")

    def get_theme(self) -> str:
        """Get the current theme name."""
        return self.current_theme

    def get_colors(self) -> Dict[str, str]:
        """Get the current color palette."""
        return self.colors.copy()

    def get_current_colors(self) -> Dict[str, str]:
        """Get the current color palette (alias for get_colors)."""
        return self.colors.copy()

    def set_on_theme_change(self, callback: Callable) -> None:
        """Set callback for theme changes."""
        self.on_theme_change_callback = callback
