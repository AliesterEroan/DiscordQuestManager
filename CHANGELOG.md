# Changelog

All notable changes to Discord Quest Manager will be documented in this file.

## [1.2.1] - 2026-12-03

Reliability release. No new features; the app now installs and launches on a clean machine, and the destructive paths are narrowed.

### Fixed
- **The footer was already pushed at startup:** the progress bar kept Tk's default 378 px requested width and was packed before the Start button, so the window requested 1138 px for its 1024 px default and the 160 px button was drawn about 46 px wide with a clipped label. The button is packed first, the bar requests 120 px and expands into the rest; the footer now fits at 1024, 1100, 900 and the 800 px minimum size.
- **The window could restore off-screen:** a saved layout from a monitor that is no longer attached (or any position outside the desktop) was applied verbatim, leaving the app running but unreachable. The saved geometry is now clamped to the virtual desktop and re-centred when no part of the window would be reachable.
- **The footer jumped when a quest started:** the status line under the timer grows from "2 Quest Ready" to "● EMULATING: <exe>", and because the timer slot sized itself to that text, the progress bar shrank by ~299 px and the Start button moved. The slot now reserves a fixed 220 px and long status text is trimmed with an ellipsis, so the bar and button stay put.
- **The status line kept saying "EMULATING" after Stop:** only the timer was reset. Every stop path now restores the checked-row status ("N Quest Ready").
- **Update prompt crashed when a release had no `.exe` asset:** `ui/main_window_simple.py` used `GITHUB_RELEASES` without importing it, so the fallback branch raised `NameError`. The constant is now imported.
- **Settings dialog raised on non-numeric input:** the duration and "maximum simultaneous quests" fields are free-text entries, but Save/Apply/Save-&-Close and the unsaved-changes check parsed them with bare `int()`. Typing anything non-numeric raised `ValueError` (duration) or `TclError` (the `IntVar`-backed quest limit, on every keystroke). Both now read through a guarded helper, and the duration is clamped to at least 1 minute.
- **Tray countdown smeared:** each tick composited the new digits onto the previous frame. The manager keeps a pristine icon and redraws from it, and restores it when the quest stops so the last digits do not linger.
- **Start button could get stuck on "Stop All Quests":** a failed spawn left `quests_running` true with an empty manager dict, and `_stop_all_quests` returned early in that state. Rollback now removes the half-registered quest, `_stop_all_quests` always resets, and a failed multi-quest start returns the button to Start. The button label also uses the checked count instead of the whole queue.
- **Tk widgets touched from worker threads:** the database callback fired on the fetch thread and the update-check callback opened modals on the updater thread. Both are now marshalled onto the Tk main thread with `root.after(0, ...)`; tray menu callbacks are marshalled the same way.
- **Window layout never persisted in a frozen build:** the layout file lived next to `__file__`, which points inside PyInstaller's temporary `_MEIPASS`. It now lives in the user data folder alongside settings.
- **Window froze for ~0.25 s every 5 s:** `tasklist` ran synchronously on the Tk thread for the Discord status check. The check now runs on a worker thread and only paints the result on Tk.
- **Self-update helper was never executed:** a frozen build spawned `[sys.executable, script_path]`, which is the app exe, so the `.py` helper just relaunched the GUI. The updater now finds a real Python interpreter (`py`/`python`) and writes the helper into the writable data folder. The failure path no longer references unbound `current_exe`/`backup_path`. (The whole self-updater was later removed in this release — nothing in 1.2.1 called it; see Changed.)
- **`open_discord` never reached its protocol fallback:** the `%LocalAppData%`/`%ProgramFiles%` paths were passed unexpanded and `Popen` does not expand them; the first candidate "succeeded" even when missing. Paths are expanded and checked with `isfile` first.
- **A frozen `--noconsole` startup crash was silent:** `main.py` now logs the traceback and shows an error dialog with the log path instead of disappearing.
- **`auto_check_updates` default disagreed across the app:** it was missing from `SettingsManager` defaults and read with both `True` and `False` fallbacks. It is now a documented default of `True`.
- **Windowed build exited at startup:** the packaged `--noconsole` exe crashed with `RecursionError` before showing its window. `core/settings_manager.py` added a `StreamHandler` with no stream (a windowed build has no stdout/stderr), so every log record failed; logging's error handler then wrote to `sys.stderr`, which `core/logging_config.py` had replaced with a logger wrapper, which logged again. The console handler is now only created when a stream exists and `LoggerWriter` refuses to re-enter itself.
- **Log cleanup fought its own log files:** startup cleanup tried to delete `app.log` and `error.log` while the handlers had them open, producing a Windows sharing warning on every launch. Files in use are skipped.
- **Install failed on `tkinter`:** `requirements.txt` listed `tkinter`, which is part of CPython on Windows and is not published on PyPI, so `pip install -r requirements.txt` aborted. Removed, and `packaging` — previously missing from the file — is now listed.
- **Startup crash without `packaging`:** `core/update_manager.py` imported `packaging.version` at module level, so the app died with `ImportError` on any machine where it was not installed. The import is now guarded and falls back to a numeric tuple comparison.
- **Clean deleted whole folders:** `_clean_all_data` called `shutil.rmtree` on every queued game folder, including folders the user selected rather than ones the app created. It now asks for confirmation, deletes only the dummy executable the app wrote, and removes the folder only if that leaves it empty.
- **Desktop path ignored OneDrive redirection:** the "create folder on Desktop" action assumed `~/Desktop`. It now reads the real shell folder from the registry and falls back to `~/Desktop`, then `~/OneDrive/Desktop`.
- **Queue counter showed the wrong number:** the footer read `SELECTED: {total}` while the Start button acted on the checked rows only. It now reports the queued count and is labelled `QUEUED`.
- **Dummy window ground line:** the ground canvas was positioned at a fixed `y=130` and its line item was never stored, so `update_colors()` would raise `AttributeError` on a theme change. The reference is kept and the canvas tracks the cat image on resize.
- **Progress bar completion height:** the fill jumped to 8 px at 100% instead of the bar's 16 px.
- **Database status lost its game count after a quest stopped:** the count now lives on the status line (`Database Ready · 25,547 games`), but the quest-stop paths reset it to a bare `Database Ready`. They now rebuild the full text and keep the count.
- **Footer named a data folder the app was not using:** it printed the `data_folder_path` setting even when no `data_location.json` pointer existed and the app actually read `%APPDATA%`. It now prints the resolved folder (`get_data_dir()`).
- **A data-folder change could fail silently:** `data_location.json` is written next to the program, so a read-only install folder (for example `Program Files`) made the setting look applied while the next launch fell back to the default. The write now reports failure, logs the path and error, and the Settings dialog shows a warning instead of a bare `Applied!`.
- **Special-game setups never ran in the packaged build:** `build_scripts/build.py` passed only `discord.png`, `assets`, the theme JSON and `help.html` to `--add-data`, so the frozen app logged `Failed to load special games config: ... _MEI...\config\special_games.json` and `is_special_game()` returned `False` for all ten games (Fallout 4/76, ARC Raiders, GOALS, Marathon, Dragonheir, Ready or Not, Blue Archive, Marvel Rivals, Delta Force). `config/special_games.json` is now bundled; the archive contains the 10-entry file and the one-minute gate run logs no config error.
- **The dummy process used the wrong data folder when "Default EXE creation path" was set:** the dummy is a copy of the exe placed in that folder, and the pointer lookup is anchored next to the executable, so it fell back to `%APPDATA%` while the app used the configured folder. Its registry row was left orphaned on stop, its log lines split across two files, and it read a stale `settings.json`. The spawner now passes the resolved folder in `DQM_DATA_DIR`, which `get_data_dir()` honours first; the dummy also writes `log\dummy.log` so the two processes never rotate `app.log` at the same time.
- **The footer progress bar stayed full after the last quest stopped:** `_stop_quest` reset the timer, status line and button but never the bar, so it kept the last tick's 100%. It now calls `set_progress(0)` with the other resets.

### Changed
- **Duplicated indicators removed:** the sidebar equalizer animation, the separate `"{n:,} registered"` label, the `"QUEUED: n Games"` label and the centred `"0 Selected"` row are gone. The count is part of the database status line, and `0 Selected` sits right-aligned in the `TARGET EXECUTABLES` header, so the queue header is one row.
- **Quest-ready copy is pluralised:** `0 Quests Ready`, `1 Quest Ready`, `N Quests Ready` in the footer and after stopping.
- **Settings says folder changes need a restart:** a peach note under the System tab's current data path. The Quest tab's duplicate "Set how many quests can run at the same time" helper line is removed (the label carries `0 = unlimited`), path entries are taller, and the Updates status line no longer repeats the version shown above it.
- **Sidebar listboxes lost the default focus ring** (`highlightthickness=0`), which drew a light rectangle on the dark list.
- **Build no longer bundles numpy:** `build_scripts/build.py` passes `--exclude-module numpy`. Nothing imports it, but pygame's hook picked up the build interpreter's copy; the exe drops from 40,486,350 to about 29.3 MB (29,254,636 bytes on the final 1.2.1 build).
- **Settings validation runs at startup:** `SettingsManager.__init__` now calls `validate_settings()` and logs a warning when a loaded settings file is malformed. It reports only; loaded values are not rewritten.
- **Dead code removed:** a shadowed `_save_settings` in `ui/settings_dialog.py` and a shadowed `_on_theme_change_from_settings` in `ui/main_window_simple.py`. The live theme handler gained a re-entrancy guard so applying a theme cannot recurse through the settings dialog.
- **Dead code removed (full source audit):** `ui/about_dialog.py` (1.2.1 has no About window) and the self-updater it hosted — `UpdateManager.perform_update`/`download_update`/`install_update`/`_create_updater_script`/`_find_python_interpreter` and the synchronous `check_for_updates`; the module now only performs the release check and the callers open the release's `.exe` asset (or the releases page when it is absent). Also removed unreferenced methods: `Cleanup.get_target_directory`/`cleanup_special_games`, `Database.get_game_count`, `DiscordChecker.get_discord_status`, `DummyRegistry.get_dummy_info`, `FavoritesManager.is_favorite`, `QuestManager.get_quest_id`/`cleanup_fake_exe`, `SettingsManager.reset_to_defaults`, `SpecialGamesHandler.get_executable_name`/`get_all_special_games`/`get_setup_instructions`/`get_tracked_folders`/`cleanup_game`/`cleanup_all_games`, `ThemeManager.toggle_theme`/`get_available_themes`/`get_theme_toggle_icon`/`get_theme_toggle_text`, the no-op `SimpleMainWindow._on_footer_resize`, `IconHandler.load_animation`, `ProcessManager.get_active_process`/`get_all_processes`, `TrayManager.hide_window`/`update_tooltip`/`show_notification`, `core/color_utils.py` `adjust_brightness`/`hex_to_rgb`/`rgb_to_hex`/`is_valid_hex`/`lighten_color`, and `core/themes/__init__.py` `UI_ROLE_MAPPING`/`get_color_for_role`/`load_from_settings`, plus every import they kept alive. Exe: 29,266,616 → 29,253,657 bytes (29,254,636 after the gate fixes below).
- **Unused dependencies dropped:** `numpy` and `psutil` were listed in `requirements.txt` and the build script but never imported. Removed from both.
- **Test harness now passes and leaves the data folder alone:** `tests/debug_build.py` was checking modules this version never had (`ui/main_window`, `ui/pixel_progress_bar`, `ui/pixel_button`, `ui/progress_bar`, and `COLORS` imported from `config.constants`), asserted the wrong theme names (`dark`/`light` instead of the shipped `mocha`/`latte`), and removed fixed favourite/recent entries that the real favourites file no longer contained. It also ended every run — including a clean one — in an `EOFError` from `input()`, so a passing run reported as a crash. The checks now target the shipped modules, use per-run unique names, put every setting, favourite, recent entry and registry row back, and a non-interactive run exits with its result code. 83/83 pass with exit 0, and the `settings.json`, `favorites.json` and `dummy_registry.json` hashes are identical across two consecutive runs.

## [1.2.0] - 2026-10-27

### Added
- **Path Resolution System:** Centralized path resolution via `core/path_resolver.py`
- **Data Folder Migration:** Automatic migration of settings/favorites/registry when changing data folder location
- **Pointer File System:** `data_location.json` pointer file for tracking custom data folder location
- **EXE Path Override:** Proper support for custom EXE creation path setting
- **Logging Configuration:** Centralized logging setup in `core/logging_config.py`
- **Constants Centralization:** Moved hardcoded values to `config/constants.py` (cat animations, fonts, timing)
- **Special Games Handler:** New `core/special_games_handler.py` for automatic setup of games requiring folder structures
- **Special Games Config:** Added `config/special_games.json` with support for 10+ games (Fallout 4, ARC Raiders, etc.)
- **Auto-Update System:** Complete self-update system with automatic download, installation, and restart
- **Dynamic Version Display:** Version in main window now uses APP_VERSION from constants instead of hardcoded values
- **Special Games Cleanup:** Special games cleanup integrated into `core/cleanup.py` with tracking registry
- **Atomic Writes:** All JSON saves now use atomic write pattern to prevent corruption on crash
- **Backup System:** Automatic timestamped backups for all JSON files with rotation (max 3 backups)
- **Windows-Standard Data Location:** Default data location changed to `%APPDATA%\DiscordQuestManager` (with fallback)
- **Search Bar Placeholder:** Added "Search games..." placeholder text with focus handling
- **Data Folder Indicators:** Added clickable data folder path indicator in main window footer
- **Settings Data Path Indicator:** Added current data location display in settings dialog
- **Special Game Indicators:** Added star icon (⭐) for special games in queue with tooltips
- **Custom Folder Indicators:** Enhanced folder indicator with tooltip showing full path
- **Tooltip System:** Added tooltip helper function for hover information display
- **Discord Status Indicator:** Added dynamic circle indicator under app title showing Discord running status
- **Color Utility Functions:** Added `core/color_utils.py` with darken, lighten, and contrast functions
- **Theme-Aware Colors:** Replaced hardcoded colors with theme-aware dynamic colors in main window and settings dialog
- **Log Rotation:** Implemented automatic log rotation with RotatingFileHandler (5MB max, 5 backups for app.log)
- **Separate Error Log:** Errors now logged to dedicated error.log file for easier debugging
- **Log Cleanup:** Automatic cleanup of log files older than 30 days on application startup
- **PIL Noise Suppression:** Suppressed PIL/Pillow debug messages to reduce log noise
- **Sidebar Layout Robustness:** Fixed sidebar layout with fixed header/footer and scrollable middle section to prevent button crushing
- **Layout Assessment:** Created comprehensive layout assessment document (`docs/layout_assessment.md`) with UI/UX research and recommendations
- **Button Color Fixes:** Fixed button colors to match icon semantics (Clean: red for destructive, Settings: mauve for configuration)
- **Contrast Color Fixes:** Fixed wrong contrast colors in Apply and Save buttons (was using red instead of button color)
- **Sidebar Buttons Theme Switching:** Sidebar buttons now update colors correctly during theme changes
- **Button-Icon Color Assessment:** Created comprehensive assessment document (`docs/button_icon_color_assessment.md`)
- **Blinking Status Indicators:** Discord and Database status indicators now blink when service is unavailable (red circle blinks, solid green when available)
- **Header Icon Layout:** App icon and title now displayed side by side in the sidebar header for better visual presentation
- **Comprehensive Documentation:** Added three new documentation files:
  - `docs/known_errors.md` - Complete list of all errors encountered and their status
  - `docs/test_report.md` - Comprehensive test report with 24 test cases and results
  - `docs/translation_strings.md` - All user-facing text strings organized for translation support

### Fixed
- **Data Folder Location Setting:** Fixed bug where "Data folder location" setting didn't actually work
- **EXE Creation Path Setting:** Fixed bug where "Default EXE creation path" setting was ignored
- **Settings Persistence:** Settings now properly honor user-configured data folder location
- **Debug Log Location:** Debug log now lives in the same folder as settings.json
- **Print Statements:** Replaced 70+ debug print statements with proper logging
- **Duplicate Imports:** Removed 6 duplicate/inline imports across settings_dialog.py and dummy_window.py
- **Theme Loading:** Consolidated 4 duplicate theme loading blocks in settings_dialog.py
- **Syntax Errors:** Fixed 18 malformed logger calls in dummy_window.py
- **Start Button Lag:** UI no longer freezes when clicking Start (operations moved to background via root.after())
- **Stop Button Lag:** UI no longer freezes when clicking Stop (operations moved to background via root.after())
- **Dummy Cleanup:** Improved dummy executable cleanup with proper logging and error handling
- **Process Cleanup Order:** Process termination now happens before file operations to prevent file-in-use errors
- **Import Naming:** Fixed smooth_progress_bar import naming issue
- **Static Version Display:** Version number in main window now dynamically reads from APP_VERSION constant
- **Theme System Glitches:** Fixed recursive theme changes, UI freezing, and incomplete color updates
- **Settings Dialog Buttons:** Redesigned to use standard pattern (Apply, Save & Close, Cancel with confirmation)
- **Data Corruption Risk:** JSON saves now use atomic writes to prevent corruption if app crashes during save
- **Data Loss Risk:** Automatic backups created before all JSON saves with rotation to prevent data loss
- **Copyright Bar Theme Updates:** Fixed copyright bar leaving dark boxes when switching themes (now updates completely)
- **Latte Theme Text Visibility:** Fixed all text readability issues in Latte theme by using `colors["text"]` instead of `subtext0`/`subtext1`
- **Theme Selector Indicator:** Fixed Latte theme selector not showing selection dot (changed selectcolor to surface2 for better contrast)
- **Custom Colors Scrolling:** Fixed custom colors section only showing first 10 colors (now scrollable through all 26)
- **Apply Button Foreground:** Fixed Apply button using wrong contrast color (was red, now blue)
- **Settings Dialog Hardcoded Colors:** Fixed 10 hardcoded colors in Settings dialog to be theme-aware
- **Settings Dialog Hardcoded Fonts:** Replaced all hardcoded "Arial" fonts with centralized FONTS dict
- **Entry Field Caret Visibility:** Fixed entry field caret visibility in both themes (now uses theme-aware colors)
- **Listbox Expansion:** Fixed Favorites and Recent listboxes not expanding when window maximized (now uses fill="both" expand=True)
- **Checkbox/Radiobutton Text Visibility:** Fixed Settings dialog checkbox and radiobutton text readability in all themes
- **Tray Icon Path Resolution:** Fixed tray icon not loading when running as script (added project root to fallback chain)
- **Copyright Separator Line:** Fixed separator line visibility in Latte theme (changed from surface0 to surface1)
- **Theme Selector Indicator Latte:** Fixed theme selector indicator visibility in Latte (changed to surface2)
- **Blinking Animation Off-State:** Fixed blinking animation off-state color for better Latte visibility (changed to surface2)
- **Search Placeholder Color:** Fixed search placeholder color (now uses subtext0 for subtle appearance)
- **Empty State Text Color:** Fixed empty state text color (now uses subtext0 for subtle appearance)
- **NoneType Config Error:** Added comprehensive null checks and error suppression for theme switching errors (visual updates work correctly)

### Changed
- **main.py:** Updated to use `path_resolver.get_data_dir()` instead of hardcoded paths
- **settings_manager.py:** Integrated with path_resolver for proper data folder resolution; updated to use atomic writes and backups
- **settings_dialog.py:** Updated to use `path_resolver.get_data_dir()` for logging and ThemeManager for theme loading; redesigned button layout; added data folder path indicator; fixed all hardcoded colors and fonts
- **favorites_manager.py:** Updated to use `path_resolver.get_data_dir()` for data persistence; updated to use atomic writes and backups
- **dummy_registry.py:** Updated to use `path_resolver.get_data_dir()` for registry file; updated to use atomic writes and backups
- **special_games_handler.py:** Updated to use atomic writes and backups for tracked folders registry
- **path_resolver.py:** Added OS-standard application data location support; added atomic write and backup functions
- **dummy_window.py:** Updated to use ThemeManager, path_resolver, and centralized constants
- **cleanup.py:** Updated to use `path_resolver.get_exe_creation_dir()` and centralized constants
- **process_manager.py:** Added special games handler integration for automatic folder/manifest setup
- **smooth_button.py:** Added logging for error handling
- **main_window_simple.py:** Added logging, async start/stop operations, improved dummy cleanup, dynamic version display; added search bar placeholder; added data folder indicator; added special game indicators; added tooltip system; added blinking status indicators; fixed header icon layout; improved theme switching; added comprehensive null checks
- **main_window.py:** Dynamic version display
- **main_window_backup.py:** Dynamic version display
- **update_manager.py:** Added download_update(), install_update(), perform_update() methods for auto-update
- **about_dialog.py:** Added auto-update integration with progress feedback
- **theme_manager.py:** Added recursive change protection, error handling, and initial loading fix
- **smooth_progress_bar.py:** Added smooth_progress_bar alias for easier import
- **icon_handler.py:** Improved path resolution to check project root before falling back to Python installation directory
- **Architecture:** Improved path handling with centralized, override-aware path resolution
- **Data Persistence:** Modernized with atomic writes, automatic backups, and Windows-standard data location
- **Code Organization:** Moved experimental UI components to `ui/experimental/` folder
- **Code Cleanup:** Removed all `__pycache__` directories and temporary files
- **Code Cleanup:** Cleaned up all Python files - removed redundant comments, improved docstrings, consolidated imports
- **Documentation Cleanup:** Removed duplicate/outdated documentation files (.txt and .pdf duplicates)
- **Files Cleaned:** main.py, cleanup.py, favorites_manager.py, dummy_registry.py, quest_manager.py, search.py, timer.py, discord_checker.py, update_manager.py, process_manager.py, icon_handler.py, tray_manager.py, theme_manager.py, about_dialog.py, smooth_button.py, smooth_progress_bar.py, progress_bar.py, all theme files, all __init__.py files
- **Documentation Removed:** docs/DUMMY_WINDOW_IMPLEMENTATION_NOTES.txt, docs/UI_COMPONENTS.txt, docs/UI_COMPONENTS.pdf, docs/UI_COMPONENTS_AI.txt
- **Theme System:** Improved theme switching with better error handling and null checks
- **UI Layout:** Enhanced header layout with side-by-side icon and title

### Technical Details
- Added `core/path_resolver.py` for centralized path management
- Added `core/logging_config.py` for centralized logging configuration
- Updated `main.py` to use path_resolver for data directory resolution
- Updated `core/settings_manager.py` to use path_resolver and sync pointer file
- Added automatic file migration when changing data folder location
- Settings now include `exe_creation_path` and `data_folder_path` keys
- Constants now include cat animations, display names, font sizes, and timing values
- All modules now use proper logging instead of print statements
- Theme loading unified through ThemeManager across all UI components
- Auto-update system uses GitHub API, downloads to temp, creates backup, uses helper script for file replacement
- Async operations use root.after() to prevent UI lag during start/stop operations
- Special games folders created in data directory for safe cleanup and tracking
- Theme system uses flags to prevent recursive changes and async updates to prevent UI freeze
- Data persistence now uses atomic writes (temp file + os.replace) to prevent corruption
- All JSON saves create timestamped backups in `backups/` subdirectory with rotation (max 3)
- Default data location changed to Windows-standard `%APPDATA%\DiscordQuestManager` with fallback
- Search bar uses placeholder text with focus in/out handling for better UX
- Data folder path displayed in main window footer (clickable to open)
- Special games indicated with star icon and tooltip in queue
- Custom folders indicated with location icon and tooltip in queue
- Tooltip system provides hover information for folder and special game indicators
- Blinking status indicators use 500ms blink rate for Discord and Database status
- Header layout uses side-by-side icon and title with proper spacing
- Tray icon path resolution now checks: _MEIPASS → current file dir → project root → Python installation
- Theme switching now has comprehensive null checks and error suppression
- All text in Latte theme uses `colors["text"]` for high contrast
- Listboxes now expand vertically when window is maximized
- Custom colors section now supports scrolling through all 26 colors with mouse wheel binding

## [1.1.0] - 2026-08-06

### Added
- **Multi-Quest Support:** Queue and run multiple games simultaneously with configurable concurrency limits
- **Dynamic Theme System:** JSON-based theme system with Catppuccin Mocha (dark) and Latte (light) themes
- **Custom Theme Editor:** Built-in color picker for creating custom color schemes
- **Favorites & Recent History:** Save favorite games and track recently played executables
- **System Tray Integration:** Minimize to system tray with timer overlay and quick access controls
- **Animated Cat Characters:** 6 unique cat characters with multiple animations (run, walk, itch, stretch, sleep)
- **Cat Selection Settings:** Choose your preferred cat character for dummy windows
- **Debug Logging System:** Comprehensive debug logging to `dist/DiscordQuestManager-data/log/debug.log`
- **Interactive Help Guide:** Built-in HTML help documentation accessible from main window
- **Auto-Update Checking:** GitHub release checker to stay up-to-date with latest version
- **Layout Persistence:** Remembers window position, size, and sidebar width
- **Settings Dialog:** Comprehensive tabbed settings interface (Theme, Quest, System, Dummy, Updates & About)
- **Custom UI Components:** Smooth shaded vector buttons and progress bars with animations

### Fixed
- **Timer Display:** Timer now correctly shows selected custom duration instead of default 15:00
- **Progress Bar:** Progress bar updates properly for all quest states and multiple active quests
- **Recent/Favorites Double-Click:** Fixed issue where double-clicking recent items didn't add to queue
- **Equalizer Animation:** Fixed Tkinter canvas error when window closes during animation
- **Cat Animation Path Resolution:** Fixed PyInstaller path resolution using `sys._MEIPASS`
- **Radio Button Selection:** Fixed visual issue where all cat selection radio buttons appeared selected
- **Logging Recursion:** Fixed infinite recursion error in logging system by removing StreamHandler

### Changed
- **Architecture:** Enhanced modularity with dedicated settings and theme managers
- **UI Framework:** Migrated to simplified frame-based layout in main window
- **Asset Structure:** Reorganized cat animations to per-cat folder structure
- **Error Handling:** Improved error handling throughout the application
- **Build Process:** Updated PyInstaller build script with proper asset bundling

### Technical Details
- Added `core/settings_manager.py` for settings persistence
- Added `core/theme_manager.py` for theme loading and switching
- Added `core/favorites_manager.py` for favorites and recent history
- Added `core/dummy_registry.py` for tracking active dummy processes
- Added `core/discord_checker.py` for Discord process detection
- Added `utils/tray_manager.py` for system tray integration
- Added `ui/smooth_button.py` for custom button widget
- Added `ui/smooth_progress_bar.py` for custom progress bar widget
- Refactored `ui/main_window_simple.py` with improved layout and functionality
- Enhanced `ui/dummy_window.py` with animated cat characters
- Enhanced `ui/settings_dialog.py` with tabbed interface
- Updated `config/constants.py` with theme colors and new settings
- Updated build script to bundle help.html and cat animations

## [1.0.0] - Initial Release

### Features
- Game executable search using Discord's official detectable registry
- Customizable quest timer with preset durations
- Single quest execution with dummy window
- Basic settings configuration
- Clean dummies utility
- About dialog with version information
