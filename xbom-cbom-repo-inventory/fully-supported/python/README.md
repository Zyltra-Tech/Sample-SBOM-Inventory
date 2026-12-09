# Python Ecosystem Samples

This directory contains sample Python projects for testing the XBOM SBOM Engine's dependency extraction capabilities across all major Python packaging tools.

## Projects

| Directory | Package Manager | Description | Key Test Cases |
|-----------|----------------|-------------|----------------|
| [pip-project/](pip-project/) | pip | Data processing application | `requirements.txt`, `requirements-dev.txt`, `constraints.txt`, import alias mapping (`yaml` → `pyyaml`) |
| [poetry-project/](poetry-project/) | Poetry | Web API application | `pyproject.toml` + `poetry.lock`, extras dependencies, transitive resolution |
| [pipenv-project/](pipenv-project/) | Pipenv | CLI automation tool | `Pipfile` + `Pipfile.lock`, dev/prod separation, transitive dependencies with hashes |
| [wheel-metadata/](wheel-metadata/) | Wheel | Metadata extraction test | `METADATA`, `RECORD`, `WHEEL` files, `Requires-Dist` parsing with extras and markers |

## Ecosystem Coverage

- **Manifest files**: `requirements.txt`, `requirements.in`, `pyproject.toml`, `Pipfile`, `METADATA`
- **Lockfiles**: `poetry.lock`, `Pipfile.lock`
- **Constraint files**: `constraints.txt`
- **Dev dependency separation**: All projects include dev dependencies in separate sections
- **Import alias mapping**: Tests that `import yaml` maps to package `pyyaml`
- **Extras/optional dependencies**: `uvicorn[standard]`, `PySocks` via `socks` extra
- **Environment markers**: `chardet` via `use_chardet_on_py3` extra

## Expected Results

Expected extraction results are located in:

```
xbom-sample-inventory/expected-results/dependency-extraction/
├── python-pip.json
├── python-poetry.json
├── python-pipenv.json
└── python-wheel.json
```
