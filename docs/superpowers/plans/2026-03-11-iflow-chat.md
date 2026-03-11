# 2-1 iFlow Chat Implementation Plan

> **For agentic workers:** REQUIRED: Use superpowers:subagent-driven-development (if subagents available) or superpowers:executing-plans to implement this plan. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a runnable `2-1` lesson that performs a simple iFlow chat completion using YAML-based local secrets.

**Architecture:** Use a small Python module split between config/API logic and a CLI wrapper. Keep secrets in an ignored YAML file and commit only a safe example config plus docs.

**Tech Stack:** Python 3, `requests`, `PyYAML`, `pytest`

---

## Chunk 1: Test-first API client

### Task 1: Config merge and validation

**Files:**
- Create: `2-1/tests/test_iflow_client.py`
- Create: `2-1/iflow_client.py`

- [ ] **Step 1: Write the failing test**

Add tests for merging example config with local secrets and failing on missing API key.

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest 2-1/tests/test_iflow_client.py -q`
Expected: FAIL because the module does not exist yet.

- [ ] **Step 3: Write minimal implementation**

Implement YAML loading, config merge, and API key validation.

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest 2-1/tests/test_iflow_client.py -q`
Expected: PASS for config tests.

## Chunk 2: Test-first request flow

### Task 2: Chat completion request and response parsing

**Files:**
- Modify: `2-1/tests/test_iflow_client.py`
- Modify: `2-1/iflow_client.py`

- [ ] **Step 1: Write the failing test**

Add tests for successful response parsing and HTTP error handling using mocked `requests.post`.

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest 2-1/tests/test_iflow_client.py -q`
Expected: FAIL because chat request behavior is not implemented yet.

- [ ] **Step 3: Write minimal implementation**

Implement the request method and explicit response validation.

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest 2-1/tests/test_iflow_client.py -q`
Expected: PASS.

## Chunk 3: CLI and course assets

### Task 3: Lesson entrypoint and safe config files

**Files:**
- Create: `2-1/chat_cli.py`
- Create: `2-1/config/config.example.yaml`
- Create: `2-1/config/secrets.local.yaml`
- Create: `.gitignore`
- Create: `requirements.txt`
- Create: `README.md`

- [ ] **Step 1: Write the failing test**

Skip dedicated CLI tests for this first lesson; verify the CLI by direct execution after unit tests are green.

- [ ] **Step 2: Run verification command**

Run: `python3 2-1/chat_cli.py "你好"`
Expected: it fails clearly if local secret config is absent or invalid.

- [ ] **Step 3: Write minimal implementation**

Add CLI wiring, example config, ignored secret file, and setup instructions.

- [ ] **Step 4: Run verification to confirm expected behavior**

Run: `python3 2-1/chat_cli.py "你好"`
Expected: prints assistant content when valid config is present.
