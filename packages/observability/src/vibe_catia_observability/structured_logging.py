"""Structured logging utilities for Vibe CATIA services."""

from __future__ import annotations

from datetime import datetime, timezone
import json
import logging
from typing import Any


class JsonLogFormatter(logging.Formatter):
    """Format log records as deterministic JSON objects."""

    def __init__(self, *, required_fields: list[str] | None = None) -> None:
        super().__init__()
        self._required_fields = required_fields or [
            "timestamp",
            "level",
            "logger",
            "message",
            "correlation_id",
        ]

    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "correlation_id": getattr(record, "correlation_id", ""),
        }

        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)

        for key in self._required_fields:
            payload.setdefault(key, "")

        return json.dumps(payload, ensure_ascii=True, separators=(",", ":"), sort_keys=True)


def build_structured_logging_config(level: str = "INFO") -> dict[str, Any]:
    """Build a `logging.config.dictConfig`-compatible structured logging config."""
    return {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "json": {
                "()": "vibe_catia_observability.structured_logging.JsonLogFormatter",
            }
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "level": level,
                "formatter": "json",
            }
        },
        "root": {
            "level": level,
            "handlers": ["console"],
        },
    }
