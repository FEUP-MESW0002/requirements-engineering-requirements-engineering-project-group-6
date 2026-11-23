#!/usr/bin/env bash
# Exports the slice to _build/html, then fails on grammar errors (missing or invalid fields, unknown roles)
# or model errors (wrong link targets or counts). MODEL_CHECK=warn lets the HTML be written despite model errors.
set -euo pipefail
cd "$(dirname "$0")"
MODEL_CHECK=warn strictdoc export docs --config strictdoc_config.py --output-dir _build 2>&1 | tee _build.log
! grep -A20 "Model check failed" _build.log
