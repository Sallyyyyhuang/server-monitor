#!/usr/bin/env python3
"""Server Health Monitor — checks system metrics and alerts on issues."""

import sys
from src.config import load_config


def main():
    config = load_config()
    print("Server Monitor")
    print("=" * 40)
    print(f"Loaded config with thresholds: {config['thresholds']}")
    print("\n(Collectors will be added in next phases)")


if __name__ == "__main__":
    main()
