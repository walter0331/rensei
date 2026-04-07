#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
PYTHON_ROOT="$SCRIPT_DIR/../python"

python3 "$PYTHON_ROOT/validate_adapter.py" >/dev/null 2>&1 || true
