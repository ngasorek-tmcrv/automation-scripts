"""
logger.py
Shared logging utility. Writes to both console and a dated log file in /logs/.
"""

import logging
import sys
from pathlib import Path
from datetime import datetime


def get_logger(script_name: str, log_dir: str = "logs") -> logging.Logger:
    """
    Create and return a logger that writes to console + a dated log file.

    Usage:
        from utils.logger import get_logger
        log = get_logger("my_script")
        log.info("Starting...")
        log.error("Something went wrong")
    """
    log_path = Path(log_dir)
    log_path.mkdir(parents=True, exist_ok=True)

    date_str = datetime.now().strftime("%Y-%m-%d")
    log_file = log_path / f"{script_name}_{date_str}.log"

    logger = logging.getLogger(script_name)
    logger.setLevel(logging.DEBUG)

    if not logger.handlers:
        fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s", "%Y-%m-%d %H:%M:%S")

        fh = logging.FileHandler(log_file, encoding="utf-8")
        fh.setFormatter(fmt)
        logger.addHandler(fh)

        ch = logging.StreamHandler(sys.stdout)
        ch.setFormatter(fmt)
        logger.addHandler(ch)

    return logger
