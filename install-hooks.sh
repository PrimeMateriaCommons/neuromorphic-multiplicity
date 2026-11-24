#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
git config core.hooksPath "${SCRIPT_DIR}/.githooks"
echo "Git hooks installed successfully: core.hooksPath -> ${SCRIPT_DIR}/.githooks"
