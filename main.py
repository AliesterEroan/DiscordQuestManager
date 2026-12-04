"""Main entry point for Discord Quest Manager."""

import os
import sys
import json
import tkinter as tk

from core.logging_config import setup_logging
from core.path_resolver import get_data_dir
from ui.dummy_window import run_dummy_mode
from ui.main_window_simple import SimpleMainWindow

# Add current directory and parent to Python path for imports
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
for dir_path in [current_dir, parent_dir]:
    if dir_path not in sys.path:
        sys.path.insert(0, dir_path)

# Setup logging
logger = setup_logging()


def main():
    """Main application entry point."""
    if "--dummy-mode" in sys.argv:
        dummy_index = sys.argv.index("--dummy-mode")

        if dummy_index + 2 < len(sys.argv):
            game_exe_name = sys.argv[dummy_index + 1]
            game_name = sys.argv[dummy_index + 2]

            duration_minutes = 15
            if dummy_index + 3 < len(sys.argv):
                try:
                    duration_minutes = int(sys.argv[dummy_index + 3])
                except (ValueError, IndexError):
                    duration_minutes = 15

            cat_selection = "Cat-1"
            if dummy_index + 4 < len(sys.argv):
                try:
                    cat_selection = sys.argv[dummy_index + 4]
                except (ValueError, IndexError):
                    cat_selection = "Cat-1"

            theme_colors = None
            if "--theme-colors" in sys.argv:
                theme_index = sys.argv.index("--theme-colors")
                if theme_index + 1 < len(sys.argv):
                    try:
                        theme_colors = json.loads(sys.argv[theme_index + 1])
                    except Exception:
                        theme_colors = None

            run_dummy_mode(
                game_exe_name,
                game_name,
                duration_minutes=duration_minutes,
                theme_colors=theme_colors,
                cat_selection=cat_selection
            )
            return
        else:
            logger.error("Error: Invalid arguments for dummy mode")
            return

    root = tk.Tk()
    app = SimpleMainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        # A frozen --noconsole build otherwise dies silently: no console and
        # no traceback. Keep the record in app.log (dummy.log for a dummy
        # process) and tell the user.
        logger.exception("Unhandled exception during startup")
        try:
            import tkinter.messagebox as _messagebox
            log_name = "dummy" if "--dummy-mode" in sys.argv else "app"
            _messagebox.showerror(
                "Discord Quest Manager",
                "The application failed to start.\n\n"
                f"Details were written to:\n{os.path.join(get_data_dir(), 'log', f'{log_name}.log')}",
            )
        except Exception:
            pass
        sys.exit(1)
