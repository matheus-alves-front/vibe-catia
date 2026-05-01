# Python Runtime Bootstrap

Preferred setup for development and CI is a standard virtual environment:

1. install `python3-venv`
2. create `.venv`
3. install project dependencies (including `pydantic`)

Repository bootstrap script (approved equivalent):

```bash
python3 scripts/dev/bootstrap_python_runtime.py
```

Runtime verification:

```bash
python3 scripts/ci/check_python_runtime_bootstrap.py
```

If base environment cannot provide `venv`/`pip`, a temporary constrained fallback is supported for contracts work:

```bash
python3 scripts/dev/provision_pydantic_vendor.py
```

This provisions `pydantic` under:

- `.vendor/pydantic_deb/extracted/usr/lib/python3/dist-packages`

`packages/contracts` resolves `pydantic` from standard runtime first, then vendor fallback only when needed.
