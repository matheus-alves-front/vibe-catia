"""Structured logging baseline tests for Phase 01."""

from __future__ import annotations

import json
import logging
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
OBS_SRC = ROOT / "packages" / "observability" / "src"

if str(OBS_SRC) not in sys.path:
    sys.path.insert(0, str(OBS_SRC))

from vibe_catia_observability import JsonLogFormatter, build_structured_logging_config  # noqa: E402


class StructuredLoggingTests(unittest.TestCase):
    def test_json_formatter_emits_required_fields(self) -> None:
        formatter = JsonLogFormatter()
        record = logging.LogRecord(
            name="vibe.tests",
            level=logging.INFO,
            pathname=__file__,
            lineno=10,
            msg="hello %s",
            args=("world",),
            exc_info=None,
        )
        record.correlation_id = "corr-123"

        payload = json.loads(formatter.format(record))

        self.assertEqual(payload["message"], "hello world")
        self.assertEqual(payload["correlation_id"], "corr-123")
        for key in ["timestamp", "level", "logger", "message", "correlation_id"]:
            self.assertIn(key, payload)

    def test_structured_logging_dict_config_shape(self) -> None:
        config = build_structured_logging_config(level="DEBUG")

        self.assertEqual(config["version"], 1)
        self.assertIn("json", config["formatters"])
        self.assertEqual(config["handlers"]["console"]["formatter"], "json")
        self.assertEqual(config["root"]["level"], "DEBUG")


if __name__ == "__main__":
    unittest.main()
