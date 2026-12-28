#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/check_project.py

# Quarto may prefer TinyTeX even when the system TeX provides fvextra.
if command -v kpsewhich >/dev/null && fvextra=$(kpsewhich fvextra.sty); then
  export TEXINPUTS="${TEXINPUTS:-}:$(dirname "$fvextra"):"
fi
quarto render -M latex-auto-install:false
