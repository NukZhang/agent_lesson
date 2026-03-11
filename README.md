# agent_lesson

AI agent learning project organized by lesson folders in `[stage-section]` format.

## Current lessons

- `2-1`: simple iFlow chat completion demo with YAML-based local secrets

## Setup

```bash
python3 -m pip install -r requirements.txt
```

## Run lesson 2-1

```bash
python3 2-1/chat_cli.py "你好，介绍一下你自己"
```

## Secret config rule

- Put sensitive values in YAML files only.
- Keep local secrets in ignored files such as `2-1/config/secrets.local.yaml`.
- Commit safe examples only, such as `2-1/config/config.example.yaml`.

## Verified model for lesson 2-1

`deepseek-v3` has been verified against the provided iFlow key on March 11, 2026.
