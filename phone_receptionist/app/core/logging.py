"""
Logging configuration
AI Receptionist Platform
"""

from __future__ import annotations

import logging
import logging.config
from typing import Any


def _get_log_level() -> str:
    """
    Safely resolve the configured log level.

    Falls back to INFO if settings cannot be imported or the configured value
    is missing / invalid.
    """
    try:
        from app.core.config import settings

        level = getattr(settings, "LOG_LEVEL", "INFO")
        if not isinstance(level, str):
            return "INFO"
        return level.upper()
    except Exception:
        return "INFO"


def get_logger(name: str) -> logging.Logger:
    """
    Return a named logger for application modules.
    """
    return logging.getLogger(name)


def configure_logging() -> None:
    """
    Configure application-wide logging.

    This sets up:
    - root logger
    - app logger
    - uvicorn logger
    - uvicorn access logger
    """
    log_level = _get_log_level()

    logging_config: dict[str, Any] = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "default": {
                "format": "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
                "datefmt": "%Y-%m-%d %H:%M:%S",
            },
            "access": {
                "format": '%(asctime)s | %(levelname)-8s | %(name)s | %(message)s',
                "datefmt": "%Y-%m-%d %H:%M:%S",
            },
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "formatter": "default",
                "level": log_level,
            },
            "access_console": {
                "class": "logging.StreamHandler",
                "formatter": "access",
                "level": log_level,
            },
        },
        "root": {
            "handlers": ["console"],
            "level": log_level,
        },
        "loggers": {
            "app": {
                "handlers": ["console"],
                "level": log_level,
                "propagate": False,
            },
            "uvicorn": {
                "handlers": ["console"],
                "level": log_level,
                "propagate": False,
            },
            "uvicorn.error": {
                "handlers": ["console"],
                "level": log_level,
                "propagate": False,
            },
            "uvicorn.access": {
                "handlers": ["access_console"],
                "level": log_level,
                "propagate": False,
            },
        },
    }

    logging.config.dictConfig(logging_config)

    logger = logging.getLogger("app")
    logger.info("Logging configured successfully.")