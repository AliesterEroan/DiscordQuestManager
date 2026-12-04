"""Logging configuration for Discord Quest Manager."""

import logging
import os
import sys
from logging.handlers import RotatingFileHandler
from datetime import datetime, timedelta

from core.path_resolver import get_data_dir


class LoggerWriter:
    """Redirect stdout/stderr to logger."""

    def __init__(self, level):
        self.level = level
        self._writing = False

    def write(self, message):
        text = message.rstrip()
        # Guard against recursion: logging's error handler writes to
        # sys.stderr, which is this object, which logs again - and so on
        # until RecursionError. A windowed build makes that path easy to hit.
        if not text or self._writing:
            return
        self._writing = True
        try:
            self.level(text)
        except Exception:
            pass
        finally:
            self._writing = False

    def flush(self):
        pass


def setup_logging():
    """Configure application logging with rotation and modern practices."""
    data_dir = get_data_dir()
    log_dir = os.path.join(data_dir, "log")
    os.makedirs(log_dir, exist_ok=True)

    # Suppress PIL/Pillow debug noise
    logging.getLogger('PIL').setLevel(logging.WARNING)
    logging.getLogger('PIL.PngImagePlugin').setLevel(logging.WARNING)
    logging.getLogger('PIL.Image').setLevel(logging.WARNING)

    # Main application log with rotation
    # A dummy-mode process is a copy of this exe running from the EXE creation
    # folder. Give it its own file so two processes never rotate app.log at
    # the same time.
    log_name = "dummy" if "--dummy-mode" in sys.argv else "app"
    log_file = os.path.join(log_dir, f'{log_name}.log')
    app_handler = RotatingFileHandler(
        log_file,
        maxBytes=5 * 1024 * 1024,  # 5MB max file size
        backupCount=5,  # Keep 5 backup files
        encoding='utf-8'
    )
    app_handler.setFormatter(
        logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
    )

    # Error log (separate file for errors only)
    error_log_file = os.path.join(log_dir, 'error.log')
    error_handler = RotatingFileHandler(
        error_log_file,
        maxBytes=2 * 1024 * 1024,  # 2MB max file size
        backupCount=3,  # Keep 3 backup files
        encoding='utf-8'
    )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(
        logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
    )

    # Console output is off by default. Keep the switch here for development,
    # but only build the handler when stdout actually exists - a windowed build
    # has none, and a StreamHandler(None) fails on every record it receives.
    if sys.stdout is not None:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(
            logging.Formatter(
                '%(levelname)s: %(message)s'
            )
        )

    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.DEBUG)
    root_logger.addHandler(app_handler)
    root_logger.addHandler(error_handler)
    # Uncomment for console output during development
    # if sys.stdout is not None:
    #     root_logger.addHandler(console_handler)

    logger = logging.getLogger(__name__)
    logger.info("Application starting...")
    logger.info(f"Log directory: {log_dir}")

    # Clean up old logs (older than 30 days)
    cleanup_old_logs(log_dir, max_age_days=30)

    # Redirect stdout/stderr to logger
    sys.stdout = LoggerWriter(logger.info)
    sys.stderr = LoggerWriter(logger.warning)

    return logger


def cleanup_old_logs(log_dir: str, max_age_days: int = 30) -> None:
    """Delete log files older than max_age_days, skipping the ones in use."""
    # setup_logging() opens these before calling us; Windows refuses to delete
    # an open file, and the failure logged a warning on every single start.
    active_logs = {"app.log", "dummy.log", "error.log", "settings.log", "settings_debug.log"}
    try:
        now = datetime.now()
        cutoff = now - timedelta(days=max_age_days)
        
        for filename in os.listdir(log_dir):
            if filename in active_logs:
                continue
            file_path = os.path.join(log_dir, filename)
            if os.path.isfile(file_path):
                file_mtime = datetime.fromtimestamp(os.path.getmtime(file_path))
                if file_mtime < cutoff:
                    try:
                        os.remove(file_path)
                        logger = logging.getLogger(__name__)
                        logger.info(f"Cleaned up old log file: {filename}")
                    except Exception as e:
                        logger = logging.getLogger(__name__)
                        logger.warning(f"Failed to clean up log file {filename}: {e}")
    except Exception as e:
        logger = logging.getLogger(__name__)
        logger.warning(f"Failed to clean up old logs: {e}")


def get_settings_logger():
    """Get a separate logger for settings dialog."""
    log_dir = os.path.join(get_data_dir(), "log")
    os.makedirs(log_dir, exist_ok=True)
    
    settings_log_file = os.path.join(log_dir, 'settings.log')
    settings_handler = RotatingFileHandler(
        settings_log_file,
        maxBytes=2 * 1024 * 1024,  # 2MB max file size
        backupCount=3,  # Keep 3 backup files
        encoding='utf-8'
    )
    settings_handler.setFormatter(
        logging.Formatter(
            '%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
    )
    
    settings_logger = logging.getLogger('settings')
    settings_logger.setLevel(logging.DEBUG)
    settings_logger.addHandler(settings_handler)
    
    return settings_logger
