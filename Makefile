PYTHON ?= python3

.PHONY: bootstrap-runtime check-runtime check-core check-tooling test ci-linux ci-windows env-show

bootstrap-runtime:
	$(PYTHON) scripts/dev/bootstrap_python_runtime.py

check-runtime:
	$(PYTHON) scripts/ci/check_python_runtime_bootstrap.py

check-core:
	$(PYTHON) scripts/ci/check_repo_structure.py
	$(PYTHON) scripts/ci/check_traceability.py
	$(PYTHON) scripts/dev/validate_codex_assets.py

check-tooling:
	$(PYTHON) scripts/ci/check_python_tooling.py


test:
	$(PYTHON) -m unittest discover -s tests/unit -p 'test_phase0*.py'

ci-linux:
	$(PYTHON) scripts/ci/run_linux_validation.py

ci-windows:
	$(PYTHON) scripts/windows/run_windows_validation.py

env-show:
	$(PYTHON) scripts/dev/environment_loader.py
