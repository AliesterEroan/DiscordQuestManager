"""Centralized, override-aware path resolution.

Both "Default EXE creation path" and "Data folder location" (System tab,
see ui/settings_dialog.py) are meant to redirect where the app reads and
writes files. Confirmed straight from settings_dialog.py that the actual
setting keys are:

    exe_path_var  -> settings["exe_creation_path"]
    data_path_var -> settings["data_folder_path"]

(An earlier version of this module guessed "default_exe_creation_path"
and "data_folder_location" - those keys never existed, which is why
neither setting appeared to do anything.)

Every module that needs one of these paths should go through here
instead of hardcoding its own logic.
"""

import json
import logging
import os
import shutil
import sys

from config.constants import APP_DATA_FOLDER

logger = logging.getLogger(__name__)

EXE_PATH_SETTING_KEY = "exe_creation_path"
DATA_PATH_SETTING_KEY = "data_folder_path"

# Lives NEXT TO the default data folder (not inside it), because the
# whole point is to redirect where the data folder itself is - if the
# pointer lived inside the folder it's redirecting away from, relocating
# that folder would make the pointer impossible to find again.
_LOCATION_POINTER_FILENAME = "data_location.json"

# Set on the dummy process this app spawns. The dummy is a copy of the exe
# living in the EXE creation folder, so _default_base_dir() points at that
# folder (usually with no data_location.json) and it would read/write
# %APPDATA% instead of the folder the user configured.
DATA_DIR_ENV_VAR = "DQM_DATA_DIR"

# Files copied into a newly-configured data folder the first time it's
# used, so switching "Data folder location" doesn't look like it wiped
# out the user's settings/favorites/registry.
_MIGRATED_FILENAMES = ("settings.json", "dummy_registry.json", "favorites.json")


def _default_base_dir() -> str:
    """App/script directory - the anchor for all default (non-override) paths."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _default_data_dir() -> str:
    """Get OS-standard application data directory."""
    if sys.platform == 'win32':
        # Windows: Use %APPDATA%/DiscordQuestManager
        appdata = os.environ.get('APPDATA', os.path.expanduser('~'))
        app_data_dir = os.path.join(appdata, 'DiscordQuestManager')
    elif sys.platform == 'darwin':
        # macOS: ~/Library/Application Support/DiscordQuestManager
        home = os.path.expanduser('~')
        app_data_dir = os.path.join(home, 'Library', 'Application Support', 'DiscordQuestManager')
    else:
        # Linux: ~/.config/DiscordQuestManager
        home = os.path.expanduser('~')
        app_data_dir = os.path.join(home, '.config', 'DiscordQuestManager')
    
    # Fallback to app directory if OS-standard location fails
    if not os.path.exists(app_data_dir):
        try:
            os.makedirs(app_data_dir, exist_ok=True)
        except OSError:
            return os.path.join(_default_base_dir(), APP_DATA_FOLDER)
    
    return app_data_dir




def _pointer_file_path() -> str:
    return os.path.join(_default_base_dir(), _LOCATION_POINTER_FILENAME)


def _migrate_into(dest_dir: str) -> None:
    source_dir = _default_data_dir()
    if os.path.abspath(source_dir) == os.path.abspath(dest_dir):
        return
    for filename in _MIGRATED_FILENAMES:
        dest_path = os.path.join(dest_dir, filename)
        source_path = os.path.join(source_dir, filename)
        if not os.path.exists(dest_path) and os.path.exists(source_path):
            try:
                shutil.copy2(source_path, dest_path)
            except OSError:
                pass


def get_data_dir() -> str:
    """Folder where settings.json, dummy_registry.json, favorites.json,
    etc. should live, honoring a "Data folder location" override once
    one has been saved (see sync_data_dir_pointer).
    """
    override = os.environ.get(DATA_DIR_ENV_VAR, "").strip()
    if override:
        try:
            os.makedirs(override, exist_ok=True)
        except OSError:
            pass
        else:
            return override

    pointer = _pointer_file_path()
    if os.path.exists(pointer):
        try:
            with open(pointer, "r") as f:
                custom = (json.load(f).get(DATA_PATH_SETTING_KEY) or "").strip()
            if custom:
                os.makedirs(custom, exist_ok=True)
                _migrate_into(custom)
                return custom
        except (IOError, json.JSONDecodeError, OSError):
            pass  # fall through to default below

    default_dir = _default_data_dir()
    os.makedirs(default_dir, exist_ok=True)
    return default_dir


def sync_data_dir_pointer(path: str) -> bool:
    """Keep the pointer file in sync with the "data_folder_path" setting.

    Call this every time settings are actually written to disk. It's
    hooked into SettingsManager._save_settings() (not .set()) so it
    still works even if the settings dialog's save handler updates the
    settings dict in bulk instead of calling .set() per key.

    Returns True when the pointer now reflects the setting, False when
    the write failed (for example an install under Program Files, where
    the exe folder is read-only).
    """
    pointer = _pointer_file_path()
    path = (path or "").strip()
    try:
        if path:
            # Atomic write
            temp_path = pointer + '.tmp'
            with open(temp_path, 'w') as f:
                json.dump({DATA_PATH_SETTING_KEY: path}, f, indent=2)
            os.replace(temp_path, pointer)
        elif os.path.exists(pointer):
            os.remove(pointer)  # empty value == "use default" again
    except OSError as exc:
        logger.warning(
            "Could not write %s (%s); the data folder override will not survive a restart.",
            pointer, exc,
        )
        return False
    return True


def save_json_atomic(data: dict, path: str) -> None:
    """Save JSON data atomically to prevent corruption on crash."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    
    # Write to temporary file first
    temp_path = path + '.tmp'
    with open(temp_path, 'w') as f:
        json.dump(data, f, indent=2)
    
    # Atomic rename (this is atomic on most filesystems)
    os.replace(temp_path, path)


def backup_file(path: str, max_backups: int = 3) -> None:
    """Create backup of a file before saving."""
    if not os.path.exists(path):
        return
    
    backup_dir = os.path.join(os.path.dirname(path), 'backups')
    os.makedirs(backup_dir, exist_ok=True)
    
    base_name = os.path.basename(path)
    timestamp = os.path.getmtime(path)
    backup_name = f"{base_name}.{timestamp}.backup"
    backup_path = os.path.join(backup_dir, backup_name)
    
    shutil.copy2(path, backup_path)
    
    # Clean up old backups (keep only max_backups)
    backups = sorted(
        [f for f in os.listdir(backup_dir) if f.startswith(base_name) and f.endswith('.backup')],
        key=lambda x: os.path.getmtime(os.path.join(backup_dir, x))
    )
    
    while len(backups) > max_backups:
        old_backup = backups.pop(0)
        os.remove(os.path.join(backup_dir, old_backup))


def get_exe_creation_dir(settings_manager) -> str:
    """Folder dummy executables should be created in / cleaned from.

    No bootstrap problem here (unlike get_data_dir) since settings.json
    is already loadable by the time anyone asks for this - just read it
    live off whatever SettingsManager instance is passed in.
    """
    custom = (settings_manager.get(EXE_PATH_SETTING_KEY, "") or "").strip()
    if custom:
        try:
            os.makedirs(custom, exist_ok=True)
            return custom
        except OSError:
            pass  # invalid/unwritable path -> fall back to default
    return _default_base_dir()
