"""Theme registry for Discord Quest Manager."""

from core.themes.mocha_theme import COLORS as MOCHA_COLORS, THEME_NAME as MOCHA_NAME, THEME_DISPLAY_NAME as MOCHA_DISPLAY
from core.themes.latte_theme import COLORS as LATTE_COLORS, THEME_NAME as LATTE_NAME, THEME_DISPLAY_NAME as LATTE_DISPLAY
from core.themes.custom_theme import COLORS as CUSTOM_COLORS, THEME_NAME as CUSTOM_NAME, THEME_DISPLAY_NAME as CUSTOM_DISPLAY

THEME_REGISTRY = {
    MOCHA_NAME: {
        "display_name": MOCHA_DISPLAY,
        "colors": MOCHA_COLORS,
        "module": "mocha_theme"
    },
    LATTE_NAME: {
        "display_name": LATTE_DISPLAY,
        "colors": LATTE_COLORS,
        "module": "latte_theme"
    },
    CUSTOM_NAME: {
        "display_name": CUSTOM_DISPLAY,
        "colors": CUSTOM_COLORS,
        "module": "custom_theme"
    }
}
