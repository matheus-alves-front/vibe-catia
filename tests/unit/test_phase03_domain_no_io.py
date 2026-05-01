"""No-I/O enforcement checks for domain package source files."""

from __future__ import annotations

import ast
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
DOMAIN_SRC = ROOT / "packages" / "domain" / "src" / "vibe_catia_domain"

_BANNED_IMPORT_ROOTS = {
    "aiohttp",
    "http",
    "httpx",
    "os",
    "pathlib",
    "requests",
    "socket",
    "subprocess",
    "urllib",
    "win32com",
}

_BANNED_CALL_NAMES = {"open"}


class DomainNoIoTests(unittest.TestCase):
    def test_domain_source_has_no_io_imports_or_open_calls(self) -> None:
        violations: list[str] = []
        for path in sorted(DOMAIN_SRC.glob("*.py")):
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))

            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        root = alias.name.split(".", 1)[0]
                        if root in _BANNED_IMPORT_ROOTS:
                            violations.append(f"{path.name}: banned import {alias.name!r}")
                elif isinstance(node, ast.ImportFrom) and node.module:
                    root = node.module.split(".", 1)[0]
                    if root in _BANNED_IMPORT_ROOTS:
                        violations.append(f"{path.name}: banned import-from {node.module!r}")
                elif isinstance(node, ast.Call):
                    if isinstance(node.func, ast.Name) and node.func.id in _BANNED_CALL_NAMES:
                        violations.append(f"{path.name}: banned call {node.func.id}()")

        self.assertEqual(violations, [], "\n".join(violations))


if __name__ == "__main__":
    unittest.main()
