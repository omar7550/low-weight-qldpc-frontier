#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ -f CHECKSUMS ]] && command -v sha256sum >/dev/null 2>&1; then
  sha256sum -c --quiet CHECKSUMS
fi
python3 -O verify.py "$@"
