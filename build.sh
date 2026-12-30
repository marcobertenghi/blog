#!/usr/bin/env bash
set -e
export PATH="$PWD/.venv/bin:$PATH"

python3 src/main.py "/blog/"
