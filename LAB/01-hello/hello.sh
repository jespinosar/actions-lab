#!/usr/bin/env bash
set -euo pipefail

name="${1:-world}"
echo "Hello, ${name}!"

# GitHub shows whatever is written here on the run's summary page.
if [[ -n "${GITHUB_STEP_SUMMARY:-}" ]]; then
  echo "### Hello, ${name}!" >> "$GITHUB_STEP_SUMMARY"
fi
