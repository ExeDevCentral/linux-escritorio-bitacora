#!/usr/bin/env bash
# Instala el tema Plymouth "proyecto-humano" (EndeavourOS dracut + systemd-boot).
# Rollback garantizado: ./rollback.sh restaura zion-matrix.
set -euo pipefail
if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then
  echo "Ejecutá con sudo: sudo $0" >&2
  exit 1
fi
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DIST="$DIR/dist"
TARGET="/usr/share/plymouth/themes/proyecto-humano"
[[ -f "$DIST/proyecto-humano.script" ]] || { echo "Falta dist/. Corré primero: python3 $DIR/build.py" >&2; exit 1; }

prev="$(plymouth-set-default-theme 2>/dev/null || echo zion-matrix)"
[[ "$prev" != "proyecto-humano" ]] && printf '%s\n' "$prev" > "$DIR/.prev-theme"

mkdir -p "$TARGET"
cp -a "$DIST/." "$TARGET/"
chown -R root:root "$TARGET"
chmod 644 "$TARGET"/*

plymouth-set-default-theme proyecto-humano
echo "✓ Tema Plymouth fijado: proyecto-humano (anterior guardado: ${prev})"

if command -v reinstall-kernels >/dev/null 2>&1; then
  echo "▸ Regenerando initramfs con reinstall-kernels..."
  reinstall-kernels
elif command -v dracut-rebuild >/dev/null 2>&1; then
  dracut-rebuild
else
  plymouth-set-default-theme -R proyecto-humano
fi
echo "✓ Listo. Probá al reiniciar (rollback: sudo $DIR/rollback.sh)."
