"""Environment overlay precedence tests for Phase 01."""

from __future__ import annotations

from pathlib import Path
import os
import tempfile
import unittest

from scripts.dev.environment_loader import load_environment


class EnvironmentLoaderTests(unittest.TestCase):
    def test_overlay_precedence(self) -> None:
        key = "VIBE_CATIA_ENV"

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            repo_defaults = tmp_path / "repo.env"
            deployment = tmp_path / "deployment.env"

            repo_defaults.write_text(f"{key}=repo-default\n", encoding="utf-8")
            deployment.write_text(f"{key}=deployment\n", encoding="utf-8")

            old = os.environ.get(key)
            os.environ[key] = "environment"
            try:
                result = load_environment(
                    [key],
                    package_defaults={key: "package-default"},
                    repo_defaults_file=repo_defaults,
                    deployment_file=deployment,
                )
            finally:
                if old is None:
                    os.environ.pop(key, None)
                else:
                    os.environ[key] = old

            self.assertEqual(result[key], "environment")

    def test_package_defaults_used_as_last_resort(self) -> None:
        key = "VIBE_CATIA_WORKER_MODE"
        result = load_environment([key], package_defaults={key: "mock"})
        self.assertEqual(result[key], "mock")


if __name__ == "__main__":
    unittest.main()
