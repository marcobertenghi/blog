#!/usr/bin/env bash
export PATH="$PWD/.venv/bin:$PATH"
python3 -m unittest discover -s src
