#!/usr/bin/env python3
"""Sandbox entrypoint: copy PREDICTED.json to /output (offline, no secrets)."""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "PREDICTED.json")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.exists(src):
        print("PREDICTED.json missing; run the bind step first", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "PREDICTED.json"))
    print("copied PREDICTED.json to", out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
