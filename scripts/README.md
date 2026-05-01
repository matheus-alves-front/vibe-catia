# scripts/

Automation entrypoints grouped by lifecycle:

- `dev/`: local development helpers and environment utilities
- `ci/`: Linux-safe validation and policy checks
- `release/`: release preparation workflows
- `windows/`: Windows-specific validation and runtime checks

Primary execution commands:

- `python3 scripts/dev/bootstrap_python_runtime.py`
- `python3 scripts/ci/check_python_runtime_bootstrap.py`
- `python3 scripts/ci/run_linux_validation.py`
- `python3 scripts/windows/run_windows_validation.py`
- `python3 scripts/dev/provision_pydantic_vendor.py`
