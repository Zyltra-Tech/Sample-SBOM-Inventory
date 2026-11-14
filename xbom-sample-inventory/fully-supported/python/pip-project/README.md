# XBOM Sample: pip Data Processing Application

A sample Python data processing application using pip for dependency management.
This project is a test fixture for the XBOM SBOM Engine.

## Purpose

Tests the XBOM scanner's ability to extract dependencies from:

- `requirements.txt` — Pinned production dependencies
- `requirements.in` — Unpinned input file (pip-compile source)
- `requirements-dev.txt` — Development dependencies with `-r` file reference
- `constraints.txt` — Version constraint file

## Key Test Cases

### Import Alias Mapping

This project specifically tests **import alias resolution** — where the Python
import name differs from the PyPI package name:

| Import Statement | PyPI Package |
|-----------------|--------------|
| `import yaml` | `pyyaml` |
| `from dateutil import ...` | `python-dateutil` |

An SBOM scanner should detect that source files importing `yaml` depend on the
`pyyaml` package, not a (non-existent) package literally named `yaml`.

### Constraint Files

The `constraints.txt` file restricts version ranges but does not introduce new
dependencies. The scanner should understand that constraints modify resolution
but are not themselves dependency declarations.

## Dependencies

### Production

| Package | Version | Notes |
|---------|---------|-------|
| pandas | 2.1.4 | DataFrame processing |
| numpy | 1.26.2 | Numerical computing |
| requests | 2.31.0 | HTTP client |
| python-dateutil | 2.8.2 | Date/time utilities (imported as `dateutil`) |
| click | 8.1.7 | CLI framework |
| pyyaml | 6.0.1 | YAML parser (imported as `yaml`) |

### Development

| Package | Version |
|---------|---------|
| pytest | 7.4.3 |
| pytest-cov | 4.1.0 |
| black | 23.12.0 |
| mypy | 1.7.1 |
| flake8 | 6.1.0 |

## File Structure

```
pip-project/
├── README.md
├── requirements.txt          # Pinned production deps
├── requirements.in           # Unpinned input file
├── requirements-dev.txt      # Dev deps (references requirements.txt)
├── constraints.txt           # Version constraints
└── src/
    ├── main.py               # CLI entry point (click, pandas, numpy, requests, yaml)
    ├── processor.py           # Data processing (pandas, numpy, dateutil)
    ├── api_client.py          # HTTP client (requests)
    └── config.py              # Configuration loader (yaml → pyyaml)
```

## Note

This is a **sample fixture** for SBOM testing. The code is illustrative and is
not intended to be executed as a real application.
