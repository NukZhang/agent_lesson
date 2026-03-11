# 2-1 iFlow Chat Design

## Goal

Create lesson `2-1` as a minimal, runnable example that calls the iFlow chat completion API from Python.

## Constraints

- Course content is organized by `[stage-section]` folders.
- Sensitive values must live in YAML files and be ignored by git.
- The repository should keep a committed example config but never commit live secrets.
- The example should stay simple enough for learning API fundamentals.

## Design

### Structure

- `2-1/chat_cli.py`: command-line entrypoint for single-turn chat.
- `2-1/iflow_client.py`: focused API client and config loader.
- `2-1/config/config.example.yaml`: committed safe example config.
- `2-1/config/secrets.local.yaml`: ignored local secret config with real key.
- `2-1/tests/test_iflow_client.py`: unit tests for config loading and request behavior.

### Configuration

Split config into:

- public, shareable defaults in `config.example.yaml`
- local secrets in `secrets.local.yaml`

The loader will merge both files, with `secrets.local.yaml` taking precedence.

### Runtime Flow

1. Read YAML config files.
2. Build the iFlow chat completion request.
3. Send a single user message to `https://apis.iflow.cn/v1/chat/completions`.
4. Print the assistant reply in the terminal.

### Error Handling

- Missing config file or API key: raise a clear error.
- HTTP failure: raise an error including status code and response body snippet.
- Missing response content: raise an error instead of printing empty output.

### Testing

- Config merge behavior.
- Missing API key failure.
- Successful reply parsing with mocked HTTP call.
- HTTP error handling with mocked HTTP call.
