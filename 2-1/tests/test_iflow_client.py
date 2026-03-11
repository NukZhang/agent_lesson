import sys
from pathlib import Path
from typing import Any, Dict

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from iflow_client import APIError, ConfigError, chat_once, load_config


def write_yaml(path: Path, content: str) -> None:
    path.write_text(content.strip() + "\n", encoding="utf-8")


def test_load_config_merges_example_and_local_secret(tmp_path: Path) -> None:
    config_dir = tmp_path / "config"
    config_dir.mkdir()

    write_yaml(
        config_dir / "config.example.yaml",
        """
        api:
          base_url: https://apis.iflow.cn/v1
          model: deepseek-v3
        """,
    )
    write_yaml(
        config_dir / "secrets.local.yaml",
        """
        api:
          api_key: sk-test-secret
          model: DeepSeek-V3
        """,
    )

    config = load_config(config_dir)

    assert config["api"]["base_url"] == "https://apis.iflow.cn/v1"
    assert config["api"]["api_key"] == "sk-test-secret"
    assert config["api"]["model"] == "DeepSeek-V3"


def test_load_config_requires_api_key(tmp_path: Path) -> None:
    config_dir = tmp_path / "config"
    config_dir.mkdir()

    write_yaml(
        config_dir / "config.example.yaml",
        """
        api:
          base_url: https://apis.iflow.cn/v1
          model: deepseek-v3
        """,
    )

    with pytest.raises(ConfigError, match="api_key"):
        load_config(config_dir)


def test_chat_once_returns_assistant_content(monkeypatch: pytest.MonkeyPatch) -> None:
    config = {
        "api": {
            "base_url": "https://apis.iflow.cn/v1",
            "api_key": "sk-test-secret",
            "model": "deepseek-v3",
        }
    }

    captured: Dict[str, Any] = {}

    class FakeResponse:
        status_code = 200

        def json(self) -> Dict[str, Any]:
            return {
                "choices": [
                    {
                        "message": {
                            "role": "assistant",
                            "content": "你好，我是 iFlow 助手。",
                        }
                    }
                ]
            }

        @property
        def text(self) -> str:
            return "ok"

    def fake_post(url: str, headers: Dict[str, str], json: Dict[str, Any], timeout: int) -> FakeResponse:
        captured["url"] = url
        captured["headers"] = headers
        captured["json"] = json
        captured["timeout"] = timeout
        return FakeResponse()

    monkeypatch.setattr("iflow_client.requests.post", fake_post)

    reply = chat_once(config, "你好")

    assert reply == "你好，我是 iFlow 助手。"
    assert captured["url"] == "https://apis.iflow.cn/v1/chat/completions"
    assert captured["headers"]["Authorization"] == "Bearer sk-test-secret"
    assert captured["json"]["model"] == "deepseek-v3"
    assert captured["json"]["messages"] == [{"role": "user", "content": "你好"}]


def test_chat_once_raises_api_error_on_http_failure(monkeypatch: pytest.MonkeyPatch) -> None:
    config = {
        "api": {
            "base_url": "https://apis.iflow.cn/v1",
            "api_key": "sk-test-secret",
            "model": "deepseek-v3",
        }
    }

    class FakeResponse:
        status_code = 401
        text = "unauthorized"

        def json(self) -> Dict[str, Any]:
            return {"error": "unauthorized"}

    def fake_post(url: str, headers: Dict[str, str], json: Dict[str, Any], timeout: int) -> FakeResponse:
        return FakeResponse()

    monkeypatch.setattr("iflow_client.requests.post", fake_post)

    with pytest.raises(APIError, match="401"):
        chat_once(config, "你好")


def test_chat_once_raises_api_error_on_business_failure(monkeypatch: pytest.MonkeyPatch) -> None:
    config = {
        "api": {
            "base_url": "https://apis.iflow.cn/v1",
            "api_key": "sk-test-secret",
            "model": "bad-model",
        }
    }

    class FakeResponse:
        status_code = 200
        text = '{"status":"435","msg":"Model not support","body":null}'

        def json(self) -> Dict[str, Any]:
            return {"status": "435", "msg": "Model not support", "body": None}

    def fake_post(url: str, headers: Dict[str, str], json: Dict[str, Any], timeout: int) -> FakeResponse:
        return FakeResponse()

    monkeypatch.setattr("iflow_client.requests.post", fake_post)

    with pytest.raises(APIError, match="Model not support"):
        chat_once(config, "你好")
