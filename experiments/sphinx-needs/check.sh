#!/usr/bin/env bash
# Builds the slice with every warning as an error: wrong link targets, missing required fields or links.
set -euo pipefail
cd "$(dirname "$0")"
sphinx-build -W --keep-going -b html . _build/html
