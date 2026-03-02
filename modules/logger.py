"""
Structured logging for the Sales Intelligence Automation System.
Creates logs/ folder, uses timestamped daily log files, and logs to console.
"""

import logging
import os
from datetime import datetime

LOG_DIR = os.getenv("LOG_DIR", "logs")
LOG_NAME_PREFIX = "sales"

# Create logs dir if it doesn't exist
os.makedirs(LOG_DIR, exist_ok=True)


def _log_filename() -> str:
    """Return timestamped daily log filename, e.g. sales_2025-03-02.log"""
    date_str = datetime.now().strftime("%Y-%m-%d")
    return os.path.join(LOG_DIR, f"{LOG_NAME_PREFIX}_{date_str}.log")


def _formatter() -> logging.Formatter:
    """Return a structured, readable log formatter."""
    return logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def get_logger(name: str = "sales_report") -> logging.Logger:
    """
    Return a configured logger with file (timestamped daily) and console handlers.
    """
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(logging.DEBUG)
    logger.propagate = False

    file_handler = logging.FileHandler(_log_filename(), encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(_formatter())
    logger.addHandler(file_handler)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(_formatter())
    logger.addHandler(console_handler)

    return logger
