# Estado Diario del Sistema — EndeavourOS

- **Fecha:** `2026-12-25 11:34 -03`
- **Kernel:** `7.3.10-arch1-1`
- **Disco `/`:** 239G/467G (54%, 204G libres)
- **Disco `/efi`:** 179M/2.0G (9%, 1.9G libres)
- **Paquetes:** `299` oficiales · `20` AUR · `1` Flatpak · `0` huérfanos
- **Unidades fallidas:** sistema=`0` · usuario=`0`
- **Tema visual:** `themes/2040.env` · **Plymouth:** `zion-matrix`

## Restauración rápida de paquetes en instalación limpia
```bash
sudo pacman -S --needed - < snapshots/pkglist-native.txt
yay -S --needed - < snapshots/pkglist-aur.txt
```
