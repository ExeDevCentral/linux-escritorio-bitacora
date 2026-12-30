# Estado Diario del Sistema — EndeavourOS

- **Fecha:** `2026-12-30 11:34 -03`
- **Kernel:** `7.3.11-arch1-2`
- **Disco `/`:** 245G/467G (56%, 199G libres)
- **Disco `/efi`:** 110M/2.0G (6%, 1.9G libres)
- **Paquetes:** `298` oficiales · `20` AUR · `1` Flatpak · `0` huérfanos
- **Unidades fallidas:** sistema=`0` · usuario=`0`
- **Tema visual:** `themes/2040.env` · **Plymouth:** `n/a`

## Restauración rápida de paquetes en instalación limpia
```bash
sudo pacman -S --needed - < snapshots/pkglist-native.txt
yay -S --needed - < snapshots/pkglist-aur.txt
```
