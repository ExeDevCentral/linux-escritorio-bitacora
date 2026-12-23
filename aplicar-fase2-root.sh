#!/usr/bin/env bash
# ==============================================================================
# aplicar-fase2-root.sh — Endurecimiento y Fluidez de Sistema (Fase 2)
# Ejecutar manualmente con:
#   sudo /home/exeq/Proyectos/linux-escritorio-correcciones-programas/aplicar-fase2-root.sh
# Opcional: agregar --upgrade para ejecutar también 'pacman -Syu'
# ==============================================================================
set -euo pipefail

if [ "$EUID" -ne 0 ]; then
  echo "Error: ejecutar con sudo." >&2
  exit 1
fi

DO_UPGRADE=0
if [ "${1:-}" = "--upgrade" ]; then
  DO_UPGRADE=1
fi

SRC_BLINDAJE="/home/exeq/.local/bin/blindaje-seguridad"
DST_BLINDAJE="/usr/local/bin/titan-blindaje-root.sh"
FW_BACKUP="/root/backup-firewalld-2026-12-23"

echo "[1/7] Validando e instalando titan-blindaje-root.sh (propiedad root:root, modo 755)..."
if [ ! -f "$SRC_BLINDAJE" ]; then
  echo "Error: no existe $SRC_BLINDAJE" >&2
  exit 1
fi
bash -n "$SRC_BLINDAJE"
install -o root -g root -m 755 "$SRC_BLINDAJE" "$DST_BLINDAJE"
SRC_HW="/home/exeq/.local/bin/titan-hardware-root"
DST_HW="/usr/local/bin/optimizar-todo-hardware.sh"
if [ -f "$SRC_HW" ]; then
  bash -n "$SRC_HW"
  install -o root -g root -m 755 "$SRC_HW" "$DST_HW"
  echo "  [OK] Instalado $DST_HW (propiedad root:root, modo 755)"
fi

echo "[2/7] Ejecutando titan-blindaje-root.sh actualizado..."
# Aplica sysctl (split_lock_mitigate=1, compaction_proactiveness=20),
# ananicy-cpp (antigravity nice 0, language_server nice 2, MemoryHigh=48M),
# scx_loader (default_mode=Auto), udev G203 acotado (046d:c092) y quita usbhid-1000hz.conf
"$DST_BLINDAJE"

echo "[3/7] Pasando Docker a activación bajo demanda (docker.socket) y deshabilitando lactd..."
if systemctl list-unit-files docker.service >/dev/null 2>&1; then
  systemctl disable --now docker.service containerd.service 2>/dev/null || true
  systemctl enable --now docker.socket 2>/dev/null || true
  echo "  [OK] Docker ahora inicia solo bajo demanda vía docker.socket"
fi
if systemctl list-unit-files lactd.service >/dev/null 2>&1; then
  systemctl disable --now lactd.service 2>/dev/null || true
  echo "  [OK] lactd.service deshabilitado (sin perfil activo)"
fi

echo "[4/7] Corrigiendo conflicto firewalld ('docker-forwarding') e interfaz huérfana br-adf4fab8589c..."
mkdir -p "$FW_BACKUP"
chmod 700 "$FW_BACKUP"
if [ -f /etc/firewalld/policies/docker-forwarding.xml ]; then
  cp -a /etc/firewalld/policies/docker-forwarding.xml "$FW_BACKUP/"
  rm -f /etc/firewalld/policies/docker-forwarding.xml
  echo "  [OK] Eliminado docker-forwarding.xml estático (respaldado en $FW_BACKUP)"
fi
if [ -f /etc/firewalld/zones/docker.xml ]; then
  cp -a /etc/firewalld/zones/docker.xml "$FW_BACKUP/"
fi
if command -v firewall-cmd >/dev/null 2>&1 && systemctl is-active firewalld >/dev/null 2>&1; then
  if firewall-cmd --permanent --zone=docker --query-interface=br-adf4fab8589c >/dev/null 2>&1; then
    firewall-cmd --permanent --zone=docker --remove-interface=br-adf4fab8589c >/dev/null 2>&1 || true
    echo "  [OK] Eliminada interfaz huérfana br-adf4fab8589c de la zona docker"
  fi
  firewall-cmd --reload >/dev/null 2>&1 || true
  echo "  [OK] firewalld recargado"
fi

echo "[5/7] Quitando al usuario exeq de los grupos autologin e input..."
# La ACL TAG+="uaccess" mantiene acceso de titan-mouse-debounce al G203 (046d:c092) y /dev/uinput,
# mientras bloquea el acceso crudo al teclado (/dev/input/event*) tras reiniciar.
for grp in autologin input; do
  if id -nG exeq | tr ' ' '\n' | grep -qx "$grp"; then
    gpasswd -d exeq "$grp" || true
  else
    echo "  [OK] exeq ya no pertenece al grupo $grp"
  fi
done

echo "[6/7] Recargando reglas udev de input y verificando acceso al mouse Logitech G203..."
udevadm control --reload-rules
udevadm trigger --subsystem-match=input --action=change
sleep 1
echo "  Permisos actuales de /dev/input/event* del G203:"
for ev in /dev/input/event*; do
  base="$(basename "$ev")"
  vid="$(cat "/sys/class/input/$base/device/id/vendor" 2>/dev/null || true)"
  pid="$(cat "/sys/class/input/$base/device/id/product" 2>/dev/null || true)"
  if [ "$vid" = "046d" ] && [ "$pid" = "c092" ]; then
    ls -l "$ev"
  fi
done

echo "[7/7] Estado de actualizaciones, power-profiles-daemon y modo scx_loader..."
if [ "$DO_UPGRADE" -eq 1 ]; then
  pacman -Syu
else
  echo "  [i] Para actualizar paquetes pendientes ejecutá: sudo pacman -Syu"
fi
systemctl is-active power-profiles-daemon.service >/dev/null 2>&1 && systemctl restart power-profiles-daemon.service || true
echo "  scx_loader: $(grep '^default_mode' /etc/scx_loader/config.toml 2>/dev/null || echo 'no encontrado')"

cat << 'EOF'

==================================================================
 [OK] FASE 2 APLICADA
==================================================================
Recordatorios manuales opcionales:
  - Firefox about:addons: dejar solo uBlock Origin; quitar AdGuard,
    AdBlocker for YouTube™ y Utorrent For Firefox.
  - Si no usás overclock GPU ni sensores extra: quitar
    acpi_enforce_resources=lax de /etc/kernel/cmdline (+ regenerar UKI)
    y /etc/modprobe.d/amdgpu.conf (ppfeaturemask=0xffffffff).
  - Secure Boot: enrolar claves con sbctl y firmar UKIs antes de activar
    en BIOS.
  - Credenciales: migrar ~/.seguridad/credenciales.txt a KeePassXC o pass.
  - Opcional: sacar a exeq del grupo 'docker' (si no necesitás docker
    sin sudo) y desactivar autostart de outlook-for-linux si no lo usás.
  - Reiniciá la sesión (o el equipo) para aplicar 10-amd-radeon-media.sh
    (sandbox RDD restaurado), 99-amd-ryzen-gaming.conf y usbhid nativo.
EOF
