#!/usr/bin/env bash
# Restaura el tema Plymouth anterior (por defecto zion-matrix) y regenera initramfs.
set -euo pipefail
[[ "${EUID:-$(id -u)}" -eq 0 ]] || { echo "Ejecutá con sudo: sudo $0" >&2; exit 1; }
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PREV="$(cat "$DIR/.prev-theme" 2>/dev/null || echo zion-matrix)"
plymouth-set-default-theme "$PREV"
if command -v reinstall-kernels >/dev/null 2>&1; then
  reinstall-kernels
elif command -v dracut-rebuild >/dev/null 2>&1; then
  dracut-rebuild
else
  plymouth-set-default-theme -R "$PREV"
fi
echo "✓ Restaurado tema Plymouth: $PREV"
