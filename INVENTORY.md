# System Inventory & Cleanup Plan

Verified map of custom scripts, symlinks, system configurations, and unorganized files (updated **2026-12-23**).

> **Safety rule:** Do not move or delete scripts in `~/.local/bin/` without first updating any symlinks and `systemd` units pointing to them (e.g., `blindaje-seguridad.service` or `baliza-watchdog.service`).

---

## 1. Active Custom Scripts (`~/.local/bin/`)

### Maintenance, Security & Hardware ("TITAN")
- `~/.local/bin/actualizar-todo` (symlinked from `~/actualizar-todo.sh` and `~/.local/bin/actualizar-sistema`)
- `~/.local/bin/blindaje-seguridad` (symlinked from `~/aplicar-seguridad-root.sh` and `~/optimizacion/aplicar-optimizacion-sistema.sh`)
- `~/.local/bin/instalar-seguridad-y-limpieza` (symlinked from `~/instalar-seguridad-y-limpieza.sh`)
- `~/.local/bin/limpiar-sistema`
- `~/.local/bin/optimizar-ryzen`
- `~/.local/bin/titan-doctor` (`v3.1`: kernel, red cable, CachyOS, seguridad, XDG/KDE/GTK bookmarks, permisos y actualizaciones)
- `~/.local/bin/titan-hardware-root`
- `~/.local/bin/titan-oneclick` (`v3.1`: incluye `titan-rutas --all` y purga de artefactos `~/.cache/yay`)
- `~/.local/bin/titan-rutas` (`v3.1`: unificador XDG, sincronización de bookmarks Dolphin/GTK-3/GTK-4, permisos seguros e Inbox 24h en `~/Downloads`)
- `~/.local/bin/titan-git-autopush` (`v1.1` + `titan-git-autopush.timer` cada 2h: sincronización y auto-push seguro hacia GitHub para `~/Proyectos/*` con guardrails anti-secretos/binarios, fast-forward/auto-rebase limpio mediante `SYNC_PULL_REPOS` y configuración en `~/.config/titan-git-autopush.conf`)
- `~/.local/bin/titan-daily-readme` (`v1.0` + `titan-daily-readme.timer` diario `04:30 ART`, respaldo local + sync `ff-only` del workflow GitHub Actions `daily-readme-sync.yml` programado `04:03–04:19 ART` y respaldo nube `08:03–08:19 ART` en 5 repos activos no-Vercel; config en `~/.config/titan-daily-readme.conf`)
- `~/.local/bin/titan-pkg-snapshot` (snapshot diario automatizado de paquetes Arch/AUR/Flatpak, unidades systemd y estado de salud en `snapshots/`, con sync a `origin/main`)
- `~/.local/bin/titan-cachyos-sync` (sincronización de perfil scheduler/rendimiento)
- `~/.local/bin/mantenimiento` (`mantenimiento-check.timer` lunes 10:00: backup `/etc`, limpieza pacman/journal y chequeo SMART)
- `~/.local/bin/matrix2040` (orquestador Matrix 2040 // Proyecto Humano Trinity: temas `2040`/`classic`, lockscreen, wallpaper volumétrico y rollback atómico)
- `~/.local/bin/titan-mouse-debounce` (`v4.0` + `titan-mouse-debounce.service` under `graphical-session.target`: bounded anti-chatter C `evdev`/`uinput` debouncer for Logitech G203 using `uaccess` ACL, `left=42/160ms`, `max_click_chain=65ms`, `max_drag_chain=220ms`, `10/10` `--selftest`; source in `~/.local/share/titan-mouse-debounce/titan-mouse-debounce.c`)
- `~/.local/bin/respaldo-usb`
- `~/.local/bin/centro_de_control.py` (`v3.1`: accesos directos `[shots]`, `[dl]` y `[ordenar]`)

### Networking & Wi-Fi Hotspot
- `~/.local/bin/baliza` (aliased via symlinks as `airforge` and `hotspot`)
- `~/.local/bin/compartir_internet.py`

### Gaming, Desktop & Utilities
- `~/.local/bin/titan-game-run` (`v3.1` CachyOS gaming wrapper: `amd-pstate-epp=performance`, Radeon 740M DPM `high`, NVMe RADV cache, `video.txt` `0444` lock with `r_low_latency=0`, `engine_no_focus_sleep=50`, `fps_max_ui=75`, PID-verified `titan-game-active` marker)
- `~/.local/bin/jugar-wow`, `wow`, `modo-gamer`, `wow-addons-manager`
- `~/.local/bin/cambiar-fondo-espacio` (invoked by `~/Escritorio/Cambiar-Fondo-Espacial.desktop`)
- `~/.local/bin/cambiar-fondo-matrix` (activates 1080p Matrix Digital Rain wallpaper loop with `PauseMode=3` for zero gaming overhead)
- `~/.local/bin/matrixctl` (master orchestrator for `~/Proyectos/matrix-os`: `apply`, `profile`, `wallpaper`, `hub`, `cockpit`, `doctor`, `install-deps`, `rollback`)
- `~/.local/bin/matrix-hud-probe` (low-overhead JSON `/proc` + `/sys` + Dev/Ops/Audio telemetry probe for `org.matrix.hud` v2)
- `~/.local/bin/matrix-deploy-hub` (PyQt6 CRT GUI + `--tui` monitor for dev ports, PM2, Docker, Git radar, Vercel/GH)
- `~/.local/bin/matrix-cockpit` (4-pane Operator Cockpit launcher via Zellij in Konsole)
- `~/.local/bin/convert-to-instagram`
- `~/.local/bin/entrar-a-bios`
- `~/.local/bin/reparar-linux` (one-shot root repair: validates UKI `.cmdline` with `objcopy`, syncs idempotent `blindaje-seguridad`, masks non-UKI `dracut` hooks, sets `WIRELESS_REGDOM="AR"`, disables `irqbalance`/`usbguard`)
- `~/.local/bin/limpiar-disco-root` (system cleanup: orphan purge, `paccache -rk0`, orphaned system Flatpak `ostree prune`, journal vacuum, `fstrim -a`)
- `~/.local/bin/agy`, `antigravity`, `gh`, `vc`, `vercel`
- `~/Documents/MANUAL_LINUX_ENDEAVOUROS_EXEQ.md` (offline host-specific Linux & UKI reference manual)
- `~/Desktop/LEEME_INICIAR_DESDE_BASH.txt` & `~/Documents/LEEME_INICIAR_DESDE_BASH.txt` (emergency low-resource bash / TTY rescue guide)

### Desktop Aesthetics, Terminal & Telemetry Paths (XDG Standard)
- `~/.config/konsolerc` + `~/.local/share/konsole/Matrix.{profile,colorscheme}` (`JetBrainsMono Nerd Font`, `#000000` / `#00ff41`, `zsh`)
- `~/.config/starship.toml`, `~/.zshrc`, `~/.cache/zsh/` (`zsh-autosuggestions` + `zsh-syntax-highlighting`)
- `~/.config/fastfetch/{config.jsonc,matrix-logo.txt}`
- `~/.config/btop/{btop.conf,themes/matrix.theme}`, `~/.config/cava/config`, `~/.config/yakuakerc`
- `~/.config/autostart/org.kde.yakuake.desktop` (Quake-style `F12` dropdown terminal on login)
- `~/.config/kscreenlockerrc` (`proyecto-humano-trinity-2040.png`)
- `~/.config/ksplashrc` (`Engine=none`, `Theme=None` — disables post-login `ksplashqml` 2.28s delay)
- `~/.config/kwinoutputconfig.json` (`HDMI-A-1` `1920x1080@74.99Hz`, `Scale: 1`, `RgbRange: Full`, `PreferEfficiency` 10-bit, `sRGB`)
- `~/.config/environment.d/20-visual-sharpness.conf` (`FREETYPE_PROPERTIES` stem darkening)
- `~/.config/fontconfig/fonts.conf` (`Adwaita Sans` UI/web + `JetBrainsMono Nerd Font` monospace + RGB subpixel `hintslight`/`lcddefault`)
- `~/.config/mozilla/firefox/TiBsr3bF.Profile 1/user.js` (VA-API AV1/VP9/HEVC10 + DMABUF + WebRender + Color v4 + subpixel text)
- `~/.config/mpv/mpv.conf` (`vo=gpu-next` + `vulkan` + `vaapi` + `ewa_lanczossharp` + `dscale=mitchell` + `deband`)
- `~/.config/visual-upgrade-backup-2026-12-18/` (backups atómicos de configuración visual y DDC/CI)
- `~/.local/share/color-schemes/MatrixPhosphor.colors` & `~/.local/share/plasma/desktoptheme/Matrix/`
- `~/.local/share/icons/Matrix-Green/` (linked at `~/.icons/Matrix-Green` for Plasma cursor discovery) & `Papirus-Dark` (`green` folders)
- `~/.local/share/konsole/Matrix.{colorscheme,profile}`
- `~/.local/share/plasma/plasmoids/org.matrix.hud/`
- `~/Vídeos/wallpapers/matrix/matrix_digital_rain_loop.mp4` & `~/Imágenes/matrix_digital_rain_static.png`
- `~/backup-pre-rice/` (pre-rice dotfiles backup + `rollback.sh`)

---

## 2. Custom `/etc/` Configurations

- **Kernel / Sysctl (`/etc/sysctl.d/`):**
  - `50-cursor.conf` — unprivileged user namespaces support for Cursor
  - `98-network-security.conf` — TITAN Security (ICMP/network hardening, `kexec_load_disabled = 1`)
  - `99-ryzen-gaming.conf` — TITAN Performance (Ryzen 5 8500G + TCP BBR/CAKE + Wine/Proton + `ip_forward = 1` for Docker/Hotspot)
- **Boot / UKI / Dracut (`/etc/kernel/`, `/etc/dracut.conf.d/`):**
  - `/etc/kernel/cmdline` & `/etc/dracut.conf.d/99-matrix-cmdline.conf` — synchronized full UKI kernel command line (`nowatchdog rw root=UUID=... quiet zswap.enabled=0 lsm=landlock,lockdown,yama,integrity,apparmor,bpf`, without `splash`)
  - `/etc/dracut.conf.d/90-no-plymouth.conf` & `/etc/dracut.conf.d/eos_amd_amdgpu.conf` — `omit_dracutmodules+=" plymouth "` (`plymouth` uninstalled) and disabled `force_drivers+=" amdgpu "` to eliminate the `2.91s` sequential `dracut-pre-udev` stall and shrink UKIs (`92M/88M → 54.3M/54.2M`)
  - `/etc/kernel/install.conf` (`0644`, `layout=uki`)
  - `/etc/kernel/install.d/{50-dracut,90-loaderentry,50-dracut-kifd,50-dracut-fallback,90-loaderentry-kifd,90-loaderentry-fallback}.install -> /dev/null` — masked duplicate non-UKI hooks (leaving `50-dracut-uki.install`)
- **Kernel Modules (`/etc/modprobe.d/`, `/etc/modules-load.d/`):**
  - `8188eu.conf` + `blacklist-rtl8xxxu.conf` — stable USB Wi-Fi driver with power saving disabled (`amdgpu.conf` Overdrive removed 2026-12-24)
  - `blacklist-watchdog.conf` — blocks AMD hardware watchdog (`sp5100_tco`)
  - `blacklist-legacy-netfilter.conf` — blocks deprecated netfilter helpers (`nf_conntrack_irc`, `pptp`, `h323`)
  - `snd-hda-intel-ultra.conf` (`power_save=0`); `usbhid-1000hz.conf` removed (native USBHID polling `0`, G203 negotiates 1000 Hz in hardware)
  - `/etc/modules-load.d/bbr.conf` — `tcp_bbr` + `sch_cake` + `sch_fq` (fixes early-boot `systemd-sysctl` `default_qdisc` error)
  - `/etc/conf.d/wireless-regdom` — `WIRELESS_REGDOM="AR"`
- **Ananicy, Scheduler & Services:**
  - `/etc/ananicy.d/00-default/99-titan-antigravity.rules` — `antigravity` nice `0`, `language_server` nice `2` / `ionice 4`
  - `/etc/systemd/system/ananicy-cpp.service.d/memory.conf` — cgroup cap `MemoryHigh=48M`, `MemoryMax=128M`
  - `/etc/scx_loader/config.toml` — `scx_lavd` with `default_mode = "Auto"`
  - `docker.socket` enabled on demand (`docker.service` / `containerd.service` / `lactd.service` / `clamav-freshclam.service` / `NetworkManager-wait-online.service` disabled; `docker-desktop`, `klassy-bin`, and `kdeconnect` uninstalled 2026-12-24; official `docker-compose` + `docker-buildx` installed)
  - `/usr/local/bin/titan-kwin-abi-check.sh` + `/etc/pacman.d/hooks/98-kwin-abi-guard.hook` — post-upgrade ABI guard for AUR C++ KWin plugins (`kwin`, `plasma-workspace`, `qt6-base`)
  - `/etc/nvpcr/{cryptsetup,hardware,login,verity}.nvpcr -> /dev/null` & `/etc/systemd/system/{systemd-pcrproduct.service.d,systemd-pcrlogin@.service.d}/skip-if-uninitialized.conf` — disables unused `systemd 263` TPM2 NvPCR host initialization/extension on unencrypted ext4 root without touching UKIs/initrd or wearing fTPM NVRAM
  - `blindaje-seguridad.service` (`Type=exec`, `Nice=5`, `RemainAfterExit=yes`) & `/etc/systemd/system/linux-modules-cleanup.service.d/idle-boot.conf` (`Type=exec`, `IOSchedulingClass=idle`, `Nice=19`) — removes boot-time critical-chain blocking and I/O contention (`0` ordering cycles)
- **udev Rules (`/etc/udev/rules.d/`):**
  - `51-microcontrollers-mtk.rules` — ESP32 / CP210x / MediaTek
  - `60-nvme-performance.rules` — `ENV{DEVTYPE}=="disk"`, `scheduler=none`, `read_ahead_kb=256`, `rq_affinity=2`
  - `65-usb-peripherals-lowlatency.rules` — disables USB autosuspend on mouse, keyboard, webcam, and RTL8188EUS Wi-Fi (`0bda:{8179,0179,f179}`)
  - `70-titan-uinput.rules` — non-root `/dev/uinput` and G203 (`046d:c092`) `uaccess` ACL for `titan-mouse-debounce` (keyboards stay `root:input 0660`)
  - `99-logitech-c310.rules` — automatic configuration for Logitech C310 webcam
- **Networking (`/etc/NetworkManager/conf.d/`):**
  - `00-mac-randomization.conf` — `wifi.scan-rand-mac-address=no` (avoids `5.32s` synchronous `8188eu` stall during `NetworkManager` startup; keeps `cloned-mac-address=stable` for client connections)
  - `dns.conf` — `dns=systemd-resolved`

---

## 3. Folder Hygiene & Deduplication Audit (Completed 2026-12-13)

1. **`~/` (`$HOME`) Root Cleanup:**
   - Removed broken symlink `~/.steampath` and empty `~/practicas-sysadmin`.
   - Consolidated `~/backup-pre-rice` and `~/backup-usb-espejo` under `~/optimizacion/` and archived loose `~/warmane` notes to `~/Documents/Warmane`.
2. **`~/.local/bin/` (`$PATH` Hygiene):**
   - Archived `jugar-wow.bak-*` and `old_node_backup/` into `~/.local/share/titan-backups/local-bin-archive/` and purged `__pycache__/`.
3. **`~/Downloads/`, `~/Documents/`, `~/Pictures/`, `~/Videos/`, `~/Music/`:**
   - Moved orphaned DigiKam SQLite databases (`digikam4.db`, `recognition.db`, `similarity.db`, `thumbnails-digikam.db`) out of `~/Pictures/` into `~/.local/share/digikam/` and updated `~/.config/digikamrc` (eliminating stale `/home/exeq/Imágenes/` path).
   - Fixed stale Spanish XDG paths in Deluge (`~/.config/deluge/`) and Android Emulator (`Emulator.conf`).
   - Removed 100% empty folder trees (`~/Downloads/_Comprobantes`, `~/Documents/Codex`, `~/Documents/Cline`, `~/Documents/Proyecto predeterminado`, `~/Videos/Descargas_Videos`, `~/Videos/oct 30 - 23_50`, `~/Music/WhatsApp_Audios`), fixed malformed backslash filename (`Cuadernillo2027IPS.pdf`), deduplicated byte-identical SHA-256 `(1)` files, and purged `7.2 GiB` of AUR build cache in `~/.cache/yay`.
4. **`~/Proyectos/` Root Cleanup:**
   - Moved loose legacy automation scripts (`auto_pusher_*.py`, `push_*.py`, `runner_30_pushes.py`, `GUIA_LEVANTAR_SERVIDORES.md`) into `~/Proyectos/_scripts-archivo/`.
