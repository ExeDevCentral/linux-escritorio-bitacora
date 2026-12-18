# PROYECTO HUMANO // TRINITY — Matrix 2040 (Guía de aplicación, reinicio seguro y rollback)

## 1. Backups guardados
- **Snapshot previo a todo (`~/.config` original):** `~/backups/config-2026-12-18.tgz`
- **Snapshot completo Matrix 2040 (assets + configs + scripts + backups):** `~/backups/matrix2040-full-2026-12-18_1316.tar.gz`
- **Backups atómicos de cada pieza (para rollback en 1 línea):** `~/.config/matrix2040/backups/`

## 2. Qué ya está aplicado y persistente al reinicio
Todo queda escrito en disco y blindado contra sobrescrituras al iniciar sesión:
- **Paleta única:** `~/.config/matrix2040/current.env` → `themes/2040.env`
- **Wallpaper 3D Volumétrico:** `org.matrix2040.volumetric` (persistido en `~/.config/plasma-org.kde.plasma.desktop-appletsrc` + autostart `~/.config/autostart/matrix-wallpaper-lock.desktop` apuntando a `matrix2040 ensure-quiet`)
- **Lockscreen:** `~/.local/share/wallpapers/proyecto-humano-trinity-2040.png` en `~/.config/kscreenlockerrc`
- **KWin (bordes gradiente `#00ff41`→`#1de9c8` + glow teal + blur):** `~/.config/kwinrc`
- **Plasma Desktop Theme + KDE ColorScheme + GTK 3/4:** `Matrix2040` en `~/.config/plasmarc` y `~/.config/kdeglobals`
- **Terminal:** `kitty`, `starship` y `fastfetch` enlazados a `~/.config/matrix2040/generated/` (sin tocar `~/Proyectos/matrix-os`)
- **Mantenimiento automático:** `~/.local/bin/mantenimiento` + `mantenimiento-check.timer` (lunes 10:00)

## 3. Pasos pendientes con `sudo` (en este orden)

> **ATENCIÓN — RIESGO DE BOOT:** El paso 2 regenera el initramfs (`reinstall-kernels` / `dracut`) en `/efi`. Verificá que `df -h /efi` tenga espacio libre (tenés `1.9G`) y que termine con `✓ Listo.` antes de reiniciar.

```bash
# 1. Backup de /etc + limpieza pacman/journal + chequeo SMART (antes de tocar /efi)
mant

# 2. Instalar Plymouth "PROYECTO HUMANO // TRINITY" y regenerar initramfs
sudo /home/exeq/Proyectos/linux-escritorio-correcciones-programas/boot/proyecto-humano/install.sh

# 3. Verificación previa al reinicio (confirmar tema activo y entradas de boot sanas)
plymouth-set-default-theme
sudo bootctl status | head -25
df -h / /efi

# 4. (Opcional UI) Aplicar el mismo wallpaper 2040 al Login (Plasma Login Manager)
systemsettings kcm_plasmalogin
# -> Elegir: /home/exeq/.local/share/wallpapers/proyecto-humano-trinity-2040.png
```

## 4. Plan de rescate si algo fallara al reiniciar
- **Si Plymouth se traba o no se ve bien durante el arranque:** apretá `Esc` para pasar a consola de texto (Plymouth nunca bloquea el boot del kernel).
- **Si querés saltear Plymouth desde el menú de `systemd-boot`:** presioná `e` sobre la entrada de EndeavourOS, borrá la palabra `splash`, y presioná `Enter`.
- **Revertir Plymouth a `zion-matrix`:**
  ```bash
  sudo /home/exeq/Proyectos/linux-escritorio-correcciones-programas/boot/proyecto-humano/rollback.sh
  ```
- **Revertir todo el escritorio (kitty, starship, fastfetch, KDE, Plasma, KWin, lockscreen, wallpaper y autostart):**
  ```bash
  matrix2040 rollback
  ```

## 5. Uso diario
```bash
matrix2040 theme 2040      # activar paleta Matrix 2040 // Trinity
matrix2040 theme classic   # cambiar a paleta verde clásico
matrix2040 status          # verificar estado de todas las capas
mant                       # mantenimiento semanal interactivo
pre-update                 # checklist antes de updates grandes
```
