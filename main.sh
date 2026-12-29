#!/usr/bin/env bash
set -e
python3 src/main.py --preview
python3 -m http.server 8888 --bind 127.0.0.1 --directory .preview
