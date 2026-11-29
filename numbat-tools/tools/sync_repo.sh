#!/bin/bash
# Copy build + verification tooling and layer source into the repo checkout (no HTML copies).
set -e
DST=/home/user/Year-9-Advanced/numbat-tools
rm -rf "$DST/tools" "$DST/src"; mkdir -p "$DST"
cp -r /home/user/work/tools "$DST/tools"; find "$DST/tools" -name __pycache__ -prune -exec rm -rf {} +
cp -r /home/user/work/src "$DST/src"
cp /home/user/work/NOTES.md "$DST/NOTES.md"
cp /home/user/work/nesa/s5.json "$DST/nesa_stage5.json"
