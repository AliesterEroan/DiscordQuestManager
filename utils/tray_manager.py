"""System tray manager for Discord Quest Manager."""

import logging
import threading
from typing import Callable, Optional

try:
    import pystray
    from PIL import Image, ImageDraw, ImageFont
    PYSTRAY_AVAILABLE = True
except ImportError:
    PYSTRAY_AVAILABLE = False

logger = logging.getLogger(__name__)


class TrayManager:
    """Manages system tray icon and menu."""

    def __init__(self):
        self.icon: Optional[pystray.Icon] = None
        self.on_restore_callback: Optional[Callable] = None
        self.on_start_stop_callback: Optional[Callable] = None
        self.on_quit_callback: Optional[Callable] = None
        self.current_timer_text = ""
        self.is_running = False
        # Pristine icon kept so every timer tick redraws from a clean base
        # instead of compositing onto the previous frame.
        self._base_icon_image = None

    def create_icon(self, icon_path: str) -> None:
        """Create the system tray icon."""
        if not PYSTRAY_AVAILABLE:
            return

        try:
            base_image = Image.open(icon_path).convert("RGBA")
            self._base_icon_image = base_image.copy()
            menu = pystray.Menu(
                pystray.MenuItem("Restore", self._on_restore),
                pystray.MenuItem("Start Quest" if not self.is_running else "Stop Quest", self._on_start_stop),
                pystray.MenuItem("Quit", self._on_quit),
            )

            self.icon = pystray.Icon(
                "DiscordQuestManager",
                base_image,
                menu=menu,
            )
            
            # Set tooltip
            self.icon.title = "Discord Quest Manager"
            
            # Add double-click handler for restore
            self.icon.on_double_click = self._on_restore
        except Exception as e:
            logger.error(f"Failed to create tray icon: {e}")

    def _on_restore(self) -> None:
        """Handle restore menu item click."""
        if self.on_restore_callback:
            self.on_restore_callback()

    def _on_start_stop(self) -> None:
        """Handle start/stop menu item click."""
        if self.on_start_stop_callback:
            self.on_start_stop_callback()

    def _on_quit(self) -> None:
        """Handle quit menu item click."""
        if self.on_quit_callback:
            self.on_quit_callback()

    def update_timer_overlay(self, time_str: str, is_running: bool) -> None:
        """Update the timer overlay on the icon."""
        if not PYSTRAY_AVAILABLE or not self.icon:
            return

        self.current_timer_text = time_str
        self.is_running = is_running

        try:
            # Always start from the untouched icon: the old code composited the
            # new time onto the frame it had already drawn, so digits smeared.
            base_image = self._base_icon_image or self.icon.icon
            if not is_running:
                self.icon.icon = base_image
                self.icon.update_menu()
                return

            base_image = base_image.convert("RGBA")
            overlay = Image.new("RGBA", base_image.size, (0, 0, 0, 0))
            draw = ImageDraw.Draw(overlay)

            font_size = 18
            try:
                font = ImageFont.truetype("arial.ttf", font_size, weight="bold")
            except:
                try:
                    font = ImageFont.truetype("arial.ttf", font_size)
                except:
                    font = ImageFont.load_default()

            text_bbox = draw.textbbox((0, 0), time_str, font=font)
            text_width = text_bbox[2] - text_bbox[0]
            text_height = text_bbox[3] - text_bbox[1]

            x = base_image.width - text_width - 8
            y = base_image.height - text_height - 8

            bg_padding = 4
            draw.rectangle(
                (x - bg_padding, y - bg_padding, x + text_width + bg_padding, y + text_height + bg_padding),
                fill=(0, 0, 0, 180)
            )

            draw.text((x + 2, y + 2), time_str, font=font, fill=(0, 0, 0, 255))
            draw.text((x, y), time_str, font=font, fill=(255, 255, 255, 255))

            combined = Image.alpha_composite(base_image, overlay)
            self.icon.icon = combined
            self.icon.update_menu()
        except Exception:
            pass

    def update_menu_state(self, is_running: bool) -> None:
        """Update menu items based on quest state."""
        if not PYSTRAY_AVAILABLE or not self.icon:
            return

        self.is_running = is_running

        menu = pystray.Menu(
            pystray.MenuItem("Restore", self._on_restore),
            pystray.MenuItem("Stop Quest" if is_running else "Start Quest", self._on_start_stop),
            pystray.MenuItem("Quit", self._on_quit),
        )

        self.icon.menu = menu
        self.icon.update_menu()

    def run(self) -> None:
        """Run the tray icon in a separate thread."""
        if not PYSTRAY_AVAILABLE or not self.icon:
            return

        thread = threading.Thread(target=self.icon.run, daemon=True)
        thread.start()

    def stop(self) -> None:
        """Stop the tray icon."""
        if not PYSTRAY_AVAILABLE or not self.icon:
            return

        self.icon.stop()

    def set_on_restore(self, callback: Callable) -> None:
        """Set callback for restore action."""
        self.on_restore_callback = callback

    def set_on_start_stop(self, callback: Callable) -> None:
        """Set callback for start/stop action."""
        self.on_start_stop_callback = callback

    def set_on_quit(self, callback: Callable) -> None:
        """Set callback for quit action."""
        self.on_quit_callback = callback

    def is_available(self) -> bool:
        """Check if pystray is available."""
        return PYSTRAY_AVAILABLE
