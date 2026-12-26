# Estado Diario del Sistema — EndeavourOS

- **Fecha:** `2026-12-26 11:54 -03`
- **Kernel:** `7.3.11-arch1-2`
- **Disco `/`:** 242G/467G (55%, 202G libres)
- **Disco `/efi`:** 180M/2.0G (9%, 1.9G libres)
- **Paquetes:** `299` oficiales · `20` AUR · `1` Flatpak · `0` huérfanos
- **Unidades fallidas:** sistema=`4` · usuario=`0`
- **Tema visual:** `themes/2040.env` · **Plymouth:** `zion-matrix`

## Restauración rápida de paquetes en instalación limpia
```bash
sudo pacman -S --needed - < snapshots/pkglist-native.txt
yay -S --needed - < snapshots/pkglist-aur.txt
```
