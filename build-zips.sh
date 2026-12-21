#!/usr/bin/env bash
# Build one upload-ready ZIP per skill, for the Claude chat app (claude.ai).
# Usage: ./build-zips.sh [output-folder]      (default: ./dist)
set -euo pipefail
cd "$(dirname "$0")"
out="${1:-dist}"
mkdir -p "$out"
for d in */; do
  d="${d%/}"
  [ -f "$d/SKILL.md" ] || continue
  rm -f "${out:?}/$d.zip"
  zip -qr "$out/$d.zip" "$d" -x "*/__pycache__/*" "*.DS_Store"
  echo "built $out/$d.zip"
done
