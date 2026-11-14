"""
XBOM Sample — Configuration Loader.

IMPORTANT SBOM TEST CASE: This module imports 'yaml', which is provided by the
PyPI package 'pyyaml'. This is a classic import alias mapping scenario:

    import yaml       →  pip install pyyaml
    from yaml import  →  pip install pyyaml

An SBOM scanner must correctly resolve the import name 'yaml' to the package
name 'pyyaml' when performing source-to-dependency mapping.
"""

import os
from pathlib import Path
from typing import Any

import yaml


# Default configuration values
DEFAULTS: dict[str, Any] = {
    "date_format": "%Y-%m-%d",
    "fill_strategy": "mean",
    "date_columns": [],
    "api": {
        "base_url": "https://api.example.com",
        "timeout": 30,
        "retries": 3,
    },
    "output": {
        "format": "csv",
        "compression": None,
    },
}


def load_config(path: str) -> dict[str, Any]:
    """
    Load configuration from a YAML file.

    Falls back to default values if the file does not exist. Values from the
    file are merged on top of DEFAULTS so that unspecified keys retain their
    default values.

    Args:
        path: Path to the YAML configuration file.

    Returns:
        Merged configuration dictionary.
    """
    config = DEFAULTS.copy()

    config_path = Path(path)
    if config_path.exists():
        with open(config_path, "r", encoding="utf-8") as f:
            # yaml.safe_load is used to prevent arbitrary code execution
            file_config = yaml.safe_load(f)

        if isinstance(file_config, dict):
            config = _deep_merge(config, file_config)

    # Allow environment variable overrides
    env_base_url = os.environ.get("APP_API_BASE_URL")
    if env_base_url:
        config.setdefault("api", {})["base_url"] = env_base_url

    return config


def save_config(config: dict[str, Any], path: str) -> None:
    """
    Save a configuration dictionary to a YAML file.

    Args:
        config: Configuration dictionary to serialize.
        path: Destination file path.
    """
    with open(path, "w", encoding="utf-8") as f:
        yaml.dump(
            config,
            f,
            default_flow_style=False,
            sort_keys=True,
            allow_unicode=True,
        )


def _deep_merge(base: dict, override: dict) -> dict:
    """Recursively merge override into base."""
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = value
    return result
