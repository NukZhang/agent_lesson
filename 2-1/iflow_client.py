from pathlib import Path
from typing import Any, Dict

import requests
import yaml


class ConfigError(Exception):
    pass


class APIError(Exception):
    pass


def deep_merge(base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
    merged = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = deep_merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def read_yaml(path: Path) -> Dict[str, Any]:
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle) or {}
    if not isinstance(data, dict):
        raise ConfigError(f"Invalid YAML object in {path}")
    return data


def load_config(config_dir: Path) -> Dict[str, Any]:
    example_config = read_yaml(config_dir / "config.example.yaml")
    local_secrets = read_yaml(config_dir / "secrets.local.yaml")
    config = deep_merge(example_config, local_secrets)

    api_key = config.get("api", {}).get("api_key")
    if not api_key:
        raise ConfigError("Missing api.api_key in config files")

    return config


def chat_once(config: Dict[str, Any], message: str) -> str:
    api_config = config["api"]
    response = requests.post(
        f"{api_config['base_url'].rstrip('/')}/chat/completions",
        headers={
            "Authorization": f"Bearer {api_config['api_key']}",
            "Content-Type": "application/json",
        },
        json={
            "model": api_config["model"],
            "messages": [{"role": "user", "content": message}],
        },
        timeout=60,
    )

    if response.status_code >= 400:
        raise APIError(f"iFlow API request failed with status {response.status_code}: {response.text[:200]}")

    data = response.json()
    if data.get("status") not in (None, "200", 200):
        message = data.get("msg") or "unknown iFlow business error"
        raise APIError(f"iFlow API business error {data.get('status')}: {message}")

    content = data.get("choices", [{}])[0].get("message", {}).get("content")
    if not content:
        raise APIError("iFlow API response did not contain assistant content")

    return content
