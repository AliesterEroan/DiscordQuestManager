"""Handler for games that require specific folder paths for Discord detection."""

import json
import logging
import os
from typing import Dict, Optional

from core.path_resolver import get_data_dir, save_json_atomic, backup_file

logger = logging.getLogger(__name__)


class SpecialGamesHandler:
    """Manages games that require special folder structures for Discord detection."""
    
    def __init__(self):
        """Initialize the special games handler."""
        self.config_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "config",
            "special_games.json"
        )
        self.config = self._load_config()
        self.tracked_folders_file = os.path.join(get_data_dir(), "special_folders_registry.json")
        self.tracked_folders = self._load_tracked_folders()
    
    def _load_config(self) -> Dict:
        """Load the special games configuration."""
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Failed to load special games config: {e}")
            return {"special_games": {}, "steam_defaults": {}, "epic_defaults": {}}
    
    def _load_tracked_folders(self) -> Dict:
        """Load tracked special folders from registry."""
        try:
            if os.path.exists(self.tracked_folders_file):
                with open(self.tracked_folders_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            logger.error(f"Failed to load tracked folders: {e}")
        return {}
    
    def _save_tracked_folders(self) -> bool:
        """Save tracked special folders to registry with atomic write and backup."""
        try:
            # Create backup before saving
            backup_file(self.tracked_folders_file, max_backups=3)
        except Exception as e:
            logger.warning(f"Failed to create tracked folders backup: {e}")
        
        try:
            # Atomic write
            save_json_atomic(self.tracked_folders, self.tracked_folders_file)
            return True
        except Exception as e:
            logger.error(f"Failed to save tracked folders: {e}")
            return False
    
    def is_special_game(self, game_name: str) -> bool:
        """Check if a game requires special folder handling."""
        return game_name in self.config.get("special_games", {})
    
    def get_game_info(self, game_name: str) -> Optional[Dict]:
        """Get information about a special game."""
        return self.config.get("special_games", {}).get(game_name)
    
    def get_required_path(self, game_name: str, platform: str = "steam") -> Optional[str]:
        """
        Get the required folder path for a special game.
        
        Now creates folders inside Discord Quest Manager's data directory for easy cleanup.
        
        Args:
            game_name: Name of the game
            platform: Platform type (steam, epic, etc.)
        
        Returns:
            Full path where the game should be installed, or None if not a special game
        """
        game_info = self.get_game_info(game_name)
        if not game_info:
            return None
        
        # Use Discord Quest Manager's data directory
        data_dir = get_data_dir()
        special_games_dir = os.path.join(data_dir, "special_games")
        folder = game_info.get("folder", game_name.replace(" ", "_"))
        
        return os.path.join(special_games_dir, folder)
    
    def requires_manifest(self, game_name: str) -> bool:
        """Check if a game requires a Steam manifest file."""
        game_info = self.get_game_info(game_name)
        if not game_info:
            return False
        return game_info.get("manifest_required", False)
    
    def get_steam_appid(self, game_name: str) -> Optional[str]:
        """Get the Steam AppID for a game."""
        game_info = self.get_game_info(game_name)
        if not game_info:
            return None
        return game_info.get("appid")
    
    def create_folder_structure(self, game_name: str, base_path: Optional[str] = None) -> bool:
        """
        Create the required folder structure for a special game.
        
        Folders are created inside Discord Quest Manager's data directory for easy cleanup.
        
        Args:
            game_name: Name of the game
            base_path: Override base path (optional)
        
        Returns:
            True if successful, False otherwise
        """
        game_info = self.get_game_info(game_name)
        if not game_info:
            logger.warning(f"Game {game_name} is not in special games list")
            return False
        
        if base_path is None:
            base_path = self.get_required_path(game_name)
        
        if not base_path:
            logger.error(f"Could not determine required path for {game_name}")
            return False
        
        try:
            # Create the directory
            os.makedirs(base_path, exist_ok=True)
            
            # Track this folder for cleanup
            self.tracked_folders[game_name] = {
                "path": base_path,
                "created_at": str(os.path.getctime(base_path)),
                "manifest_required": self.requires_manifest(game_name)
            }
            self._save_tracked_folders()
            
            logger.info(f"Created folder structure for {game_name}: {base_path}")
            return True
        except Exception as e:
            logger.error(f"Failed to create folder structure for {game_name}: {e}")
            return False
    
    def create_steam_manifest(self, game_name: str, steam_path: Optional[str] = None) -> bool:
        """
        Create a fake Steam manifest file for a game.
        
        Now creates manifest inside Discord Quest Manager's data directory.
        
        Args:
            game_name: Name of the game
            steam_path: Override Steam path (optional)
        
        Returns:
            True if successful, False otherwise
        """
        game_info = self.get_game_info(game_name)
        if not game_info:
            logger.warning(f"Game {game_name} is not in special games list")
            return False
        
        if not self.requires_manifest(game_name):
            logger.info(f"Game {game_name} does not require a manifest")
            return True
        
        appid = self.get_steam_appid(game_name)
        if not appid:
            logger.error(f"No AppID found for {game_name}")
            return False
        
        # Use data directory for manifest storage
        data_dir = get_data_dir()
        steamapps_path = os.path.join(data_dir, "special_games", "steamapps")
        manifest_filename = f"appmanifest_{appid}.acf"
        manifest_path = os.path.join(steamapps_path, manifest_filename)
        
        # Create manifest content
        manifest_content = f'''"AppState"
{{
	"appid"		"{appid}"
	"universe"		"1"
	"LauncherPath"		"{data_dir.replace(chr(92), chr(92)+chr(92))}steam.exe"
	"name"		"{game_name}"
	"StateFlags"		"6"
	"installdir"		"{game_info.get('folder', game_name)}"
	"LastUpdated"		"1765561425"
	"LastPlayed"		"1765481714"
	"SizeOnDisk"		"59134564089"
	"StagingSize"		"0"
	"buildid"		"21157139"
	"LastOwner"		"{appid}"
	"DownloadType"		"4"
	"UpdateResult"		"0"
	"BytesToDownload"	"199982468"
	"BytesDownloaded"		"0"
	"BytesToStage"		"0"
	"BytesStaged"		"0"
	"TargetBuildID"		"21676404"
	"AutoUpdateBehavior"		"0"
	"AllowOtherDownloadsWhileRunning"		"0"
	"AllowDownloadsDuring gameplay"		"0"
	"InstalledOnSteam"		"1"
	"UpdatePaused"		"0"
	"Platform"		"1"
	"UserConfig"		"0"
	"UPID"		"{appid}"
}}'''
        
        try:
            # Ensure steamapps directory exists
            os.makedirs(steamapps_path, exist_ok=True)
            
            # Write manifest file
            with open(manifest_path, 'w', encoding='utf-8') as f:
                f.write(manifest_content)
            
            # Track manifest for cleanup
            if game_name in self.tracked_folders:
                self.tracked_folders[game_name]["manifest_path"] = manifest_path
                self._save_tracked_folders()
            
            logger.info(f"Created Steam manifest for {game_name}: {manifest_path}")
            return True
        except Exception as e:
            logger.error(f"Failed to create Steam manifest for {game_name}: {e}")
            return False
    
    def setup_game(self, game_name: str, steam_path: Optional[str] = None, 
                   exe_path: Optional[str] = None) -> Dict[str, bool]:
        """
        Complete setup for a special game (folders + manifest).
        
        Args:
            game_name: Name of the game
            steam_path: Override Steam path (optional)
            exe_path: Override EXE creation path (optional)
        
        Returns:
            Dictionary with setup results
        """
        results = {
            "folder_created": False,
            "manifest_created": False,
            "success": False
        }
        
        game_info = self.get_game_info(game_name)
        if not game_info:
            logger.warning(f"Game {game_name} is not in special games list")
            return results
        
        # Create folder structure
        folder_path = exe_path if exe_path else self.get_required_path(game_name)
        if folder_path:
            results["folder_created"] = self.create_folder_structure(game_name, folder_path)
        
        # Create manifest if required
        if self.requires_manifest(game_name):
            results["manifest_created"] = self.create_steam_manifest(game_name, steam_path)
        else:
            results["manifest_created"] = True  # Not required, so considered success
        
        results["success"] = results["folder_created"] and results["manifest_created"]
        
        if results["success"]:
            logger.info(f"Successfully set up {game_name}")
        else:
            logger.error(f"Failed to set up {game_name}")
        
        return results


# Singleton instance
_special_games_handler = None

def get_special_games_handler() -> SpecialGamesHandler:
    """Get the singleton instance of SpecialGamesHandler."""
    global _special_games_handler
    if _special_games_handler is None:
        _special_games_handler = SpecialGamesHandler()
    return _special_games_handler
