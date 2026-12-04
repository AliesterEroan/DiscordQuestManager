"""Configuration constants for Discord Quest Manager."""

# Window Dimensions
WINDOW = {
    "main_width": 1024,  # Optimized for 1024x768 as per Windows UI guidelines
    "main_height": 768,  # Optimized for 1024x768 as per Windows UI guidelines
    "sidebar_width": 300,  # Increased for better layout at higher resolution
    "dummy_width": 380,
    "dummy_height": 400,
    "about_width": 340,
    "about_height": 220,
    "settings_width": 420,  # Increased from 400
    "settings_height": 520,  # Increased from 500
}

# Layout Container Dimensions
LAYOUT = {
    # Main containers
    "sidebar_width": 300,  # Increased from 250
    "sidebar_height": None,  # No fixed height - allow dynamic vertical expansion
    "right_panel_width": None,  # Dynamic width
    "right_panel_height": None,  # No fixed height - allow dynamic vertical expansion
    
    # Right panel sub-containers
    "search_bar_height": 55,  # Increased from 48
    "search_bar_width": None,  # Dynamic width
    "executables_viewer_width": None,  # Dynamic width
    "executables_viewer_height": None,  # Dynamic height (stretches)
    "footer_card_height": 120,  # Increased from 100 for larger fonts
    "footer_card_width": None,  # Dynamic width
    
    # Grid padding
    "main_padx": (10, 5),
    "main_pady": 10,
    "right_panel_padx": (5, 10),
    "right_panel_pady": 10,
    
    # Sub-container padding
    "search_bar_pady": (0, 10),
    "executables_viewer_pady": 0,
    "footer_card_pady": (10, 0),
}

# Timer Settings
TIMER_DURATION_MINUTES = 15
TIMER_TICK_MS = 1000

# App Data Folder
APP_DATA_FOLDER = "DiscordQuestManager-data"

# Discord API
DISCORD_API_URL = "https://discord.com/api/v9/applications/detectable"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"

# Fonts (Standard System Fonts - no external fonts required)
FONT_NAME = "Segoe UI"

FONTS = {
    # App Header Title ("Discord Quest Manager")
    "app_title": (FONT_NAME, 12, "bold"),
    
    # Panel Titles ("TARGET EXECUTABLES", "Favorites", "Recent")
    "section_title": (FONT_NAME, 11, "bold"),
    
    # Counter Badges ("SELECTED: X Games Queued", "2 Selected")
    "badge": (FONT_NAME, 9, "bold"),
    
    # Queue Items & Dropdown Row Text ("EVE Online ➔ exefile.exe")
    "item_label": (FONT_NAME, 11),
    
    # Helper / Placeholder Subtext ("Type in the search bar above...")
    "body_small": (FONT_NAME, 9),
    
    # Buttons (Settings, Clean Dummies, Start Selected Quests)
    "button": (FONT_NAME, 10, "bold"),
    
    # Footer Credits & Version ("© Aliester Eroan | GitHub Profile", "v1.2.0")
    "footer": (FONT_NAME, 8),
    
    # Large Timer Readout ("15:00")
    "timer": (FONT_NAME, 14, "bold"),
    
    # Legacy font keys for backward compatibility
    "header": (FONT_NAME, 11, "bold"),
    "status": (FONT_NAME, 9, "italic"),
    "label": (FONT_NAME, 11, "bold"),
    "entry": (FONT_NAME, 10),
    "listbox": (FONT_NAME, 10),
    "button_small": (FONT_NAME, 9, "bold"),
    "about_title": (FONT_NAME, 12, "bold"),
    "about_version": (FONT_NAME, 10, "italic"),
    "about_text": (FONT_NAME, 10),
    "pixel_timer": (FONT_NAME, 14, "bold"),
    "pixel_timer_small": (FONT_NAME, 11, "bold"),
    "card_title": (FONT_NAME, 11, "bold"),
    "empty_state": (FONT_NAME, 10, "bold"),
    "dropdown": (FONT_NAME, 11),
    "body": (FONT_NAME, 10),
}

# Application Info
APP_NAME = "Discord Quest Manager"
APP_VERSION = "1.2.1"
AUTHOR = "Aliester Eroan"
GITHUB_PROFILE = "https://github.com/AliesterEroan"
GITHUB_RELEASES = "https://github.com/AliesterEroan/DiscordQuestManager/releases"

# Icon filename
ICON_FILENAME = "discord.png"

# Cat Animation Constants
CAT_TO_ANIMATION = {
    "Cat-1": "run",
    "Cat-2": "itch",
    "Cat-3": "stretch",
    "Cat-4": "walk",
    "Cat-5": "run",
    "Cat-6": "itch"
}

CAT_DISPLAY_NAMES = {
    "Cat-1": "Chestnut",
    "Cat-2": "Midnight",
    "Cat-3": "Misty",
    "Cat-4": "Pebble",
    "Cat-5": "Fluffy",
    "Cat-6": "Salva"
}

# Dummy Window Constants
DUMMY_WINDOW_SHOW_DELAY_MS = 200
DUMMY_WINDOW_TOPMOST_DURATION_MS = 500
DUMMY_CAT_FONT_NAME = "Comic Sans MS"
DUMMY_CAT_FONT_SIZE = 14
DUMMY_CAT_FONT_SIZE_LARGE = 48
DUMMY_EMOJI_FONT_NAME = "Arial"
DUMMY_EMOJI_FONT_SIZE = 48
DUMMY_DEFAULT_CAT = "Cat-1"

# Cleanup Constants
CLEUP_MAX_FILE_SIZE_BYTES = 1024 * 1024  # 1MB
CLEUP_KEYWORDS = ["dummy", "temp"]
