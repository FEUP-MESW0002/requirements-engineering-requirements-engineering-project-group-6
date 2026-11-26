#!/usr/bin/env bash
# Builds the documentation from scratch (-E, so cached pages never hide a warning) with every warning as an error: missing basic attributes, values outside their lists, broken links.
set -euo pipefail
cd "$(dirname "$0")"
sphinx-build -E -W --keep-going -b html . _build/html
