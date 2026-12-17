"""
Centralized logging configuration.
"""

import logging
from pathlib import Path

from src.config import settings


def setup_logging(
    log_level: str | None = None,
    log_to_file: bool = True
) -> logging.Logger:
    """
    Configure and return the application logger.

    Parameters
    ----------
    log_level : str, optional
        Logging level such as DEBUG, INFO, WARNING,
        ERROR or CRITICAL.

    log_to_file : bool
        Whether to save logs to a file.

    Returns
    -------
    logging.Logger
        Configured application logger.
    """

    logger = logging.getLogger("house_price_prediction")

    # Avoid duplicate handlers
    if logger.handlers:
        return logger

    selected_level = (
        log_level or settings.LOG_LEVEL
    ).upper()

    valid_levels = {
        "DEBUG",
        "INFO",
        "WARNING",
        "ERROR",
        "CRITICAL",
    }

    if selected_level not in valid_levels:
        raise ValueError(
            f"Invalid logging level: {selected_level}"
        )

    logger.setLevel(
        getattr(logging, selected_level)
    )

    logger.propagate = False

    # Log format
    formatter = logging.Formatter(
        fmt=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(name)s | "
            "%(message)s"
        ),
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # Console handler
    console_handler = logging.StreamHandler()

    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)

    # File handler
    if log_to_file:

        settings.LOGS_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        log_path = (
            settings.LOGS_DIR
            / settings.LOG_FILE_NAME
        )

        file_handler = logging.FileHandler(
            log_path,
            encoding="utf-8"
        )

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger


def get_logger(name: str) -> logging.Logger:
    """
    Return a child logger for a module.

    Example:
        get_logger(__name__)
    """

    if not name or not name.strip():
        raise ValueError(
            "Logger name cannot be empty."
        )

    return logging.getLogger(
        f"house_price_prediction.{name}"
    )