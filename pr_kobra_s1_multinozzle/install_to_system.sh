#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
# ROOT = OrcaSlicer config root when script is in user/default/pr_kobra_s1_multinozzle
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SYS="$ROOT/system/Anycubic"
SRC="$(cd "$(dirname "$0")/Anycubic" && pwd)"
cp -a "$SRC/." "$SYS/"
echo "Copied profiles to $SYS"
echo "Re-run vendor index merge via build script or apply ANYCUBIC_JSON_PATCH.md manually."
