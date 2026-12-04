# UI Reference: Discord Quest Manager v1.2.1 (Python/Tkinter)

Describes the shipped v1.2.1 UI as implemented in code. This is the lookup source for the Rust rebuild:
same design areas, same names, same strings. Where older docs in `docs/assessments/` disagree with this
page, this page wins (see [Stale documents](#stale-documents)). `version 1.2.0/` stays frozen as the
parity baseline; v1.2.1 differs only by the fixes listed in `CHANGELOG.md`.

All file paths and line numbers are relative to `version 1.2.1/`. Verified against source 2026-12-03.

## Windows

| Window | Source | Title | Size | Resizable | Modal | Notes |
|---|---|---|---|---|---|---|
| Main | `ui/main_window_simple.py:38` (`SimpleMainWindow`) | `"Discord Quest Manager"` (`APP_NAME`, `config/constants.py:102`) | 1024×768, min 800×600 (`:161-163`) | Yes | No | Position/size restored from `config/layout_config.json` (`:989-1001`); no centering code |
| Settings | `ui/settings_dialog.py` | `"Discord Quest Manager - Settings"` (`:48`) | 420×700 (`:49`; height hardcoded, `WINDOW["settings_height"]=520` in `constants.py:13` is unused) | No | Yes (`grab_set`) | Screen-centered (`:56-59`), draggable by mouse (`:1551-1560`) |
| Dummy game | `ui/dummy_window.py` | The game exe name (`:128`) | 380×400 (`constants.py:8-9`) | No | No | Separate process (`--dummy-mode`); topmost for first 500 ms then released (`:134-135`) |

There is no separate About window in 1.2.1; version, releases link and the update check live on the
Settings → About tab (`ui/settings_dialog.py:1370-1566`).

## Design tokens

### Fonts

Base family `"Segoe UI"` (`FONT_NAME`, `config/constants.py:56`). No external fonts. The `FONTS` dict
(`constants.py:58-99`) defines every named style:

| Key | Spec | Used for |
|---|---|---|
| `app_title` | 12 bold | Sidebar app title |
| `section_title` | 11 bold | Panel titles |
| `badge` | 9 bold | Counter badges, quest status |
| `item_label` | 11 | Queue items, dropdown rows |
| `body_small` | 9 | Helper/placeholder subtext |
| `button` | 10 bold | Buttons |
| `footer` | 8 | Credits, version |
| `timer` | 14 bold | Main timer readout |
| `header` | 11 bold | Legacy alias |
| `status` | 9 italic | Status labels |
| `label` | 11 bold | Favorites/Recent headers |
| `entry` | 10 | Search entry |
| `listbox` | 10 | Favorites/Recent lists |
| `button_small` | 9 bold | Unused (was the About dialog button) |
| `about_title` | 12 bold | Unused (was the About dialog app name) |
| `about_version` | 10 italic | Unused (was the About dialog version line) |
| `about_text` | 10 | Unused (was the About dialog body) |
| `pixel_timer` / `pixel_timer_small` | 14 bold / 11 bold | Legacy aliases (no pixel font remains) |
| `card_title` | 11 bold | `"TARGET EXECUTABLES"` header |
| `empty_state` | 10 bold | `"NO GAMES ADDED"` |
| `dropdown` | 11 | Dropdown rows |
| `body` | 10 | Queue game labels |

Hardcoded exceptions (not in `FONTS`):

| Where | Font | Source |
|---|---|---|
| Dummy cat name | Comic Sans MS 14 bold | `constants.py:133-134`, `dummy_window.py:163-181` |
| Dummy emoji fallback | Arial 48 | `constants.py:136-137` |
| Dummy exe label | Arial 8 | `dummy_window.py:286-305` |
| Dummy telemetry | Segoe UI 14 bold | `dummy_window.py:337` |
| Search dropdown rows | Segoe UI 9 bold (name) / 8 (exe) | `main_window_simple.py:1142-1157` |
| Discord status text | Segoe UI 8 | `main_window_simple.py:248-255` |
| Settings About title | Arial 14 bold | `settings_dialog.py:1356-1358` |
| Tray timer overlay | arial.ttf 18 bold | `utils/tray_manager.py:86-91` |
| Smooth button text | Segoe UI 10 bold | `ui/smooth_button.py:121-126` |

### Colors

26 color keys, defined in `core/themes/mocha.json:32-59` (same key set in `latte.json` and
`core/themes/custom_theme.py`). Roles come from `color_descriptions` (`mocha.json:4-31`):

| Key | Mocha hex | Role |
|---|---|---|
| `base` | `#1e1e2e` | Main background |
| `mantle` | `#181825` | Sidebar/card background |
| `surface` | `#313244` | Secondary surface |
| `surface0` | `#45475a` | Input background |
| `surface1` | `#585b70` | Border color |
| `surface2` | `#45475a` | Hover state (mocha quirk: identical to `surface0`; latte uses `#acb0be`) |
| `text` | `#cdd6f4` | Primary text |
| `subtext0` | `#a6adc8` | Secondary text |
| `subtext1` | `#bac2de` | Tertiary text |
| `overlay0` | `#6c7086` | Overlay level 0 |
| `overlay1` | `#7f849c` | Overlay level 1 |
| `overlay2` | `#9399b2` | Overlay level 2 |
| `blue` | `#89b4fa` | Blue accent |
| `lavender` | `#b4befe` | Lavender accent |
| `sapphire` | `#74c7ec` | Sapphire accent |
| `sky` | `#89dceb` | Sky accent |
| `teal` | `#94e2d5` | Teal accent |
| `green` | `#a6e3a1` | Green accent |
| `yellow` | `#f9e2af` | Yellow accent |
| `peach` | `#fab387` | Peach accent |
| `maroon` | `#eba0ac` | Maroon accent |
| `red` | `#f38ba8` | Red accent |
| `mauve` | `#cba6f7` | Mauve accent |
| `pink` | `#f5c2e7` | Pink accent |
| `flamingo` | `#f2cdcd` | Flamingo accent |
| `rosewater` | `#f5e0dc` | Rosewater accent |

Themes and display names:

| Theme id | Display name | Source |
|---|---|---|
| `mocha` | `"Catppuccin Mocha"` | `mocha.json:3` |
| `latte` | `"Catppuccin Latte Milk"` | `latte.json:3` |
| `custom` | `"Catppuccin Frappé"` | `custom_theme.py:4`, written to `custom.json` by `core/theme_manager.py:87` |

Custom colors persist as 26 `custom_{key}` settings keys, merged over mocha defaults
(`core/themes/__init__.py:67-84`). `custom.json` is a generated file holding the user's live picks, not
defaults (see [Quirks](#quirks-and-inconsistencies)).

Application mechanism: manual `widget.config()`, no tk option database. Widgets carry a `ui_role` tag;
`UI_ROLE_MAPPING` (`core/themes/__init__.py:30-58`) maps roles to keys (e.g. `background_sidebar` → `mantle`,
`text_title` → `pink`, `highlight` → `mauve`). `ThemeManager.set_theme` has a recursion guard
(`theme_manager.py:44-96`). Settings and dummy windows re-theme by walking the widget tree and remapping old
hex values (`settings_dialog.py:1733-1925`, `dummy_window.py:618-747`).

### Icons

`utils/icon_handler.py` loads PNGs from `assets/icons/`, resizes with LANCZOS, caches by `"{name}_{w}x{h}"`
(`:85-104`). No tinting: `set_theme` is a deprecated no-op (`:81-83`), so icon colors are fixed regardless of
theme. App window icon is `discord.png` at project root (`ICON_FILENAME`, `constants.py:109`);
`app_icon.ico` is the build icon. Path resolution checks `sys._MEIPASS` first (PyInstaller), then project
locations (`:19-64`).

Inventory (22 files) and where each is used:

| Icon | Used in |
|---|---|
| `add.png` | Queue row: create desktop folder button |
| `alarm_disabled.png` / `alarm_ringing.png` | Settings Dummy tab alarm toggle |
| `bookmark.png` | Queue row: favorite toggle |
| `cancel.png` | Settings Cancel button |
| `clock.png` | Recent header |
| `close.png` | Queue row: remove button |
| `custom.png` | Custom theme radio |
| `folder.png` | Queue empty state (48×48) |
| `full-moon.png` | Mocha theme radio |
| `github.png` | Copyright bar profile link; Settings About tab (64×64) |
| `help.png` | Sidebar help link |
| `location.png` | Queue row custom-folder indicator; dummy exe label (12×12) |
| `play.png` / `stop-button.png` | Start/Stop quest button |
| `save.png` | Settings Apply button |
| `search.png` | Search bar |
| `star.png` | Favorites header |
| `sun.png` | Latte theme radio |
| `volume.png` | Test Sound button |
| `trash.png` | Clean All Data button |
| `configuration.png` | Settings button |

Cat portraits `assets/animations/cat/Cat-{1..6}.png` are used in the Settings Dummy tab (48×48) and dummy
window header (20×20).

## Main window

Layout (`_setup_ui`, `main_window_simple.py:168-196`):

```
┌────────────────────────────────────────────────────────────┐
│ sidebar (mantle, 300px) │ content (base)                   │
│  app icon + title (pink)│  search bar (surface0)           │
│  Discord status ● text  │  search dropdown (placed overlay)│
│  Database status ● text │  TARGET EXECUTABLES  0 Selected  │
│  (game count on 1 line) │  queue list (surface0)           │
│  ─────────────────────  │   rows: ☑ name [loc] [★][+][×]   │
│  ★ Favorites (listbox)  │   or empty state                 │
│  🕐 Recent (listbox)     │                                  │
│  Help: Open Help Guide  │                                  │
│  [Clean All Data] (red) │                                  │
│  [Settings] (mauve)     │                                  │
├─────────────────────────┴──────────────────────────────────┤
│ footer: 30:00 (green) + N Quests Ready | progress | [Start] │
├────────────────────────────────────────────────────────────┤
│ copyright (mantle, 40px): Aliester Eroan | GitHub | 📁 path | v1.2.1 │
└────────────────────────────────────────────────────────────┘
```

### Sidebar

Built by `_setup_sidebar_content` (`:198-465`). Width 300 (`WINDOW["sidebar_width"]`), bg `mantle`,
`pack_propagate(False)`.

| Area | Widgets and behavior | Source |
|---|---|---|
| Header | App icon + `"Discord Quest Manager"`, `FONTS["app_title"]`, fg `pink` | `:201-224` |
| Discord status | 20×20 canvas circle + text. `"Discord Not Running"` red / `"Discord Running"` green. Offline circle blinks red↔`surface2` every 500 ms; poll every 5000 ms | `:227-255`, `:1774-1806` |
| Database status | Same pattern. `"Database Loading..."` → `"Database Ready · {n:,} games"` green / `"Database Offline"` red (blinks). The game count lives on this line; there is no separate count label | `:261-282`, `:1149-1160`, `:1990-2013` |
| Favorites | `star.png` 16×16 + `"Favorites"` header; listbox height 5, bg `surface0`, selectbackground `mauve`, selectforeground `base`, `highlightthickness=0`; double-click re-queues; names truncated at 25 chars + `"..."`; empty text `"No favorites yet"` | `:320-355`, `:1656-1680` |
| Recent | `clock.png` + `"Recent"`; identical listbox; double-click re-queues; empty text `"No recent history"` | `:358-393`, `:1668-1692` |
| Help | `"Help"` label; `help.png` + `"Open Help Guide"`, cursor `hand2`, opens `help.html` in browser | `:399-430`, `:1338-1356` |
| Clean button | `"Clean All Data"`, `trash.png`, base `red` (dark = darken 0.3), 250×40 | `:440-450` |
| Settings button | `"Settings"`, `configuration.png`, base `mauve`, 250×40 | `:454-464` |

Dividers between groups: 2px frames, bg `surface0`, pady 10 (`:300`, `:313`).

### Search and queue

Built by `_setup_main_content` (`:467-544`).

| Area | Widgets and behavior | Source |
|---|---|---|
| Search bar | `search.png` 16×16 + entry, bg `surface0`, placeholder `"Search games..."` in `subtext0` (cleared on focus, restored on blur), insertbackground `green`. Live filter on `<KeyRelease>`, min 2 chars, no debounce | `:470-489`, `:1109-1127` |
| Dropdown | Frame bg `base`, 1px solid border, `.place()`d 2px below entry, width matched; max 10 results; row = name (Segoe UI 9 bold) + exe (Segoe UI 8), cursor `hand2`, click adds to queue; 1px `surface0` separators | `:492`, `:1134-1162` |
| Queue header | One `mantle` row: `"TARGET EXECUTABLES"` left (`FONTS["card_title"]`, fg `pink`) and the right-aligned `"0 Selected"` count (`FONTS["badge"]`, fg `subtext0`) in the same frame | `:519-533`, `:1449-1452` |
| Empty state | `folder.png` 48×48, `"NO GAMES ADDED"` (`FONTS["empty_state"]`), helper `"Type in the search bar above to select and queue game executables."` fg `subtext0` | `:521-544` |
| Queue row | Checkbutton (selectcolor `surface0`); game label `FONTS["body"]`; `location.png` 12×12 if custom folder (fallback 📁); right icon buttons 16×16: `bookmark.png` favorite toggle, `add.png` create desktop folder, `close.png` remove; 1px `surface1` separators. Adds dedup by exe | `:1181-1276`, `:1173-1177` |

Queue item dict keys: `game_name`, `exe_name`, `checked`, `custom_folder_path` (`:1177`, `:1320`).

### Footer

Built by `_setup_footer` (`:546-603`), bg `base`.

| Widget | Content | Source |
|---|---|---|
| `lbl_timer` | `"{minutes:02d}:00"` (e.g. `"15:00"`), `FONTS["timer"]`, fg `green`, fixed 220 px status slot beside it | `:576-582` |
| `lbl_quest_status` | `"0 Quests Ready"` / `"1 Quest Ready"` / `"{n} Quests Ready"` → `"● EMULATING: {exe_name}"`, `FONTS["badge"]`, fg `green`; long text ellipsised at the slot width | `:586-606`, `:644-669`, `:1661` |
| `progress_bar` | `SmoothVectorProgressBar`, height 12, requests 120 px then expands, base `green` (dark = darken 0.4), border `surface0` | `:630-645` |
| `btn_start` | `"Start Quests (0)"`, `play.png`, base `green`, 160×46, packed before the expanding bar. Running: red, `"Stop All Quests"`, `stop-button.png`. Disabled when 0 checked or DB failed | `:612-628`, `:1398-1401`, `:1420-1426` |

With multiple quests running, the single timer label and progress bar show the last ticking quest
(`:1602-1612`); there is no per-quest progress UI.

### Copyright bar

Built by `_setup_copyright_bar` (`:609-678`), bg `mantle`, fixed height 40, packed bottom.
Left: `"Aliester Eroan"` (`FONTS["footer"]`), 1px `surface1` vertical separator, `github.png` 16×16 +
`"View Profile"` (opens `GITHUB_PROFILE`). Center: `"📁 {data_path}"`, where the path is the **resolved**
data folder (`core.path_resolver.get_data_dir()`), click opens it (`os.startfile`). Right: `"v{APP_VERSION}"`.

### Dialogs and flows

| Trigger | Dialog strings (verbatim) | Source |
|---|---|---|
| Start with Discord closed | title `"Discord Not Running"`, body `"Discord is not currently running. Would you like to open it now?"` | `:1459` |
| Quest limit reached | title `"Quest Limit Reached"` | `:1469` |
| Quest finished | title `"Quest Complete!"`, body `"Quest completed! Check Discord to claim your reward."` | `:1617` |
| Clean while quest active | title `"Quest Active"` | `:1622` |
| Clean done | title `"Cleanup Complete"` with counts | `:1647` |
| Startup update found | askyesno `"Update Available"`, release notes truncated to 500 chars | `:1358-1371` |

Start flow (`_on_start_stop_button_click`, `:1397-1453`): per checked item, create fake exe, spawn dummy
process, register, start Timer (`:1463-1523`); quest ids are `quest_{n}`. Stop resets the timer label to
`"{custom_duration:02d}:00"`. No menu bar and no keyboard bindings beyond the listbox double-clicks and
search entry events.

## Settings window

`ttk.Notebook` with five tabs (`settings_dialog.py:144-180`): `"Theme"`, `"Quest"`, `"System"`, `"Dummy"`,
`"About"` (the fifth tab's setup method is named `_setup_updates_tab`, `:1333`). Tab styling: bg `mantle`,
selected bg `surface`, padding [12,8] (`:130-139`). Content is grouped in cards: `mantle` frames with a 1px
`surface2` bottom border.

Bottom buttons (only two): `"Cancel"` (red, `cancel.png`, 130×40, `:101-112`) and `"Apply"` (blue,
`save.png`, 130×40, `:115-126`). Apply shows `"Applying..."` → `"Applied!"` → resets after 1000 ms
(`:1654-1663`). Closing via X auto-saves (`:1562-1566`). Cancel with unsaved changes asks
`"Discard Changes?"` / `"You have unsaved changes. Are you sure you want to discard them?"` (`:1577-1581`),
then reloads originals. There is no `"Save & Close"` button (older docs claim one).

### Theme tab

Card `"Theme Presets"` (`:199`). One radio per theme with icon: `full-moon.png` (Mocha), `sun.png` (Latte),
`custom.png` (Custom), 16×16, 12×12 color-swatch fallback (`:219-260`). Maps to settings key `theme`.
Selecting a radio does not apply the theme; it only shows/hides the `"Custom Colors"` card when value is
`"custom"` (`:414-428`).

Custom Colors card: scrollable canvas + scrollbar + mousewheel (`:285-306`), 26 rows (iterates all
`mocha.json` keys, `:325`). Each row: friendly label (width 20) + hex entry (width 10) whose background is
the color itself; clicking opens `colorchooser.askcolor` titled `"Choose {Key} Color"` (`:361-379`).
Picking a color previews live via `on_theme_change("custom", colors)` (`:456-474`). No reset-to-defaults
button. Each color saves as `custom_{key}` (`:1709-1712`).

Friendly labels (`:480-507`):

| Key | Label | Key | Label |
|---|---|---|---|
| `base` | Main Background | `blue` | Blue Accent |
| `mantle` | Sidebar Background | `lavender` | Lavender Accent |
| `surface` | Secondary Surface | `sapphire` | Sapphire Accent |
| `surface0` | Input Background | `sky` | Sky Accent |
| `surface1` | Border Color | `teal` | Teal Accent |
| `surface2` | Hover State | `green` | Green Accent |
| `text` | Primary Text | `yellow` | Yellow Accent |
| `subtext0` | Secondary Text | `peach` | Peach Accent |
| `subtext1` | Tertiary Text | `maroon` | Maroon Accent |
| `overlay0` | Overlay 1 | `red` | Red Accent |
| `overlay1` | Overlay 2 | `mauve` | Mauve Accent |
| `overlay2` | Overlay 3 | `pink` | Pink Accent |
| | | `flamingo` | Flamingo Accent |
| | | `rosewater` | Rosewater Accent |

### Quest tab

| Card | Controls | Settings key | Source |
|---|---|---|---|
| `"Duration Settings"` (`:527`) | Label `"Quest Duration (minutes)"`; preset segment buttons `"5"`, `"10"`, `"15"`, `"30"` + entry (width 8); selected preset highlighted blue/base | `custom_duration` | `:537-566`, `:695-705` |
| | Checkbox `"Remember last used duration"` | `remember_duration` | `:585-587` |
| `"Concurrency Limits"` (`:603`) | Label `"Maximum simultaneous quests (0 = unlimited)"` (the old separate helper line repeated the same sentence and is gone); presets `"1"`, `"2"`, `"3"`, `"5"`, `"∞"` + entry | `multi_quest_limit` | `:620-691` |

The concurrency highlight uses hardcoded hexes `#89b4fa`/`#1e1e2e`/`#45475a`/`#cdd6f4` (`:712-714`).

### System tab

Card `"System & Tray"` (`:733`).

| Control (verbatim) | Settings key | Default | Source |
|---|---|---|---|
| Checkbox `"Minimize to system tray"` | `minimize_to_tray` | `False` | `:746`, `settings_manager.py:77` |
| Checkbox `"Auto-clean dummy files on exit"` | `auto_clean_on_exit` | `False` | `:762`, `settings_manager.py:78` |
| Checkbox `"Offer to open Discord if not running"` | `discord_auto_open` | `True` | `:778`, `settings_manager.py:79` |
| `"Default EXE creation path"` + helper `"Leave empty to use app directory"` + entry + `"Browse"` (dialog `"Select Default EXE Creation Path"`) | `exe_creation_path` | `""` | `:791-825`, `:1274` |
| `"Data folder location"` + helper `"Where settings, favorites, and data are stored"` + entry (`ipady=4`) + `"Browse"` (dialog `"Select Data Folder Location"`) + green `"Current: {dir}"` (`wraplength` 330) + peach note `"Folder changes apply after restarting the app."` | `data_folder_path` | `""` | `:838-902`, `:1281` |

### Dummy tab

| Card | Controls | Settings key | Source |
|---|---|---|---|
| `"Cat Animation"` (`:911`), label `"Select cat character for dummy windows"` | 2×3 radio grid with 48×48 portraits `Cat-N.png`: Chestnut, Midnight, Misty, Pebble, Fluffy, Salva ↔ Cat-1..Cat-6 | `dummy_cat_selection` (default `"Cat-1"`) | `:921-978`, `constants.py:121-128` |
| `"Alarm Sound"` (`:1020`) | Icon-only toggle 32×32 (`alarm_ringing.png` / `alarm_disabled.png`) | `dummy_alarm_enabled` (default `True`) | `:1038-1058` |
| | Radios `"Default beep"` / `"Custom sound"` | `dummy_alarm_type` (default `"default"`) | `:1068-1082` |
| | Sound path entry + `"Browse"` (disabled for default; dialog `"Select Alarm Sound"`, filters wav/mp3/ogg/flac) | `dummy_alarm_sound_path` | `:1110-1125`, `:1260-1266` |
| | `"Volume:"` + `"{n}%"` + `"+"`/`"-"` buttons (±10, clamp 0–100) | `dummy_alarm_volume` (default 100) | `:1133-1187` |
| | Green `volume.png` 16×16 button + clickable `"Test Sound"` label | plays test sequence | `:1199-1222`, `:1285-1325` |

Test/default alarm sequence: `winsound.Beep` 880 Hz/200 ms, 1100 Hz/200 ms at +250 ms, 1320 Hz/400 ms at
+500 ms. WAV via `PlaySound`; other formats via pygame with volume/100.

### About tab

| Card | Content | Source |
|---|---|---|
| `"About"` (`:1346`) | Title `"Discord Quest Manager"` (Arial 14 bold, `pink`); description `"A tool to manage Discord quest playtime"`; `github.png` 64×64 button opening `GITHUB_RELEASES`; caption `"Click to check releases"` | `:1356-1397` |
| `"Updates"` (`:1426`) | Version label; blue `"Check for Updates"` button; status starts empty (the version is already shown above) and becomes `"Checking for updates..."` / `"Update available: vX"` / `"You are using the latest version"`; checkbox `"Automatically check for updates on startup"` (`auto_check_updates`) | `:1444-1497`, `:1505-1557` |

The update check here duplicates `core/update_manager.py` logic (GitHub API
`repos/AliesterEroan/DiscordQuestManager/releases/latest`, `:1493`). The Rust migration dedupes it.

## Dummy game window

Runs as its own process with its own `tk.Tk` (`dummy_window.py:53-63`). Registers its exe in
`DummyRegistry` (`:117-124`). Timer thread starts after 200 ms (`DUMMY_WINDOW_SHOW_DELAY_MS`,
`constants.py:131`), ticks 1 s, marshals UI updates via `root.after(0, ...)` (`:536-549`).

Content, top to bottom:

| Area | Content | Source |
|---|---|---|
| Cat name | `Cat-N.png` 20×20 + display name, Comic Sans MS 14 bold, `pink`; fallback `"🐱 {name}"` | `:163-181` |
| Animation | GIF or static image, scaled to fit 200×150 (aspect preserved, LANCZOS), frames loop at 50 ms (20 FPS) | `:184`, `:443-483` |
| Ground line | Canvas 200×15 placed at y=130, line (20,8)→(180,8), `surface1`, width 2 | `:262-276` |
| Exe label | `location.png` 12×12 + exe name, Arial 8, `subtext0`; fallback `"📁 {exe}"` | `:286-305` |
| Progress | Canvas height 16, trough `mantle`, fill `green`, padx 20 | `:311-331` |
| Telemetry | `"00:00 / {MM}:00 • 0%"` → `"{mm}:{ss} / {MM}:{SS} • {pct}%"`, Segoe UI 14 bold | `:337`, `:580-582` |
| Status | `"Running: {exe}"`, Segoe UI 9 italic, `subtext0` | `:347-349` |

There is no stop button and no pause state. Closing the window kills the process.

Animation selection (`:369-412`): preferred action per cat from `CAT_TO_ANIMATION` (`constants.py:112-119`:
Cat-1 run, Cat-2 itch, Cat-3 stretch, Cat-4 walk, Cat-5 run, Cat-6 itch), then a shuffled fallback list
(run/itch/walk/stretch/sleep), so the visible action is effectively random per launch. Asset paths:
`assets/animations/cat/Cat-N/Cat-N-{Action}_b.gif` (Walk/Run/Itch/Stretching); sleep is static
`Cat-N-Sleeping1.png`. Fallback chain: static `Cat-N.png` → `cat.png` 100×100 → 🐱 emoji (Arial 48).

Completion (`:589-617`): switches to stretch or `"🎉"` (Segoe UI 32), telemetry `"MM:00 / MM:00 • 100%"`,
status `"🎉 Quest Complete! Check Discord to claim your reward!"` in `green`, plays the alarm
(`_play_victory_sound`, `:749-810`, respects the four alarm settings), auto-exits after 5000 ms.

## About tab

Settings → About (`ui/settings_dialog.py:1370-1566`). Two cards. Identity card: app icon, `APP_NAME`
(`FONTS["about_title"]`, `lavender`), `"A tool to manage Discord quest playtime"`, a 64×64 `github.png`
button opening `GITHUB_RELEASES` with the caption `"Click to check releases"` (falls back to a text link
when the icon is missing). Updates card: header `"Updates"`, `v{APP_VERSION}`, the `"Check for Updates"`
button (bg `blue`, fg `base`, 20×2 characters), a status label that starts empty (wraplength 340) and an
`auto_check_updates` checkbox. `_check_for_updates` calls the releases API directly (10 s timeout) and
writes `"Checking for updates..."` → `"Update available: vX.Y.Z"` / `"You are using the latest version"` /
`"You are using a development version (…)"` / `"Failed to check for updates: …"`. Nothing is downloaded or
installed; the `.exe` asset link (or the releases page when the asset is absent) is the hand-off.

## System tray

`utils/tray_manager.py` (pystray, optional import). Icon name `"DiscordQuestManager"`, tooltip
`"Discord Quest Manager"` (`:42-48`). Menu items verbatim: `"Restore"`, `"Start Quest"` / `"Stop Quest"`
(toggles with quest state, `:122-126`), `"Quit"` (`:35-39`). Double-click restores the window (`:51`).
Timer overlay while a quest runs: remaining time drawn bottom-right (offset 8px) in arial.ttf 18 bold,
black rounded rect (alpha 180, padding 4), black shadow text at +2,+2 then white text (`:70-113`).
No balloon notifications in 1.2.1 (the `notify` wrapper had no call sites). Tray start/stop controls quests only;
restore deiconifies the main window (`main_window_simple.py:1739-1748`).

## Custom widgets

### SmoothShadedVectorButton (`ui/smooth_button.py:11`)

Canvas-based pill button. Defaults 220×46, base `"#6ec622"`, dark `"#437e10"`, fg `"#ffffff"` (callers
override with theme colors). Rendering: 2× supersample, pill radius = height/2, vertical linear gradient
base→dark in 4px strips, LANCZOS downscale. Icon (20×20) sits in a 46px left zone with a 1px white divider
at x=46; text (Segoe UI 10 bold) centers in the remainder. Pressed state shifts the pill down 2px. Two
pre-rendered images swapped on press/release; no hover animation, no easing. Command fires on release.
`update_colors`/`update_icon` re-render (`:141-157`).

### SmoothVectorProgressBar (`ui/smooth_progress_bar.py:10`)

Canvas-based rounded track, radius height/2, 2px border, fill inset 2px with vertical gradient, hidden
until fill width exceeds the corner radius. `set_value`/`set_progress` clamp 0–1 and redraw immediately;
no animation. Resizes on `<Configure>`. Default height 24; main window uses 12.

## UI state persistence

`config/layout_config.json` stores only window placement:

```json
{"window_geometry": "1024x768+568+95", "sidebar_width": 300}
```

Saved on close (`main_window_simple.py:975-987`), restored on start (`:989-1001`). All other UI state lives
in `settings.json`: 15 explicit keys (`core/settings_manager.py:84-103`, including `auto_check_updates`) plus
26 `custom_*` color keys generated from the mocha palette (`:105-107`).

## Quirks and inconsistencies

Facts the rebuild must decide about; each is current code behavior, not a recommendation.

| Quirk | Evidence |
|---|---|
| Settings height: `WINDOW["settings_height"]=520` unused; window hardcodes 700 | `constants.py:13`, `settings_dialog.py:49` |
| `custom.json` colors map contains a stray non-color entry `"duration": 30` plus the user's live color picks (e.g. `base` `#800080`). It is generated output, not a defaults source | `core/themes/custom.json:5-6` |
| Mocha `surface2` equals `surface0` (`#45475a`), so "hover state" is invisible in mocha | `mocha.json:36-38` |
| Concurrency preset highlight hardcodes mocha hexes instead of theme keys | `settings_dialog.py:712-714` |
| Multi-quest runs share one timer label and progress bar; last ticking quest wins | `main_window_simple.py:1602-1612` |
| Icons are never tinted; `IconHandler.set_theme` is a no-op | `utils/icon_handler.py:81-83` |
| Search has no debounce; filter runs on every keystroke ≥2 chars | `main_window_simple.py:1109-1115` |
| Update check logic is duplicated: `update_manager.py` (startup prompt) and the Settings → About tab (`settings_dialog.py:1511`) | see respective files |

## Stale documents

Older docs under `docs/` describe earlier versions or planned redesigns. Do not use them as rebuild specs:

| Document | Problem |
|---|---|
| `assessments/ui_components.md` | v1.1.0-era: 1000×650 main window, 250px sidebar, `"Press Start 2P"` pixel fonts, PixelButton `"Clean Dummies"`. None current |
| `assessments/layout.md` | Main window `"1100×700"` (actual 1024×768), settings `"420×520"` (actual 420×700), tab `"Updates & About"` (actual `"About"`) |
| `assessments/settings_window_ui.md` | Claims a green `"Save & Close"` button (does not exist; only Cancel + Apply), calls tab 5 `"Updates Tab"`, says theme preview happens on Apply (actual: live on color pick) |
| `assessments/color_system.md` | References removed `COLORS_DARK/LIGHT` constants and the removed Save button |
| `guides/cat_animation_system.md` | Describes action-based asset folders; actual layout is per-cat `Cat-N/` folders |
| `guides/dummy_window_notes.md` | 100 ms start delay (actual 200 ms), action-based dirs, print debugging (now logger) |
| `figma_wireframe_guide.md` | Forward-looking redesign spec (Inter/JetBrains Mono, 8pt grid, Paused dummy state). Aspirational; no paused state exists in code |

*Author: AliesterEroan*