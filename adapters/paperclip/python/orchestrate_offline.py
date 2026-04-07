#!/usr/bin/env python3

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(script: str, *args: str) -> None:
    subprocess.run(["python3", str(ROOT / script), *args], check=True)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python3 adapters/paperclip/python/orchestrate_offline.py /absolute/workspace/path", file=sys.stderr)
        return 1

    workspace = argv[1]
    run("generate_bundle.py", workspace)
    run("generate_org_seed.py", workspace)
    run("generate_provisioning.py")
    run("apply_plan.py")
    run("generate_issue_sync.py")
    run("validate_adapter.py")
    print("Generated full offline Paperclip adapter pipeline.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
