#!/usr/bin/env bash
# Inside WSL2 Ubuntu:  uv sync --frozen && bash scripts/reproduce.sh
# inputs/units.csv is committed (scripts/build_units.py is the hand coding of the 71 comparisons from the registered findings of the 24 source experiments).
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
uv run --frozen python scripts/analyze.py
