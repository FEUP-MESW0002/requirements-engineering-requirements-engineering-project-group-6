#!/usr/bin/env bash
# Builds the documentation with every warning as an error: missing basic attributes, values outside their lists, broken links.
set -euo pipefail
cd "$(dirname "$0")"
sphinx-build -W --keep-going -b html . _build/html
