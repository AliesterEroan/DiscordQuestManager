"""Quest lifecycle management for Discord Quest Manager."""

import os
import sys
from typing import Optional, Tuple, Callable


class QuestManager:
    """Manages quest state and lifecycle."""

    def __init__(self, quest_id: str = "default", custom_data_dir: Optional[str] = None):
        self.quest_id = quest_id
        self.is_running = False
        self.selected_game: Optional[Tuple[str, str]] = None
        self.fake_exe_path: Optional[str] = None
        self.on_start_callback: Optional[Callable] = None
        self.on_stop_callback: Optional[Callable] = None
        self.custom_duration: Optional[int] = None
        self.custom_data_dir = custom_data_dir

    def set_selected_game(self, game_name: str, exe_name: str) -> None:
        """Set the currently selected game."""
        self.selected_game = (game_name, exe_name)

    def get_selected_game(self) -> Optional[Tuple[str, str]]:
        """Get the currently selected game."""
        return self.selected_game

    def set_custom_duration(self, duration_minutes: int) -> None:
        """Set custom duration for this quest."""
        self.custom_duration = duration_minutes

    def get_custom_duration(self) -> Optional[int]:
        """Get custom duration for this quest."""
        return self.custom_duration

    def start_quest(self) -> bool:
        """Start the quest."""
        if self.is_running:
            return False

        if not self.selected_game:
            return False

        self.is_running = True
        if self.on_start_callback:
            self.on_start_callback()
        return True

    def stop_quest(self) -> None:
        """Stop the quest."""
        if not self.is_running:
            return

        self.is_running = False
        if self.on_stop_callback:
            self.on_stop_callback()

    def get_exe_name(self) -> Optional[str]:
        """Get the executable name of the selected game.
        
        Returns:
            Executable name or None
        """
        if not self.selected_game:
            return None
        return self.selected_game[1]

    def set_fake_exe_path(self, path: str) -> None:
        """Set the path to the fake executable.
        
        Args:
            path: Path to the fake executable
        """
        self.fake_exe_path = path

    def get_fake_exe_path(self) -> Optional[str]:
        """Get the path to the fake executable.
        
        Returns:
            Path to fake executable or None
        """
        return self.fake_exe_path

    def get_base_directory(self) -> str:
        """Get the base directory for the application.

        Returns:
            Base directory path
        """
        if self.custom_data_dir:
            return self.custom_data_dir
        if getattr(sys, "frozen", False):
            return os.path.dirname(sys.executable)
        # quest_manager.py lives in core/; project root is one level up
        return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
