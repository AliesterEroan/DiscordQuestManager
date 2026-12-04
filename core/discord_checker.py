"""Discord process detection for Discord Quest Manager."""

import os
import subprocess


class DiscordChecker:
    """Checks for Discord process presence."""

    def is_discord_running(self) -> bool:
        """Check if Discord is currently running."""
        try:
            result = subprocess.run(
                ["tasklist"],
                capture_output=True,
                text=True,
                shell=True
            )
            return "Discord.exe" in result.stdout
        except Exception:
            return False

    def open_discord(self) -> bool:
        """Attempt to open Discord."""
        try:
            discord_paths = [
                r"%LocalAppData%\Discord\Update.exe",
                r"%ProgramFiles%\Discord\Update.exe",
                r"%ProgramFiles(x86)%\Discord\Update.exe",
            ]

            for raw_path in discord_paths:
                # Expand before use: Popen does not do it, and without an
                # exists() check the first entry "succeeded" even when the
                # file was missing, so the protocol fallback never ran.
                path = os.path.expandvars(raw_path)
                if not os.path.isfile(path):
                    continue
                try:
                    subprocess.Popen(
                        [path, "--processStart", "Discord.exe"]
                    )
                    return True
                except Exception:
                    continue

            subprocess.Popen(["start", "discord:"], shell=True)
            return True
        except Exception:
            return False
