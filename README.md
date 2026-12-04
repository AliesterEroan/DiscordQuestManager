# 🎮 Discord Quest Manager v1.2.1

<div align="center">
  <img src="assets/icon.png" alt="Discord Quest Manager icon" width="128">
</div>

![Version](https://img.shields.io/badge/version-1.2.1-blue.svg) ![Architecture](https://img.shields.io/badge/architecture-modular-success.svg) ![Python](https://img.shields.io/badge/python-3.10+-yellow.svg) ![UI](https://img.shields.io/badge/UI-Tkinter-informational.svg)

> A feature-rich Windows desktop utility built with Python & Tkinter that emulates game executable processes to help complete Discord Quests automatically. v1.2.0 added configurable data locations, special-game folder setup, a self-update system, and hardened data persistence on top of v1.1.0. v1.2.1 is a reliability release: it fixes a broken dependency list, a startup crash on machines without `packaging`, a Clean action that deleted whole folders, Desktop-path detection on OneDrive-redirected profiles, special-game setup in the packaged build, the dummy process's data folder, and the footer progress reset.

---

## 📜 Table of Contents

- [✨ Features](#-features)
- [🚀 Installation](#-installation)
- [📖 Usage](#-usage)
- [⚙️ Settings](#-settings)
- [🏗️ Architecture](#-architecture)
- [🛠️ Technologies Used](#-technologies-used)
- [⚠️ Limitations](#-limitations)
- [📜 License](#-license)
- [🙏 Acknowledgments](#-acknowledgments)
- [📧 Contact](#-contact)

---

## ✨ Features

### Quest Management
- **Game executable search** — queries Discord's official detectable registry and filters for Windows `.exe` names.
- **Customizable quest timer** — countdown with preset or custom durations; correctly reflects the selected duration.
- **Multi-quest support** — queue and run multiple games simultaneously with a configurable concurrency limit.
- **Favorites & recent history** — save favorite games and quickly re-run recently used executables.
- **Special games handler** — games that need specific folder structures (e.g. Steam/Epic titles like Fallout 4, ARC Raiders) get their folders and fake Steam `.acf` manifests created automatically at quest start; tracked in `config/special_games.json` (10+ games covered).

### UI & Customization
- **Dynamic theme system** — Catppuccin Mocha (dark), Latte (light), or custom themes via the integrated color picker; JSON themes under `core/themes/`.
- **Animated cat characters** — dummy windows show one of 6 animated cats (run, walk, itch, stretch, sleep); selectable in settings.
- **Status indicators** — Discord and database status shown as colored circles under the title; they blink red when a service is unavailable.
- **Tooltips & indicators** — hover tooltips, clickable data-folder indicator in the footer, star icons for special games, search-bar placeholder text.
- **Layout persistence** — window geometry and sidebar width restored on startup.
- **Theme-aware UI** — colors centralized (`core/color_utils.py`); fixed contrast/readability issues in both themes.

### System & Data
- **Configurable data location** — default is now the Windows-standard `%APPDATA%\DiscordQuestManager` (with fallback); a custom folder can be set in settings and is tracked via a `data_location.json` pointer file, with automatic migration of settings/favorites/registry.
- **Custom EXE creation path** — choose where dummy executables are written.
- **Atomic writes + backups** — all JSON saves are atomic, with automatic timestamped backups (max 3) to prevent corruption/data loss on crash.
- **Logging** — centralized logging (`core/logging_config.py`) to the data dir; `app.log` rotates at 5 MB (5 backups), errors go to a separate `error.log`, and logs older than 30 days are cleaned on startup.
- **System tray** — minimize to tray with status overlay and start/stop/quit controls.
- **Clean Dummies utility** — one-click removal of orphaned dummy executables plus the folders added with the queue's folder button (a folder that still holds user files is kept).
- **Discord auto-open** — prompts to launch Discord if it isn't running.
- **Update check** — compares the build against GitHub releases and opens the release's `.exe` download (or the releases page when the asset is absent) if a newer version exists (`core/update_manager.py`).
- **Built-in help** — `help.html` documentation accessible from the main window.

---

## 🚀 Installation

### Prerequisites
- Windows (relies on `.exe` processes and Discord's Windows detection)
- Python 3.10+ with `tkinter`
- Discord running for quest completion
- Asset folders `assets/` (icons) and `assets/animations/cat/` (cat animations) must be present

### Steps
1. Get the code:
   ```bash
   git clone https://github.com/AliesterEroan/DiscordQuestManager.git
   cd DiscordQuestManager/version\ 1.2.1
   ```
   Or download the latest `.exe` release from the project's [GitHub releases](https://github.com/AliesterEroan/DiscordQuestManager/releases) — no Python needed.
2. Install dependencies (development mode only):
   ```bash
   pip install -r requirements.txt
   ```
   `tkinter` is part of CPython on Windows and is not installed through pip.
3. Run:
   ```bash
   python main.py
   ```

### Building a Standalone Executable
```bash
pip install -r requirements.txt
python build_scripts/build.py
```
The compiled binary is written to `dist/` (build script lives in `build_scripts/` in this release).

---

## 📖 Usage

### Run quests
1. Open the app and wait for the game database to load (Discord's detectable registry).
2. Search for a game — special games show a ⭐ and get folder/manifest setup automatically when the quest starts.
3. Add games to the queue (favorites/recent lists or double-click) and press **Start**. Dummy executables spawn up to your concurrency limit, each with a themed dummy window, animated cat, and countdown.
4. **Stop** ends running quests; **Clean** removes leftover dummy files/folders. Minimize to the system tray to keep quests running.

### Manage data location
- Settings → data folder location: pick a custom directory. The app migrates `settings.json`, favorites, and the dummy registry automatically and writes a `data_location.json` pointer file so the location survives reinstalls.

### Update
- Settings → About → **Check for Updates** queries the GitHub releases API. A newer version is reported in the dialog (or with a prompt at startup when auto-check is on) and opens the release's `.exe` download (the releases page when the asset is missing); the app does not install it for you.

---

## ⚙️ Settings

Persisted via `core/settings_manager.py` to `settings.json` in the resolved data directory (`%APPDATA%\DiscordQuestManager` by default, or the custom folder). Includes:

- **Theme** — `mocha` (default), `latte`, or `custom`.
- **Quest** — default/custom duration in minutes, remember-duration toggle, multi-quest concurrency limit (`0` = unlimited).
- **System** — minimize to tray, auto-clean on exit, Discord auto-open prompt, auto-check updates.
- **Dummy** — cat character selection (6 cats), dummy window alarm sound/volume.
- **Paths** — data folder location, default EXE creation path.
- **Custom colors** — per-element overrides for the custom theme (all 26 colors, scrollable).

Window layout persists in `layout_config.json` inside the data folder (`%APPDATA%\DiscordQuestManager` by default), so it survives a frozen build restart.

---

## 🏗️ Architecture

```text
version 1.2.1/
├── main.py                     # Entry point; logging setup, path resolution, UI wiring
├── build_scripts/build.py      # PyInstaller packaging script
├── discord.png / app_icon.ico  # App icon assets
├── help.html                   # Built-in help guide
├── data_location.json          # Pointer file for custom data folder (runtime)
├── config/
│   ├── constants.py            # APP_VERSION, colors, fonts, timing, cat animation maps
│   ├── layout_config.json      # Legacy layout file (new saves go to the data folder)
│   └── special_games.json      # Games needing folder structures (Steam/Epic, 10+ entries)
├── core/
│   ├── database.py             # Discord detectable-games API fetch + cache
│   ├── search.py               # Game search (.exe filter, dedup)
│   ├── quest_manager.py        # Quest lifecycle (start/stop/process)
│   ├── timer.py                # Countdown timer logic
│   ├── cleanup.py              # Dummy + special-game cleanup
│   ├── settings_manager.py     # Settings persistence (atomic writes + backups)
│   ├── theme_manager.py        # Theme load/switch, custom themes
│   ├── favorites_manager.py    # Favorites + recent history
│   ├── dummy_registry.py       # Active dummy process tracking
│   ├── discord_checker.py      # Discord process detection / auto-open
│   ├── path_resolver.py        # Centralized data/EXE path resolution + migration
│   ├── logging_config.py       # Centralized logging, rotation, LoggerWriter
│   ├── special_games_handler.py# Folder/manifest setup for special games
│   ├── update_manager.py       # GitHub release check (update prompt opens the releases page)
│   ├── color_utils.py          # darken/contrast color helpers
│   └── themes/                 # mocha.json, latte.json, custom.json + theme modules
├── ui/
│   ├── main_window_simple.py   # Main window (active): search, queue, timer, footer
│   ├── dummy_window.py         # Emulated game window + animated cats
│   ├── settings_dialog.py      # Tabbed settings dialog
│   ├── smooth_button.py        # Themed vector button
│   └── smooth_progress_bar.py  # Themed animated progress bar
├── utils/
│   ├── icon_handler.py         # Icon/GIF loading with theme + packaged fallbacks
│   ├── process_manager.py      # Subprocess spawn/terminate + special-games hook
│   └── tray_manager.py         # System tray icon, overlay, quick actions
├── tools/icon_maker.py         # Icon generation utility
├── tests/debug_build.py        # 83-check self-test (exits non-zero on failure)
└── docs/                       # guides/, reports/, assessments/ (detection guide, test report, etc.)
```

### Component Overview
- **`core/path_resolver.py`** — single source of truth for data dir and EXE creation dir; honors `data_location.json`, migrates JSON state on change.
- **`core/special_games_handler.py`** — reads `config/special_games.json`, creates required folder trees and fake Steam manifests before a special game's dummy process starts.
- **`core/update_manager.py`** — polls `api.github.com/repos/AliesterEroan/DiscordQuestManager/releases/latest`, compares versions via `packaging`, and hands the `.exe` asset link (or the releases page) to the browser.
- **`ui/main_window_simple.py`** — the only main window in this snapshot: search bar with placeholder, favorites/recent, queue with special-game stars, timer, progress bar, blinking status indicators, clickable data-folder footer.

### Data Flow
1. Startup → `main.py` → `logging_config.setup_logging` → `path_resolver.get_data_dir` (respects pointer file) → `settings_manager`/`favorites_manager`/`dummy_registry` load JSON (atomic reads) → theme applied → main window shown.
2. Search → `core/database.py` (Discord registry, background thread) → `core/search.py` → UI lists.
3. Start → `quest_manager` → `special_games_handler` (if applicable) → `process_manager` spawns dummy exe → `dummy_window` + `timer` per quest → Discord detects the process name.
4. Settings save → atomic write + timestamped backup → `path_resolver` syncs pointer file if data location changed.
5. Update check → `update_manager` → GitHub API → version compare → release page opened in the browser.

---

## 🛠️ Technologies Used

### Core
- **Python 3.10+** - runtime.
- **Tkinter** — UI toolkit (standard library); custom-drawn buttons/progress bars on `tk.Canvas`.
- **Pillow** — image/GIF handling for icons and cat animations.

### System & Packaging
- **pystray** — system tray integration.
- **packaging** — version comparison in the update manager. Optional: the app falls back to a tuple comparison when it is missing.
- **PyInstaller** — standalone `.exe` builds.
- **Discord detectable-apps API** — public game registry for search.
- **GitHub Releases API** — update checking and `.exe` downloads.

---

## ⚠️ Limitations

### Platform / Behavior
- **Windows-only** — Discord game detection and `.exe` handling are Windows-specific.
- **Discord must be running** — quests complete only while Discord observes the dummy process.
- **Dummy executables and special-game folders touch disk** — created in the app dir or the configured EXE path; Clean removes them, but an unclean exit can leave orphans.
- **Special games are config-listed** — only games in `config/special_games.json` get automatic folder/manifest setup; others may fail detection if Discord requires a specific structure.
- **Updates are manual** — the app compares versions and opens the release page; downloading and replacing the `.exe` is left to the user.
- **Special-game manifests are written into the data folder** — the `.acf` files that special-game setup creates are fake Steam app manifests. They are confined to the app's own data folder, never a real Steam library, but they do exist on disk until Clean removes them.

### Data / Reliability
- **JSON-file storage** — settings/favorites/registry are JSON files; atomic writes + 3 backups mitigate but don't eliminate corruption risk (no real database).
- **Asset-dependent** — missing `assets/` or cat folders degrade icons/animations.

### Testing Limitations
- **What a clone can re-check**: `pip install` deps, `python main.py` on Windows, theme switching, settings/data-folder migration, Clean utility, log rotation files.
- **What a clone cannot re-check**: actual Discord quest crediting (needs logged-in Discord + live quest), tray behavior off-Windows, and the update check end-to-end (needs a published release newer than the build).
- **Automated tests**: `tests/debug_build.py` runs 83 self-checks (imports, managers, widgets) and exits non-zero on failure; there is no pytest suite. `docs/reports/test_report.md` documents 24 manual test cases from the release process.

---

## 📜 License

Discord Quest Manager is distributed under a custom license — see [LICENSE](LICENSE) for the full terms.

**Copyright © 2026 Aliester Eroan.**

In short: free for personal and educational use, modification allowed for your own use, and code study encouraged — but **no commercial use without explicit permission**, no claiming the software as your own, and the copyright notice must not be removed. The software is provided "as is" without warranty.

---

## 🙏 Acknowledgments

- **[Catppuccin](https://github.com/catppuccin/catppuccin)** — Mocha and Latte color palettes used by the theme system.
- **Discord** — detectable-apps registry API that powers game search.
- **PyInstaller** — packaging tool for standalone executables.

---

## 📧 Contact

- **GitHub**: [AliesterEroan](https://github.com/AliesterEroan)
- **Project**: [DiscordQuestManager](https://github.com/AliesterEroan/DiscordQuestManager)
- **Issues**: [Create an issue](https://github.com/AliesterEroan/DiscordQuestManager/issues)

---

*Author: AliesterEroan*
