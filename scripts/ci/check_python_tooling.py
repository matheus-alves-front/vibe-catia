#!/usr/bin/env python3
"""Validate Phase 01 Python tooling configuration."""

from __future__ import annotations

from pathlib import Path
import re
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[2]
PYPROJECT_PATH = ROOT / "pyproject.toml"
PRE_COMMIT_PATH = ROOT / ".pre-commit-config.yaml"
MAKEFILE_PATH = ROOT / "Makefile"
RUNTIME_BOOTSTRAP_SCRIPT = ROOT / "scripts/dev/bootstrap_python_runtime.py"
RUNTIME_CHECK_SCRIPT = ROOT / "scripts/ci/check_python_runtime_bootstrap.py"

REQUIRED_PYTEST_MARKERS = {
    "unit",
    "contract",
    "integration",
    "replay",
    "agent",
    "e2e",
    "windows",
}

EXPECTED_ENV_OVERLAY = ["environment", "deployment_file", "repo_defaults", "package_defaults"]


def fail(message: str) -> None:
    print(f"ERROR: {message}")
    sys.exit(1)


def assert_true(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def load_toml(path: Path) -> dict:
    try:
        return tomllib.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"Missing TOML file: {path}")
    except tomllib.TOMLDecodeError as exc:
        fail(f"Invalid TOML in {path}: {exc}")


def load_root_config() -> dict:
    return load_toml(PYPROJECT_PATH)


def validate_build_backend(root: dict) -> None:
    build_system = root.get("build-system", {})
    assert_true(build_system.get("build-backend") == "setuptools.build_meta", "Root build backend must be setuptools.build_meta")

    app_pyprojects = [
        ROOT / "apps/mcp_server/pyproject.toml",
        ROOT / "apps/agent_service/pyproject.toml",
        ROOT / "apps/operator_cli/pyproject.toml",
    ]
    for path in app_pyprojects:
        data = load_toml(path)
        app_build = data.get("build-system", {})
        assert_true(
            app_build.get("build-backend") == "setuptools.build_meta",
            f"App build backend mismatch in {path}",
        )


def validate_version_source(root: dict) -> None:
    project = root.get("project", {})
    dynamic = project.get("dynamic", [])
    assert_true("version" in dynamic, "Project must source version dynamically")
    assert_true("version" not in project, "Project must not define static version when dynamic source is configured")

    dynamic_section = root.get("tool", {}).get("setuptools", {}).get("dynamic", {})
    version_cfg = dynamic_section.get("version", {})
    version_files = version_cfg.get("file", [])
    assert_true("VERSION" in version_files, "Setuptools dynamic version must read VERSION file")

    version_path = ROOT / "VERSION"
    assert_true(version_path.exists(), "Missing VERSION file")
    value = version_path.read_text(encoding="utf-8").strip()
    assert_true(re.fullmatch(r"\d+\.\d+\.\d+", value) is not None, "VERSION file must contain semantic version")


def validate_optional_dependency_groups(root: dict) -> None:
    opt_deps = root.get("project", {}).get("optional-dependencies", {})

    dev = opt_deps.get("dev")
    assert_true(isinstance(dev, list), "Missing project optional dependency group: dev")
    for dep in ["ruff", "mypy", "pytest", "pytest-asyncio", "pre-commit", "coverage[toml]", "pydantic"]:
        assert_true(any(item.startswith(dep) for item in dev), f"Missing dev dependency for {dep}")

    windows_com = opt_deps.get("windows-com")
    assert_true(isinstance(windows_com, list), "Missing project optional dependency group: windows-com")
    assert_true(
        any("pywin32" in dep and "platform_system == 'Windows'" in dep for dep in windows_com),
        "windows-com optional dependency must include pywin32 with Windows marker",
    )


def validate_ruff(root: dict) -> None:
    ruff = root.get("tool", {}).get("ruff")
    assert_true(isinstance(ruff, dict), "Missing [tool.ruff] config")

    lint = root.get("tool", {}).get("ruff", {}).get("lint")
    assert_true(isinstance(lint, dict), "Missing [tool.ruff.lint] config")
    select = set(lint.get("select", []))
    for rule in {"E", "F", "I", "D"}:
        assert_true(rule in select, f"Ruff select must include {rule}")

    pydoc = lint.get("pydocstyle", {})
    assert_true(pydoc.get("convention") == "google", "Ruff pydocstyle convention must be configured")


def validate_mypy(root: dict) -> None:
    mypy = root.get("tool", {}).get("mypy")
    assert_true(isinstance(mypy, dict), "Missing [tool.mypy] config")
    assert_true(mypy.get("python_version") == "3.11", "mypy python_version must be 3.11")
    assert_true(mypy.get("disallow_untyped_defs") is True, "mypy must disallow untyped defs")


def validate_pytest(root: dict) -> None:
    pytest = root.get("tool", {}).get("pytest", {}).get("ini_options")
    assert_true(isinstance(pytest, dict), "Missing [tool.pytest.ini_options] config")

    markers = pytest.get("markers", [])
    marker_names = {m.split(":", 1)[0].strip() for m in markers}
    missing = REQUIRED_PYTEST_MARKERS.difference(marker_names)
    assert_true(not missing, f"Missing pytest markers: {sorted(missing)}")

    assert_true(pytest.get("asyncio_mode") == "auto", "pytest asyncio_mode must be auto")
    assert_true(
        pytest.get("asyncio_default_fixture_loop_scope") == "function",
        "pytest-asyncio default fixture loop scope must be function",
    )


def validate_pre_commit() -> None:
    assert_true(PRE_COMMIT_PATH.exists(), "Missing .pre-commit-config.yaml")
    content = PRE_COMMIT_PATH.read_text(encoding="utf-8")
    for token in ["ruff", "ruff-format", "mypy", "pre-commit-hooks"]:
        assert_true(token in content, f"Pre-commit config missing token: {token}")


def validate_coverage_thresholds(root: dict) -> None:
    coverage_run = root.get("tool", {}).get("coverage", {}).get("run", {})
    coverage_report = root.get("tool", {}).get("coverage", {}).get("report", {})
    assert_true(coverage_run.get("branch") is True, "Coverage must enable branch mode")
    assert_true(coverage_report.get("show_missing") is True, "Coverage report should show missing lines")

    workspace_packages = root.get("tool", {}).get("vibe_catia", {}).get("workspace", {}).get("packages", [])
    expected_modules = {f"vibe_catia_{Path(path).name}" for path in workspace_packages}

    source_pkgs = set(coverage_run.get("source_pkgs", []))
    missing_sources = expected_modules.difference(source_pkgs)
    assert_true(not missing_sources, f"Coverage source_pkgs missing modules: {sorted(missing_sources)}")

    thresholds = (
        root.get("tool", {})
        .get("vibe_catia", {})
        .get("coverage", {})
        .get("package_thresholds", {})
    )
    assert_true(isinstance(thresholds, dict), "Missing [tool.vibe_catia.coverage.package_thresholds]")

    missing_thresholds = expected_modules.difference(thresholds.keys())
    assert_true(not missing_thresholds, f"Coverage thresholds missing modules: {sorted(missing_thresholds)}")

    for module_name, threshold in thresholds.items():
        assert_true(isinstance(threshold, int), f"Coverage threshold for {module_name} must be integer")
        assert_true(0 <= threshold <= 100, f"Coverage threshold for {module_name} must be between 0 and 100")


def validate_structured_logging(root: dict) -> None:
    logging_cfg = root.get("tool", {}).get("vibe_catia", {}).get("logging", {})
    assert_true(isinstance(logging_cfg, dict), "Missing [tool.vibe_catia.logging]")
    assert_true(logging_cfg.get("formatter") == "json", "Structured logging formatter must be json")

    required = set(logging_cfg.get("required_fields", []))
    expected = {"timestamp", "level", "logger", "message", "correlation_id"}
    assert_true(expected.issubset(required), "Structured logging required_fields missing mandatory keys")

    formatter_impl = ROOT / "packages/observability/src/vibe_catia_observability/structured_logging.py"
    assert_true(formatter_impl.exists(), "Missing structured logging formatter implementation")


def validate_environment_loading(root: dict) -> None:
    env_cfg = root.get("tool", {}).get("vibe_catia", {}).get("environment", {})
    assert_true(isinstance(env_cfg, dict), "Missing [tool.vibe_catia.environment]")
    assert_true(env_cfg.get("prefix") == "VIBE_CATIA_", "Environment prefix must be VIBE_CATIA_")
    assert_true(env_cfg.get("overlay_order") == EXPECTED_ENV_OVERLAY, "Environment overlay order mismatch")

    required_keys = env_cfg.get("required_keys", [])
    assert_true(isinstance(required_keys, list) and required_keys, "Environment required_keys must be configured")

    env_example = (ROOT / ".env.example").read_text(encoding="utf-8")
    for key in required_keys:
        assert_true(key in env_example, f"Missing environment key in .env.example: {key}")

    loader_impl = ROOT / "scripts/dev/environment_loader.py"
    assert_true(loader_impl.exists(), "Missing environment loader implementation script")


def validate_validation_scripts() -> None:
    linux_script = ROOT / "scripts/ci/run_linux_validation.py"
    windows_script = ROOT / "scripts/windows/run_windows_validation.py"

    assert_true(linux_script.exists(), "Missing Linux validation script")
    assert_true(windows_script.exists(), "Missing Windows validation script")


def validate_task_runner() -> None:
    assert_true(MAKEFILE_PATH.exists(), "Missing Makefile")
    content = MAKEFILE_PATH.read_text(encoding="utf-8")
    for target in [
        "bootstrap-runtime",
        "check-runtime",
        "check-core",
        "check-tooling",
        "test",
        "ci-linux",
        "ci-windows",
        "env-show",
    ]:
        assert_true(f"{target}:" in content, f"Makefile missing target: {target}")


def validate_runtime_bootstrap_scripts() -> None:
    assert_true(RUNTIME_BOOTSTRAP_SCRIPT.exists(), "Missing runtime bootstrap script")
    assert_true(RUNTIME_CHECK_SCRIPT.exists(), "Missing runtime bootstrap check script")


def main() -> None:
    root = load_root_config()
    validate_build_backend(root)
    validate_version_source(root)
    validate_optional_dependency_groups(root)
    validate_ruff(root)
    validate_mypy(root)
    validate_pytest(root)
    validate_pre_commit()
    validate_coverage_thresholds(root)
    validate_structured_logging(root)
    validate_environment_loading(root)
    validate_validation_scripts()
    validate_runtime_bootstrap_scripts()
    validate_task_runner()
    print("OK: Phase 01 tooling configuration is present and consistent.")


if __name__ == "__main__":
    main()
