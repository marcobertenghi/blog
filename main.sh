#!/usr/bin/env bash
set -e

python3 src/main.py
python3 -m http.server 8888 --bind ::1 --directory public 
