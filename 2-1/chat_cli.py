import argparse
import sys
from pathlib import Path

from iflow_client import APIError, ConfigError, chat_once, load_config


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Simple iFlow chat demo for lesson 2-1.")
    parser.add_argument("message", help="User message sent to the model.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    config_dir = Path(__file__).resolve().parent / "config"

    try:
        config = load_config(config_dir)
        reply = chat_once(config, args.message)
    except (ConfigError, APIError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(reply)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
