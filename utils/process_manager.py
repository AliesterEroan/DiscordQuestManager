"""Process management for spawning and terminating game emulation processes."""

import json
import logging
import os
import shutil
import subprocess
import sys
import time
from typing import Optional, Dict

from core.path_resolver import DATA_DIR_ENV_VAR, get_data_dir
from core.special_games_handler import get_special_games_handler

logger = logging.getLogger(__name__)


class ProcessManager:
    """Manages subprocess spawning for game emulation."""

    def __init__(self):
        self.active_processes: Dict[str, subprocess.Popen] = {}

    def create_fake_executable(self, exe_name: str, base_dir: str, game_name: Optional[str] = None) -> str:
        """Create a fake executable by copying the application."""
        if not exe_name.lower().endswith(".exe"):
            exe_name += ".exe"

        fake_exe_path = os.path.join(base_dir, exe_name)

        try:
            if game_name:
                special_handler = get_special_games_handler()
                if special_handler.is_special_game(game_name):
                    logger.info(f"Game {game_name} requires special handling")
                    setup_results = special_handler.setup_game(game_name, exe_path=base_dir)
                    if setup_results["success"]:
                        logger.info(f"Successfully set up special game structure for {game_name}")
                    else:
                        logger.warning(f"Partial setup for {game_name}: {setup_results}")
        except Exception as e:
            logger.warning(f"Special game setup failed for {game_name}: {e}")

        if not getattr(sys, "frozen", False):
            logger.info(f"Development mode: Skipping fake executable copy for {exe_name}")
            return fake_exe_path

        source = sys.executable

        try:
            shutil.copyfile(source, fake_exe_path)
            logger.info(f"Created fake executable: {fake_exe_path} from {source}")
        except Exception as e:
            logger.error(f"Failed to create fake executable: {e}")
            raise

        return fake_exe_path

    def spawn_dummy_process(self, quest_id: str, fake_exe_path: str, exe_name: str, game_name: str, script_path: Optional[str] = None, theme_colors: Optional[Dict] = None, duration_minutes: int = 15, cat_selection: str = "Cat-1") -> subprocess.Popen:
        """Spawn a dummy process for game emulation."""
        if getattr(sys, "frozen", False):
            cmd = [fake_exe_path, "--dummy-mode", exe_name, game_name, str(duration_minutes), cat_selection]
            if theme_colors:
                cmd.append("--theme-colors")
                cmd.append(json.dumps(theme_colors))
            # Pin the child to this process's data folder: its own anchor is
            # the EXE creation folder, which may have no pointer file.
            env = os.environ.copy()
            env[DATA_DIR_ENV_VAR] = get_data_dir()
            process = subprocess.Popen(cmd, env=env)
        else:
            project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            entry = script_path or os.path.join(project_root, "main.py")
            env = os.environ.copy()
            env[DATA_DIR_ENV_VAR] = get_data_dir()
            existing = env.get("PYTHONPATH", "")
            env["PYTHONPATH"] = f"{project_root};{existing}" if existing else project_root

            cmd = [sys.executable, entry, "--dummy-mode", exe_name, game_name, str(duration_minutes), cat_selection]
            if theme_colors:
                cmd.append("--theme-colors")
                cmd.append(json.dumps(theme_colors))
            process = subprocess.Popen(cmd, cwd=project_root, env=env)

        self.active_processes[quest_id] = process
        return process

    def terminate_process(self, quest_id: str) -> None:
        """Terminate a specific process with forceful cleanup."""
        if quest_id in self.active_processes:
            process = self.active_processes[quest_id]
            if process.poll() is None:
                if os.name == 'nt':
                    try:
                        subprocess.run(
                            ['taskkill', '/F', '/T', '/PID', str(process.pid)],
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL,
                            check=False
                        )
                    except Exception as e:
                        logger.error(f"Forceful termination failed for PID {process.pid}: {e}")
                        process.terminate()
                else:
                    try:
                        import signal
                        os.killpg(os.getpgid(process.pid), signal.SIGTERM)
                    except Exception as e:
                        logger.error(f"Process group termination failed: {e}")
                        process.terminate()

                time.sleep(0.5)
            del self.active_processes[quest_id]

    def terminate_all_processes(self) -> None:
        """Terminate all active processes."""
        for quest_id in list(self.active_processes.keys()):
            self.terminate_process(quest_id)

    def is_process_running(self, quest_id: str) -> bool:
        """Check if a specific process is still running."""
        if quest_id in self.active_processes:
            return self.active_processes[quest_id].poll() is None
        return False
