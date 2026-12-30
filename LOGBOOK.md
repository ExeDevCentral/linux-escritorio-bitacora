# Linux Logbook — Timeline (October – November 2026)

Chronological log reconstructed from `/var/log/pacman.log`, `/etc/` configuration files, `~/.local/bin/` scripts, and recorded work sessions.

---

## October 2026

### October 21 — Base EndeavourOS Installation
- **17:56 – 18:03:** Clean installation of **EndeavourOS** (`BUILD_ID=2026.08.15`, `+1320` base packages, `~50` updated).
- Initial environment: KDE Plasma, `plasmalogin.service`, `firewalld.service`, `NetworkManager`.
- **18:42 – 23:33:** Setup of work tools and initial environment:
  - `~/Aplicaciones/Antigravity-x64` and `~/.antigravity-ide`.
  - Initial scripts in `~/.local/bin/`: `entrar-a-bios`, `vc`/`vercel` symlinks.

### October 22 — BIOS, +4 GB RAM, AMD GPU & Gaming (WoW)
- **02:05 – 02:08:** BIOS tuning and RAM upgrade (+4 GB). Configured `/etc/modprobe.d/amdgpu.conf` (`options amdgpu ppfeaturemask=0xffffffff`) to unlock full power/clock control on Radeon 740M.
- Optimization of **World of Warcraft (ChromieCraft 3.3.5a)** in `~/Juegos/ChromieCraft_3.3.5a`:
  - Created `~/.local/bin/wow-addons-manager` and `~/.local/bin/convert-to-instagram`.
  - Installed `discord` (`pacman.log`: +1 package).

### October 23 — Web Development, Node & GPU Control
- Installed **13 packages** (`pacman.log`): `nodejs`, `npm`, `node-gyp`, `lact` (AMD GPU control), `opencode-beta`, `gst-plugins-good`, `qt6-multimedia-gstreamer`.
- Enabled `systemd-resolved` (`dbus-org.freedesktop.resolve1.service`) and created symlink `~/.local/bin/actualizar-sistema`.

### October 24 — Gaming Scripts & Addon Backups
- Created `~/.local/bin/modo-gamer` and `~/.local/bin/wow`.
- Addon backups stored in `~/optimizacion/backup-addons-20261024-1334` and `~/optimizacion/backup-blizzard-addons`.

### October 25 — USB Wi-Fi, Audio, Webcam, ZRAM & Docker
Key infrastructure day (`+38` packages installed in `pacman.log`):
- **USB Wi-Fi (`8188eu`):**
  - `/etc/modprobe.d/blacklist-rtl8xxxu.conf` (blacklisted conflicting generic `rtl8xxxu` driver).
  - `/etc/modprobe.d/8188eu.conf` (`rtw_power_mgnt=0 rtw_ips_mode=0 rtw_enusbss=0` to prevent USB adapter suspend/dropouts).
  - `/etc/sysctl.d/99-ip-forward.conf` (`net.ipv4.ip_forward = 1` for internet sharing/hotspot).
  - `/etc/NetworkManager/conf.d/dns.conf` (`dns=systemd-resolved`).
  - Created `airforge` and `hotspot` symlinks pointing to `baliza`.
- **Hardware & Performance:**
  - `/etc/udev/rules.d/60-nvme-performance.rules` (`scheduler="none"`, `read_ahead_kb="256"` for NVMe).
  - `/etc/udev/rules.d/99-logitech-c310.rules` + `guvcview-qt` for Logitech C310 webcam.
  - `/etc/modprobe.d/zswap.conf` (`enabled=0`) + `zram-generator` for compressed swap in RAM (`zstd`).
  - `piper` / `ratbagd.service` for mouse configuration.
- **Audio & Apps:**
  - `easyeffects`, `lsp-plugins-lv2`, `calf`, `webrtc-audio-processing`.
  - `whatsie-git` (WhatsApp Desktop client), `android-tools`, `android-udev`, `docker`, `docker-compose`.

### October 26 – 27 — Hyprland (testing), Debugging & CLI Tools
- **Oct 26:** Installed `valgrind`, `debuginfod`, `opencode-desktop-bin`, `electron44`; `agy` binary in `~/.local/bin/`.
- **Oct 27:** Installed `sbctl`, `hyprland`, `aquamarine`, `vswallpaper-effect`, `plasma6-wallpapers-smart-video-wallpaper-reborn` (`+53` packages). `antigravity` wrapper in `~/.local/bin/`.

### October 28 – 30 — KDE Power Management & Wi-Fi Hotspot Stabilization
- **Oct 28:** Tuned `~/.config/powerdevilrc` to delay sleep and screen-off to **120 minutes (7200 s)** to prevent Wi-Fi hotspot dropouts.
- **Oct 29 – 30:** Diagnosed and tuned `Red-Exeq-WiFi` on `wlan0` (channel 6, 2.4 GHz) for sharing internet to smartphone (POCO C65).

### October 31 — Initial WoW Audio Troubleshooting
- Updated `~/Juegos/ChromieCraft_3.3.5a/WTF/Config.wtf` (`Sound_EnableHardware "0"` due to FMOD incompatibility) and updated `~91` packages.

---

## November 2026

### November 1 — Kernel/GRUB Cleanup, Conflicting Node Binary & USB Wi-Fi
- `+58` packages installed (including `dkms`, `qemu-*`, `pass`, `tree`), `-7` removed (including `linux-lts`).
- **Critical environment fix:** Detected and removed a stale `node` binary (v20.18 in `~/.local/bin/node`, moved to `old_node_backup`) that was shadowing the system's `/usr/bin/node`.
- **USB Wi-Fi & Boot:** Recovered USB Wi-Fi adapter after hot-unplug and pruned stale bootloader entries (keeping primary kernel + fallback).

### November 2 — Permanent WoW Audio Fix
- Updated `~/.local/bin/jugar-wow`: pinned output to **System Default** and tuned latency buffer to prevent audio routing to secondary HDMI/DisplayPort sinks.

### November 3 — Wi-Fi Hotspot Watchdog & Android/MTK Tools
- Updated `~/.local/bin/baliza` and `~/.local/bin/compartir_internet.py`.
- Enabled `baliza-watchdog.service` (background user service protecting the hotspot link).
- Worked with Android/MediaTek tooling (`~/android_audit`, `~/lineageos_poco_c65`, `~/mtkclient`).

### November 4 — Space Desktop Wallpaper, ClamAV & Cleanup
- Created `~/.local/bin/cambiar-fondo-espacio` and desktop shortcut `~/Escritorio/Cambiar-Fondo-Espacial.desktop`.
- Installed `clamav`, `bleachbit`, and enabled `/etc/systemd/system/paccache.timer` and `paccache.service` for automated `pacman` cache pruning.

### November 5 – 8 — System Maintenance & Project Work
- **Nov 5:** `~37` packages updated.
- **Nov 7:** `~10` packages updated; created project directories under `~/Proyectos/`.

### November 9 — "TITAN" Security, Optimization & Control Suite
Major standardization and system hardening session (`02:47 – 03:03`):
- Created/updated suite scripts in `~/.local/bin/`:
  - `actualizar-todo` (with symlink `~/actualizar-todo.sh`)
  - `blindaje-seguridad` (with symlinks `~/aplicar-seguridad-root.sh` and `~/optimizacion/aplicar-optimizacion-sistema.sh`) — see full 8-layer breakdown in [SECURITY.md](SECURITY.md)
  - `instalar-seguridad-y-limpieza` (with symlink `~/instalar-seguridad-y-limpieza.sh`)
  - `limpiar-sistema`, `optimizar-ryzen`, `respaldo-usb`, `titan-doctor`, `titan-hardware-root`, `titan-oneclick`, `centro_de_control.py`
- English → Spanish user directory symlinks: `~/Documents -> ~/Documentos`, `~/Downloads -> ~/Descargas`, `~/Videos -> ~/Vídeos`.
- Verified AMD microcode and A620M H + Ryzen 5 8500G chipset configuration.

### November 10 – 11 — Mass Update, ChatGPT Desktop & Git
- **Nov 11:** `~150` packages updated (`openssl-3`, etc.).
- Diagnosed `chatgpt-desktop` / `~/.config/Codex` (stale `Singleton*` locks and gateway errors).
- Updated Git credentials in `~/.gitconfig` and `~/.git-credentials`.

### November 12 — Cursor, Persistent Hardening & Central Logbook
- **14:02 – 18:19:** Steam, `pm2`, and package updates (`~31` packages).
- **22:35 – 22:37:** Installed `cursor-bin` (`electron43`) and deployed/updated hardening files in `/etc/`:
  - `/etc/sysctl.d/50-cursor.conf`
  - `/etc/sysctl.d/98-network-security.conf` (TITAN Security: ICMP stealth mode and network hardening)
  - `/etc/sysctl.d/99-ryzen-gaming.conf` (TITAN Performance: Ryzen 5 8500G + TCP BBR + Wine/Proton)
  - `/etc/udev/rules.d/51-microcontrollers-mtk.rules` (ESP32, CP210x, MediaTek)
  - `/etc/NetworkManager/conf.d/00-mac-randomization.conf`
  - `/etc/systemd/system/blindaje-seguridad.service`
- **23:04 – 23:12:** Created this central workspace `/home/exeq/Proyectos/linux-escritorio-correcciones-programas` and overhauled the TITAN suite:
  - **Security (`blindaje-seguridad` / `titan-doctor`):** added `yama.ptrace_scope=1`, `randomize_va_space=2`, `sysrq=0`, `dev.tty.ldisc_autoload=0`, plus checks for `~/.seguridad` and `.pacnew` files.
  - **Performance (`blindaje-seguridad` / `titan-hardware-root`):** set `vm.swappiness=100` for `zstd` ZRAM and removed `drop_caches` to preserve useful page cache.
  - **Updates (`actualizar-todo`):** removed `--ignore` on `steam`/`wine`/`gamemode` (avoids partial upgrades on Arch) and added `.pacnew` detector in `/etc/`.
  - **TITAN Panel (`centro_de_control.py`):** moved subprocess telemetry (`systemctl`, `nmcli`, `docker`) into `TelemetryWorker(QThread)` to keep the UI responsive, filtered physical NIC traffic (excluding `lo`/`docker0`), added `amdgpu` GPU temperature, asynchronous `run_repair`, and `🔍 Ver Updates` button.
- **23:27:** Fixed **Antigravity** shortcuts and wrapper: resolved conflict between two installed packages (`antigravity-ide 2.6.0-1` from Oct 28 vs `antigravity-appimage 2.31.2-1` from Nov 12 22:36) plus a stale wrapper in `~/.local/bin/antigravity`; repointed `~/.local/bin/antigravity` and local `.desktop` entries to `/usr/bin/antigravity`.
- **23:29 – 23:50:** Comprehensive fixes for **TITAN Control Center**, hardware care, game optimization, and personal directory organization:
  - **PolKit loop fix (`centro_de_control.py` & `titan-doctor`):** replaced `firewall-cmd --list-all --zone=public` calls (which triggered `org.fedoraproject.FirewallD1.config.info` every 2 s) with direct reads of `/etc/firewalld/zones/public.xml`.
  - **Hardware care & state (`titan-oneclick`, `titan-hardware-root`, `blindaje-seguridad`, `centro_de_control.py`):** set `balanced` (`balance_performance`) profile for daily use (reserving pure `performance` for `modo-gamer`), `vm.compaction_proactiveness=0`, `transparent_hugepage=madvise` (`/etc/tmpfiles.d/titan-thp.conf`), **Aplicar Blindaje Root** button with live output in `konsole`, and fixed `is_gamer_mode_active()` path (`/run/user/1000/modo-gamer`).
  - **WoW 3.3.5a (`Warlogz` + `Config.wtf` + `jugar-wow`):** restored `Warlogz/macros-cache.txt` from `macros-cache.old` with `SET synchronizeMacros "0"`, removed global `INSTA` macro from `CANALLA01/macros-cache.txt`, 25-man raid optimizations (`processAffinityMask="4095"`, `M2Faster="3"`, `extShadowQuality="0"`, `gxTextureCacheSize="1024"`, `ffxGlow="0"`, `maxFPS="120"`, `maxFPSBk="30"`, `Sound_EnableSoftwareHRTF="0"`), and automatic `powerprofilesctl` restoration upon exiting `jugar-wow`.
  - **Dota 2 (`autoexec.cfg` & `video.txt`):** `fps_max="120"`, `fps_max_ui="60"`, disabled `r_depth_of_field`, `r_dota_bloom_compute_shader`, `r_dota_allow_wind_on_trees`, `r_dota_allow_parallax_mapping`, `r_dashboard_render_quality`, and `dsp_enhance_stereo`.
  - **Cleanup & path organization:** sorted `~/Descargas` into `~/Documentos/Descargas_Docs`, `~/Vídeos/Descargas_Videos`, `~/Imágenes/WhatsApp`, `~/Música/WhatsApp_Audios`, organized 98 screenshots into `~/Imágenes/Screenshots/{2026-10,2026-11}`, secured `Mozilla-Recovery-Key` in `~/.seguridad/documentos/` (`chmod 700/600`), and freed `~3.17 GB` of junk/duplicates.

### November 14 — TITAN Panel v2.2 (Linux Hacker / Matrix 60-30-10) & CachyOS-style Gaming Stack
- **TITAN Panel (`~/.local/bin/centro_de_control.py`):**
  - Full UI overhaul (`TitanControlCenter`, `LogViewerDialog`, `DoctorDialog`) to a **CRT Terminal / Retro Linux Hacker** aesthetic using a **60 / 30 / 10** color palette (`#040604` dark base, `#163616`/`#7bc47b` terminal green structure, `#ffb000` amber + `#00ff41` neon accents).
  - Added `MatrixHeaderFrame` (subtle ~12 FPS Matrix rain in header background) + blinking CRT cursor `TITAN://CORE_v2.2 █`.
  - Added **`:: GAMING_STACK [CACHYOS-STYLE / RADEON-740M]`** module with live telemetry for `ananicy-cpp`, `mangohud`, `gamescope`, and quick launch for `ProtonUp-Qt` and `Steam`.
- **Gaming stack installed & verified (without altering EndeavourOS repositories):**
  - Installed packages: `ananicy-cpp 1.2.0-1`, `cachyos-ananicy-rules-git 20260908.r2762.g03ef03fb-1`, `mangohud 0.8.4-1`, `lib32-mangohud 0.8.4-1`, `gamescope 3.17.0-1`, `protonup-qt-bin 2.15.1-1`.
  - `ananicy-cpp.service` enabled and active: detected Ryzen 5 8500G hybrid topology (`12 CPUs`, `big.LITTLE=yes`, P/E cores) and loaded `15812` CachyOS rules.
  - **`Proton-CachyOS` installed in Steam:** `proton-cachyos-11.0-20261015-slr-x86_64_v3` deployed to `~/.steam/root/compatibilitytools.d/`.
  - **`MangoHud`:** verified active `~/.config/MangoHud/MangoHud.conf` (toggle `Shift_R+F12`, `top-right`, `fps`, `frametime`, `cpu/gpu temp`, `ram`, `vram`, `gamemode`).
- **WoW 3.3.5a Optimization (`jugar-wow` + `dxvk.conf` + Zen 4 P-core affinity):**
  - Pinned live `Wow.exe` to the 4 Zen 4 Performance threads (`taskset -pc 0,4,6,10`).
  - Updated `~/.local/bin/jugar-wow` to enforce `SET processAffinityMask "1105"` in `Config.wtf` before each launch and export `MANGOHUD=1`.
  - Set `d3d9.samplerAnisotropy = 8` in `/home/exeq/Juegos/ChromieCraft_3.3.5a/dxvk.conf` to reduce DDR5 memory bandwidth pressure on the Radeon 740M.
- **New Animated Space Wallpaper ("Quantum Anomaly & Alien Monolith"):**
  - Generated 16:9 base image at `~/Imágenes/cosmic_anomaly_base.jpg` and rendered 1080p orbital loop at `~/Vídeos/wallpapers/espacio/cosmic_anomaly_loop.mp4`.
  - Integrated as option `5` in `~/.local/bin/cambiar-fondo-espacio` and activated in KDE Plasma 6 (`smart.video.wallpaper.reborn`).

### November 16 — DNS-over-TLS + BBR Timestamps & Path of Exile Stack
- **Network Optimization (`enp5s0` + `sysctl`):**
  - Enabled **strict DNS-over-TLS** (`connection.dns-over-tls 2`) and disabled **LLMNR** (`connection.llmnr 0`) on `Conexión cableada 1` (`systemd-resolved` with `1.1.1.1`).
  - Enabled `net.ipv4.tcp_timestamps = 1` in `/etc/sysctl.d/98-network-security.conf` and `~/.local/bin/blindaje-seguridad` for `TCP BBR` RTT accuracy and PAWS protection (using randomized per-connection offsets in modern kernels).
- **Path of Exile (Standalone) + Overlays + Radeon 740M Performance:**
  - **Path diagnosis & fix:** `PathOfExile.exe` had downloaded `Content.ggpk` (70 GB) into `~/` due to a missing `cd "$(dirname "$EXE")"` in the launcher; relocated to the `Standalone/pfx/.../Path of Exile/` prefix and fixed the working directory.
  - **Clean launcher separation (`~/.local/bin/` & `.desktop`):** `poe-jugar` (installed game + `poe-standalone` alias), `poe-instalar` (installer/repair), and `poe-overlays` / `poe-tools` (`Awakened-PoE-Trade`, `ExileCompass`, `Exilence-CE` without duplicate processes).
  - **Performance automation in `poe-jugar`:** `powerprofilesctl performance` with automatic restore to `balanced` on exit, env vars `AMD_VULKAN_ICD=RADV`, `RADV_PERFTEST=sam`, `MESA_SHADER_CACHE_MAX_SIZE=12G`, `WINEFSYNC=1`, `WINEESYNC=1`, `gamemoderun`, `MANGOHUD=1`, `--nologo`, and `production_Config.ini` auto-tuning (`Vulkan`, `texture_quality=Medium`, `shadow_type=Low`, `vsync_mode=Off`, `use_dynamic_particle_culling=true`, `framerate_limit=120`).

### November 17 — Full Matrix Phosphor Desktop Rice (`#00ff41`) & XDG Standardization
- **Pre-Rice Backup & Rollback (`~/backup-pre-rice/`):**
  - Snapshotted `~/.config` (excluding heavy browser/Electron caches documented in `EXCLUDED_DIRS.txt`), `$HOME` shell/GTK dotfiles, and `~/.local/share/{icons,konsole,plasma}` (`11 MB` total), with one-command rollback script `~/backup-pre-rice/rollback.sh`.
- **Plasma 6 Wayland, GTK & Cursor Theme (preserving `AllowTearing=true`, G203 `PointerAcceleration=0.000`, and `/etc/sysctl.d/*`):**
  - Created and applied `MatrixPhosphor` color scheme (`#000000` / `#00ff41`, `AccentColor=0,255,65`), `Matrix` Plasma desktop theme, synchronized GTK 2/3/4 CSS (`colors.css` + `gtk.css`), custom multi-size `Matrix-Green` Xcursor theme (`~/.local/share/icons/Matrix-Green` + `~/.icons/Matrix-Green`), and `Papirus-Dark` with green folders (`papirus-folders` AUR).
  - Rendered seamless 1080p/30fps Matrix Digital Rain loop (`~/Vídeos/wallpapers/matrix/matrix_digital_rain_loop.mp4`) and static frame (`~/Imágenes/matrix_digital_rain_static.png`), activated via `~/.local/bin/cambiar-fondo-matrix` with `PauseMode=3` (0% GPU/CPU overhead during fullscreen games) and applied to `kscreenlockerrc`.
- **Terminal-First Stack & Panel Telemetry (XDG paths):**
  - Installed `kitty`, `ttf-jetbrains-mono-nerd`, `zsh`, `zsh-autosuggestions`, `zsh-syntax-highlighting`, `starship`, `fastfetch`, `btop`, `cava`, `yakuake`, `papirus-icon-theme`, and `papirus-folders` (AUR), switching login shell to `/usr/bin/zsh` and setting `kitty` as KDE default terminal (`TerminalApplication=kitty`).
  - Configured `~/.config/kitty/kitty.conf`, `~/.local/share/konsole/Matrix.{colorscheme,profile}`, `~/.zshrc` (preserving all TITAN/Git/Dev aliases and `~/.config/env/secrets.env`), `~/.config/starship.toml`, `~/.config/fastfetch/`, `~/.config/btop/`, `~/.config/cava/`, `~/.config/yakuakerc` + autostart (`F12` dropdown), and custom Plasma 6 panel widget `org.matrix.hud` backed by `~/.local/bin/matrix-hud-probe`.

### November 18 — PROJECT ZION // MATRIX OS v3.0 (Living Obsidian Desktop, GLSL Shader, HUD v2 & Declarative Routing)
- **Single-Source-of-Truth Routing (`~/Proyectos/matrix-os` + `matrixctl`):**
  - Created pre-v3 atomic snapshot in `~/.local/state/matrix-os/snapshots/pre-v3-*` and deployed declarative repo `~/Proyectos/matrix-os/` managed by `~/.local/bin/matrixctl` (`apply`, `profile cyber|focus|gamer`, `wallpaper shader|video`, `hub`, `cockpit`, `doctor`, `install-deps`, `rollback`).
  - Symlinked dotfiles (`~/.bashrc`, `~/.zshrc`, `~/.config/shell/matrix-core.sh`, `starship.toml`, `kitty.conf`, `kwinrulesrc`, `MatrixObsidian.colors`, `panel-colorizer` preset, `.desktop` launchers) and synced Plasma 6 KPackages (`org.matrix.hud`, `org.matrix.shaderwall`, `MatrixObsidian` desktop theme) complying with Plasma 6 canonicalPath sandboxing.
- **Obsidian Phosphor Optics, KWin 6.8.3 Motion & 2×2 Virtual Workspaces:**
  - Created and applied `MatrixObsidian` color scheme & Plasma theme (`AdaptiveTransparency=true`, layered obsidian tones + `#00ff41` / `#00e5ff` / `#ffb000` / `#ff2a55` telemetry accents).
  - Configured 4 virtual desktops in a `2×2` grid (`01:CODE`, `02:OPS`, `03:NET`, `04:GAME`), live KWin effects (`blur`, `diminactive`, `glide`, `magiclamp`, `slide`, `translucency`, `wobblywindows`), and tactical `kwinrulesrc` (borderless Kitty/Yakuake, translucent Deploy Hub/TITAN, 100% opaque zero-overhead gaming bypass) while strictly preserving `AllowTearing=true`.
- **Native Qt6 GLSL Shader Wallpaper (`org.matrix.shaderwall`) & Floating Panel + HUD v2:**
  - Authored and compiled 3-layer parallax GLSL 440 Matrix rain fragment shader (`matrix_rain.frag` → `matrix_rain.frag.qsb` via `/usr/lib/qt6/bin/qsb`) with CRT scanlines, radial obsidian vignette, and native `TaskManager.TasksModel` 0%-GPU auto-pause on fullscreen/maximized windows or `modo-gamer`.
  - Mounted `luisbocanegra.panel.colorizer` with custom `Matrix Obsidian Floating` preset and upgraded `org.matrix.hud` to v2 (live CPU sparkline canvas, pulsing status LED, animated 5-bar PipeWire/activity equalizer, Dev/Ops badge, and expandable Plasma 6 tactical drawer with 1-click profile switching).
- **Deploy & Dev Hub (`matrix-deploy-hub`), TITAN Integration & Unified Living Terminals:**
  - Built `~/.local/bin/matrix-deploy-hub` (PyQt6 CRT GUI + `--tui` live terminal mode) scanning local dev ports, PM2, Docker, dirty Git repos in `~/Proyectos`, and on-demand Vercel (`vc`) / GitHub (`gh`) runs; wired quick launchers `[kitty]`, `[deploy-hub]`, and `[cockpit]` into `centro_de_control.py` and linked `modo-gamer` to auto-toggle `matrixctl profile gamer`.
  - Upgraded Kitty `0.50.0` (`cursor_trail 3`, `background_blur 32`, `background_opacity 0.84`, `allow_remote_control yes`, `cockpit.session` 4-pane split layout), unified `~/.bashrc` and `~/.zshrc` via `~/.config/shell/matrix-core.sh` + enhanced `starship.toml`, and upgraded `btop`/`cava`/`yakuake` themes.
- **Audio Hi-Res, Display/Wayland, Low-Latency Network, Input (1000 Hz) & System Stability Tuning (21:15 – 21:21):**
  - **Audio (`PipeWire` + `WirePlumber` + `ALC897` + `EasyEffects`):** upgraded ALSA hardware output from default 16-bit / 1024 period to `S32_LE` (24-bit native DAC precision), `48000 Hz`, `period-size 256` (`4` periods, `headroom 128`), and `session.suspend-timeout-seconds = 0` (`~/.config/wireplumber/wireplumber.conf.d/50-alsa-hi-res-low-latency.conf`); configured PipeWire studio mixing (`quantum 256`, `resample.quality 10`, `wannamaker3` noise-shaped dithering in `~/.config/pipewire/pipewire.conf.d/99-studio-quality.conf` and `pipewire-pulse.conf.d/99-low-latency-pulse.conf`), disabled `snd_hda_intel` power-saving (`power_save=0`, `power_save_controller=N` in `/etc/modprobe.d/snd-hda-intel-ultra.conf`), added realtime privileges (`/etc/security/limits.d/95-pipewire-realtime.conf`), and created the `TITAN-Studio-Mastering` preset in `~/.config/easyeffects/output/TITAN-Studio-Mastering.json`.
  - **Display & Graphics (`KWin 6` + `Radeon 740M` + `Fontconfig` + `VA-API`):** calibrated `HDMI-A-1` (1080p@75Hz, 10-bit bpc, `Full RGB`, `prefer_accuracy`), set KWin `LatencyPolicy=ExtremelyLow` and `AnimationDurationFactor=1.0`, configured LCD RGB subpixel font rendering (`~/.config/fontconfig/fonts.conf` & `kcmfonts`), exported Radeon 740M VA-API/VDPAU (`radeonsi`) + `RADV` + `12G` Mesa shader cache (`~/.config/plasma-workspace/env/10-amd-radeon-media.sh`), and enabled zero-copy GPU rasterization + VA-API + QUIC in `~/.config/chromium-flags.conf` and `~/.config/electron-flags.conf`.
  - **Internet & Ethernet (`enp5s0` + `TCP BBR` + `Anti-Bufferbloat`):** enabled hardware GRO/GSO/TSO and UDP GRO forwarding (`rx-gro-list on`, `rx-udp-gro-forwarding on`, `txqueuelen 2000`) on `enp5s0`, added `net.ipv4.tcp_notsent_lowat = 131072`, `net.ipv4.tcp_ecn = 2`, `tcp_tw_reuse = 1`, and high-speed socket buffers in `/etc/sysctl.d/99-ryzen-gaming.conf`, disabled mDNS and WoL on `Conexión cableada 1`, and enabled local DNS caching in `systemd-resolved`.
  - **Keyboard & Mouse (`G203` + `Sino Wealth` + `usbhid`):** enforced kernel-level 1000 Hz (`1 ms`) USB polling (`mousepoll=1 kbpoll=1 jspoll=1` in `/etc/modprobe.d/usbhid-1000hz.conf`), disabled USB autosuspend on mouse, keyboard, and webcam (`/etc/udev/rules.d/65-usb-peripherals-lowlatency.rules`), tuned keyboard repeat (`RepeatDelay=200`, `RepeatRate=45` in `~/.config/kcminputrc`) preserving G203 `PointerAcceleration=0.000` flat profile, and added `blockcompositing=true` + `tearing=true` to the KWin gaming rule.
  - **System Stability (`udev` + `firewalld` + `VM`):** fixed `/etc/udev/rules.d/60-nvme-performance.rules` (`SUBSYSTEM=="block", KERNEL=="nvme[0-9]*n[0-9]*"` with `rq_affinity=2`) eliminating partition `udev-worker` errors in `journalctl`, resolved `firewalld` `ZONE_CONFLICT` on `docker0`, and replaced percentage-based `dirty_ratio` with fixed `vm.dirty_bytes = 268435456` (256 MB) / `vm.dirty_background_bytes = 67108864` (64 MB), `vm.watermark_scale_factor = 125`, and `kernel.sched_autogroup_enabled = 1`.
- **Path of Exile Addons & Overlays Comprehensive Repair (21:45 – 21:51):**
  - **Broken AppImage Symlink & Auto-Updater Protection (`awakened-poe-trade`, `exile-compass`, `exilence-ce`):** `Awakened-PoE-Trade` had auto-updated to `3.30.101` and deleted `3.29.108`, leaving `Awakened-PoE-Trade.AppImage` as a broken symlink (`No such file or directory`); repointed the symlink and updated all three launchers in `~/.local/bin/` to dynamically detect and relink the latest versioned `.AppImage` on startup.
  - **Pre-configured Paths & Account (`Client.txt`, `production_Config.ini`, `Filtros`, `Builds`):** populated `clientLog` (`/home/exeq/Juegos/PathOfExile/Logs/Client.txt`), `gameConfig` (`/home/exeq/Juegos/PathOfExile/Filtros/production_Config.ini`), and `accountName` (`maniatic02#4455`) in `~/.config/awakened-poe-trade/apt-data/config.json`; populated `EXILECOMPASS_POE1_LOG_FILE_PATH_V1`, `EXILECOMPASS_POE2_LOG_FILE_PATH_V1`, and `EXILECOMPASS_LOG_FILE_PATH_V1` in `~/.config/com.juddisjudd.exilecompass/settings.json`; created standard symlink `~/Documents/My Games/Path of Exile -> ~/Juegos/PathOfExile/Filtros`.
  - **Path of Building Flatpak Sandbox & Builds Link (`community.pathofbuilding.PathOfBuilding`):** granted `--filesystem=/home/exeq/Juegos/PathOfExile:rw`, `--filesystem=xdg-documents:rw`, and `--filesystem=xdg-download:rw` via `flatpak override --user`, and linked PoB's internal `Builds` folder directly to `/home/exeq/Juegos/PathOfExile/Builds`.
  - **Wayland / Xwayland Overlay Hotkeys, XKB Map & Always-On-Top KWin Rule:** enabled `XwaylandEavesdrops=all` and `XwaylandEavesdropsMouse=true` in `kwinrc`, added `setxkbmap us` + `--ozone-platform=x11` / `GDK_BACKEND=x11` in addon launchers (fixing `XkbGetKeyboard failed to locate a valid keyboard!`), added KWin rule `[5]` (`above=true`, `noborder=true`) for `awakened-poe-trade|exilecompass`, updated `poe-ahk` to run inside the PoE Proton prefix, added `/dev/uinput` + `input` group rule in `blindaje-seguridad`, and updated `poe-tools` to launch overlays as persistent `systemd-run --user` services.
- **ViewSonic VX2457-mhd Hardware DDC/CI Tuning & Native EDID Color Calibration (22:53 – 22:56):**
  - **Hardware Inspection (`ddcutil` on `/dev/i2c-2` + `fwupdmgr`):** identified monitor as **ViewSonic VX2457** (`VSC-VX2457`, Product Code `0xb931`, Mfg Year `2016/W51`, `15,032` hours runtime, internal **Novatek** scaler controller `0x12`, ROM firmware `0.0` non-flashable via HDMI/LVFS).
  - **Native EDID Color Profile & Hardware VCP Calibration:** switched KWin Wayland `HDMI-A-1` color profile source from generic `sRGB` to native hardware `EDID` (`Gamma 2.2`, exact panel RGB chromaticity primaries), calibrated the Novatek controller via DDC/CI (`Brightness=90`, `Contrast=72`, `Sharpness=75`, `Color Preset=6500K D65`), added `i2c` group and `i2c-dev` module persistence in `blindaje-seguridad`, and created `~/.local/bin/monitor-ctl` (`status`, `gamer`, `studio`, `noche`, `brillo`, `contraste`, `nitidez`).

### November 19 — Awakened PoE Trade `app.asar` ENOENT & FUSE Mount Crash Fix + System-Wide US English Locale & Keyboard Lock
- **Awakened PoE Trade Root Cause (`Error: ENOENT, logs not found in /tmp/.mount_Awaken.../resources/app.asar` & `status=7/BUS`):**
  1. In `main.js`, Awakened PoE Trade's embedded HTTP server (`127.0.0.1:<port>`) handles static requests with `fs.createReadStream(path.join(__dirname, r)).pipe(t)` without attaching an `.on("error", ...)` listener to the `ReadStream`. Any request to a non-existent route (such as `/logs`) throws an unhandled `ENOENT` stream error on `app.asar`, triggering Electron's fatal `A JavaScript error occurred in the main process` dialog.
  2. Running directly from a FUSE-mounted AppImage in `/tmp/.mount_Awaken*` caused `SIGBUS` (`status=7/BUS`) crashes during long gaming sessions or service restarts when the temporary FUSE mount invalidated open file descriptors.
- **Permanent Fix (`~/.local/bin/awakened-poe-trade` & `~/Juegos/PathOfExile/Awakened-PoE-Trade/appdir`):**
  - Extracted the AppImage permanently into `~/Juegos/PathOfExile/Awakened-PoE-Trade/appdir` (eliminating `/tmp/.mount_*` FUSE volatility) and patched `appdir/resources/app.asar` (`main.js` + SHA-256 ASAR header integrity) so `createReadStream` strips query strings and catches `error` events cleanly with HTTP `404` (`S.on("error",()=>{t.statusCode=404,t.end()})`).
  - Updated `~/.local/bin/awakened-poe-trade` to automatically re-extract and re-apply the binary ASAR patch whenever the auto-updater downloads a newer `Awakened-PoE-Trade-*.AppImage`.
- **Recovery: KDE Plasma 6 (EndeavourOS + Matrix KWin FX) Restored as Primary Desktop, 100% English OS, XDG Dirs & US Keyboard (05:09 – 05:19):**
  - **Primary Desktop Restored to KDE Plasma 6 (`plasma.desktop`):** reverted `plasmalogin` default in `~/.local/bin/blindaje-seguridad` from `hyprland.desktop` back to `/usr/share/wayland-sessions/plasma.desktop` (preserving Hyprland as optional secondary session), restoring full EndeavourOS Plasma 6 workflow and KWin 6 Matrix FX (`kwin6_effect_tv_glitch` in `#00ff41` for window open/close, `better_blur_dx`, `kwin4_effect_shapecorners`, `kwin4_effect_geometry_change`, `wobblywindows`, `magiclamp`, `diminactive`, `sheet`, `slide`, `mouseclick`, plus `org.matrix.shaderwall` and `org.matrix.hud`).
  - **100% English (`en_US.UTF-8`) & US Keyboard (`us`) Locked Everywhere (`es` purged):** enforced `us` keyboard layout live in Hyprland (`hyprctl reload`), `~/.config/hypr/hyprland.lua`, `~/.config/kxkbrc`, `~/.config/environment.d/00-english-locale.conf`, `~/.config/plasma-workspace/env/00-english-locale.sh`, `~/.config/shell/matrix-core.sh`, `~/.local/bin/{poe-tools,awakened-poe-trade,exile-compass}`, and `~/.local/bin/blindaje-seguridad` (`/etc/locale.conf`, `/etc/vconsole.conf`, `/etc/X11/xorg.conf.d/00-keyboard.conf`), with layout-switching hotkeys disabled in `~/.config/kglobalshortcutsrc`.
  - **Standardized English XDG User Directories (Zero Data Loss):** migrated `~/Escritorio → ~/Desktop`, `~/Descargas → ~/Downloads`, `~/Documentos → ~/Documents` (merged cleanly with `My Games`), `~/Imágenes → ~/Pictures`, `~/Música → ~/Music`, `~/Vídeos → ~/Videos`, `~/Plantillas → ~/Templates`, `~/Público → ~/Public`, updated `~/.config/user-dirs.{dirs,locale}` to `en_US`, and updated all 13 scripts/KDE configs (`plasma-org.kde.plasma.desktop-appletsrc`, `kscreenlockerrc`, `spectaclerc`, `user-places.xbel`, `centro_de_control.py`, `cambiar-fondo-{matrix,espacio}`, `convert-to-instagram`, `wow-addons-manager`, `respaldo-usb`, `matrix-core.sh`, `matrix-wall.py`, `matrix-shot.sh`) to English paths.

---

## 2026-11-21 — UKI Boot Lockout Recovery, Log Hygiene, ~32 GiB NVMe Cleanup, Offline Docs & Rescue USB v2.0

### 1. Root Cause Analysis & Recovery from UKI Boot Lockout (`02:59 – 04:41`)
- **Incident:** After running `~/Proyectos/matrix-os/bin/matrix-harden-and-tune`, the system failed to boot on both the main kernel (`7.3.5-arch1-1`) and the LTS fallback (`6.18.64-1-lts`).
- **Root Cause:** `matrix-harden-and-tune` wrote `/etc/dracut.conf.d/99-matrix-cmdline.conf` with `kernel_cmdline+=` omitting `rw root=UUID=...`. Under `dracut --uefi` (UKI layout), defining `kernel_cmdline` bypasses dracut's `hostonly_cmdline` fallback, causing `reinstall-kernels` to bake UKIs with no root filesystem parameter.
- **Recovery:** Booted from the Ventoy Live USB, chrooted into the NVMe root partition, restored `rw root=UUID=d472a732-533b-44d1-9026-b8cebd2a1fc8` inside `/etc/dracut.conf.d/99-matrix-cmdline.conf`, and rebuilt kernels.
- **Permanent Prevention:** Hardened `~/Proyectos/matrix-os/bin/matrix-harden-and-tune` to dynamically source `/etc/kernel/cmdline`, enforce a strict pre-flight check that aborts before touching `dracut` or running `reinstall-kernels` if `root=` is absent, stop auto-enabling `irqbalance`, and make `usbguard` opt-in (`ENABLE_USBGUARD=1`).

### 2. System-Wide Boot & Journal Error Elimination (`04:45 – 05:06`)
- **Idempotent TITAN Boot Shield (`~/.local/bin/blindaje-seguridad` -> `/usr/local/bin/titan-blindaje-root.sh`):**
  - Introduced `write_if_changed` so `blindaje-seguridad.service` no longer unconditionally reloads `firewalld`, `NetworkManager`, `systemd-resolved`, `docker`, or fires a global `udevadm trigger` on every boot — eliminating 75 boot-time `firewalld` `iptables` warnings, Docker firewall reload races, and ~5.5 s of startup overhead.
- **NVMe udev Rule Fix (`/etc/udev/rules.d/60-nvme-performance.rules`):**
  - Scoped the rule with `ENV{DEVTYPE}=="disk"` so `queue/scheduler`, `queue/read_ahead_kb`, and `queue/rq_affinity` target only the block device (`nvme0n1`) rather than partitions (`nvme0n1p1`/`p2`), cutting 24 `udev-worker` boot errors to `0`.
- **UKI Pipeline & Permissions Hygiene (`/etc/kernel/`):**
  - Normalized `/etc/kernel/install.conf` (`0644`, fixing non-root `kernel-install inspect`), masked duplicate non-UKI `kernel-install-for-dracut` hooks (`50-dracut-kifd.install`, `50-dracut-fallback.install`, `90-loaderentry-kifd.install`, `90-loaderentry-fallback.install`) via `/dev/null` symlinks in `/etc/kernel/install.d/`, verified embedded `.cmdline` PE sections in both `7.3.5-arch1-1` and `6.18.64-1-lts` UKIs with `objcopy`, and removed 140 MiB of redundant `/boot/initramfs-*.img` files.
- **Kernel Modules, Services & Shutdown Fixes:**
  - Added `sch_fq` alongside `tcp_bbr` in `/etc/modules-load.d/bbr.conf` and set `0644` permissions across `/etc/modules-load.d/*.conf` (fixes early-boot `systemd-sysctl` `net/core/default_qdisc` error).
  - Disabled `irqbalance.service` (eliminates thermal and NVMe managed-IRQ `Permission denied` errors on single-socket Ryzen desktop) and `usbguard.service` (eliminates 35 UEvent warnings and prevents silent USB/ESP32/phone lockout).
  - Uncommented `WIRELESS_REGDOM="AR"` in `/etc/conf.d/wireless-regdom` (fixes `cfg80211` udev exit code 1), fixed `root:root` ownership on `/usr/share/plymouth/themes/zion-matrix`, and added `~/.config/systemd/user/docker-desktop.service.d/timeout.conf` (`TimeoutStopSec=15s`) to prevent 90 s shutdown timeouts.
  - Packaged the full idempotent verification/repair routine into `~/.local/bin/reparar-linux`. Post-run status: `0` failed systemd units (system & user), `pacman -Dk` clean, `titan-doctor` 100% `[OK]`.

### 3. NVMe Disk Cleanup & Single-DE Consolidation (`05:07 – 05:45`, ~32 GiB Reclaimed)
- **Removed Secondary Compositor (Hyprland):** uninstalled `hyprland`, `vshyprland-manager`, `vswallpaper-effect`, `xdg-desktop-portal-hyprland`, `grim`, `slurp`, and 15 exclusive dependencies (`21` packages, `101.82 MiB`) plus `~/.config/hypr`, leaving KDE Plasma 6 (`plasma.desktop`) as the sole Wayland session.
- **Reclaimed ~32 GiB Safely (Zero Personal Data/Games Touched):**
  - User caches: `~/.cache/yay` (`10 GiB`), `~/.npm/{_cacache,_npx}` (`3.8 GiB`), closed Chromium/Brave caches (`2.9 GiB`), `~/.gradle/caches` (`1.4 GiB`), plus `debuginfod_client`, `pip`, and `pnpm` caches.
  - System caches (`~/.local/bin/limpiar-disco-root`): `/var/cache/pacman/pkg` (`6.68 GiB`, 1,774 packages via `paccache -rk0`), orphaned system Flatpak ostree objects (`741.7 MB`), journal vacuum (`50M`), and `fstrim -a`.
  - Obsolete Antigravity duplicates: removed `~/.local/lib/antigravity-updated` (`500 MB`), uninstalled legacy `antigravity-ide 2.7.0-1` + `/opt/antigravity-ide` + `~/.antigravity-ide` + `~/.config/Antigravity IDE` + `~/.gemini/antigravity-ide` (`~4.2 GiB`), and pruned its two stale MCP entries from `~/.gemini/config/mcp_config.json` (preserving `antigravity-appimage 2.31.2-1` and `data-agent-kit-plugin`).
  - **Result:** NVMe root (`/`) reduced from `293 GiB` (`67%`, `151 GiB` free) to **`261 GiB` (`59%`, `182 GiB` free)**.

### 4. Offline Linux Knowledge Base & Ventoy Master Rescue USB v2.0 (`05:16 – 06:06`)
- **Offline Reference Stack on Host:**
  - Installed `arch-wiki-lite` (`20261101-1`, `20.87 MiB`, full offline ArchWiki via `wiki-search`), refreshed `tldr` offline cache (`7,648` pages), and authored host-specific reference guides (`~/Documents/MANUAL_LINUX_ENDEAVOUROS_EXEQ.md`, `~/Desktop/LEEME_INICIAR_DESDE_BASH.txt`).
- **Ventoy Master Rescue USB (`/dev/sda1`) Upgraded:**
  - Added SHA-256-verified **`systemrescue-13.03-amd64.iso`** (`1.4 GB`: GParted, TestDisk, PhotoRec, `ddrescue`, `smartctl`, `fsarchiver`, `Memtest86+`, `arch-chroot`, Xfce) alongside `EndeavourOS_Titan-Nova-2026.08.15.iso`.
  - Upgraded `RESCATE_NOTEBOOK.sh` to v2.0 with automatic UKI/`dracut` `root=UUID=` validation and repair, `reinstall-kernels`, `objcopy` `.cmdline` verification, `sbctl` signing, forensic `journalctl --root=/mnt` inspection, chroot service disabling, and `/etc/kernel` + `/etc/dracut.conf.d` restore from USB backup.
  - Upgraded portable AI suite (`herramientas_live/ai_asistente/`): refreshed `Antigravity-portable.AppImage` (`v2.31.2`) and `claude-standalone` (`v2.1.330`), fixed root launcher `ASISTENTE_IA.sh`, added automatic `noexec` `/tmp` staging and `APPIMAGE_EXTRACT_AND_RUN=1` fallback for Live ISOs without `libfuse2`, added Linux-expert system prompt, repaired `CHAT_IA_BASH.sh` (fixed `<stdin>` `__file__` bug, updated to `gemini-2.5-flash` + offline `/diag`, `/manual`, `/rescate` commands), and added a 1-step Desktop IDE + Mini AI installer.
  - Added unified beginner-friendly entry point `EMPEZAR.sh` + `00_LEEME_INICIAR_DESDE_BASH.txt`, synced `Respaldo_PC_Exeq` (and updated `~/.local/bin/respaldo-usb` to always back up `/etc/kernel/` and `/etc/dracut.conf.d/`), regenerated `CHECKSUMS_SHA256.txt`, verified `100%` SHA-256 integrity, and safely unmounted `/dev/sda1`.

### 5. System & AI Desktop Upgrades (`14:15 – 14:28`)
- Full system sync and AUR desktop upgrades (`pacman.log`):
  - Core/libraries: `gwenhywfar` (`5.14.1-4 -> 5.14.4-1`), `gwenhywfar-gtk` (`5.14.1-4 -> 5.14.4-1`), `python-yaml` (`6.0.3-2 -> 6.0.4-1`).
  - AI desktop clients: `claude-desktop` (`5.11492.5-1 -> 6.28899.2-1`), `chatgpt-desktop` (`26.1111.71704-1 -> 26.1117.41037-1`).

### 6. Autonomous Multi-Agent Stack, Global Skills & Energy-Efficient Tier Protocol (`16:09 – 16:28`)
- **Dune Architecture & 3-Pillar Autonomous Loop (`ExePaginasweb`):**
  - Deployed physical guardrails (`scripts/audit-guardrails.mjs`), layer import-boundary enforcement (`scripts/audit-imports.mjs`), unified verification loop (`scripts/verify-loop.mjs`, `PASS 100/100` in `9.7 s`), and self-testing adversarial evals (`scripts/run-agent-evals.mjs`, `6/6` `100%`), enforced in `.husky/pre-commit` and `.github/workflows/verify.yml`.
- **Global Agent Skills & Permanent Startup Protocol (`~/.gemini/config/`):**
  - Integrated Top 10 AI Engineering & UI/UX/Design skill repositories (`addyosmani/agent-skills`, `vercel-labs/agent-skills`, `anthropics/skills`, `promptfoo/promptfoo`, `nextlevelbuilder/ui-ux-pro-max-skill`, `google-labs-code/stitch-skills`, `jakubkrehel/skills`, alongside `obra/superpowers`, `mattpocock/skills`, `google/skills`, and `supabase/agent-skills`).
  - Promoted **20 canonical non-duplicated skills** globally to `~/.gemini/config/skills/` and persisted the **Tier 1–4 Energy-Efficient Execution Protocol** (Progressive Disclosure, max 2–3 local swarm workers, Circuit Breaker at 3 repeated failures, idle daemon hygiene) in `~/.gemini/config/GEMINI.md`.

### 7. Linux Power Efficiency, Matrix OS v3.0 Visual Repair & Automated Anti-Loss Backups (`16:30 – 16:35`)
- **Power & Thermal Efficiency (`amd_pstate`):** switched daily desktop CPU profile from `performance` to `balanced` (`powerprofilesctl set balanced`) to cut idle electricity draw and heat on Ryzen 5 8500G while keeping on-demand boost and `modo-gamer` / `jugar-wow` performance switching intact.
- **Matrix OS v3.0 Graphics & Smoothness (`KDE Plasma 6 Wayland`):**
  - Repaired broken `~/.config/kwinrulesrc` symlink pointing to `~/Proyectos/matrix-os/packages/kwin/.config/kwinrulesrc` (`matrixctl doctor`: `0` critical errors).
  - Switched active desktop profile from `gamer` (shader/blur paused) back to **`cyber`** (Katakana GLSL shader + `better_blur_dx` + KWin 6 Matrix FX) and tuned `AnimationDurationFactor=0.75` for crisp 75 Hz window transitions.
- **Anti-Loss Protection (`matrix-auto-backup.timer`):**
  - Deployed `~/.local/bin/matrix-auto-backup` with a persistent daily user systemd timer (`~/.config/systemd/user/matrix-auto-backup.{service,timer}`, `Nice=19`, `IOSchedulingClass=idle`) creating `chmod 600` rolling 7-day snapshots in `~/.local/share/matrix-backups/` (`chmod 700`) of KDE/KWin configs, `~/.local/bin`, `~/.gemini/config/`, and Matrix OS profiles.
  - Verified `~/Downloads` is clean of exposed sensitive documents and `titan-doctor` is `100% [OK]`.


---

## 2026-11-25 — Dota 2 20-FPS Regression Forensic Investigation (`Mesa 26.3.1` `VK_AMD_anti_lag`), `<1s` RADV Shader Cache & Pure CachyOS Gaming Pipeline

### 1. Problem Statement & Symptoms (`22:54 – 23:15`)
- **Symptoms reported:**
  1. **Slow shader processing & confusing Steam UI:** Steam repeatedly stalled game launches with multi-gigabyte *"Processing Vulkan shaders..."* Fossilize queues (`3.4 GB` `fozpipelinesv6` under `~/.local/share/Steam/steamapps/shadercache/570`), while enabling *"Show all compatibility tools"* in Dota 2's Compatibility menu exposed ~20 legacy Proton/Runtime entries that risked breaking native execution or triggering VAC mismatches.
  2. **Severe framerate collapse (`120 FPS → 20–24 FPS`):** Dota 2 (`AppID 570`) had previously sustained **120+ FPS** on the **AMD Ryzen 5 8500G + Radeon 740M (`PHOENIX2`, 4 CUs RDNA3)**, but was now locked at **20–24 FPS** (`~41.6 ms` frametime) despite low CPU (`~19%`) and GPU (`~35–39%`) utilization.

### 2. Step-by-Step Forensic Investigation & Elimination of Secondary Bottlenecks (`22:55 – 23:44`)

1. **BIOS, UMA VRAM & DDR5 EXPO Hardware Audit (Verified 100% Healthy):**
   - Verified dedicated UMA frame buffer in sysfs (`/sys/class/drm/card1/device/mem_info_vram_total`): **`4096 MiB` (4 GB fixed in BIOS)** active, ~`2.5–3.7 GiB` utilized in-game with zero GTT thrashing.
   - Verified Dual-Channel memory configuration via `udev` SMBIOS DMI tables and `amdgpu` clocks: **`2 × 16 GiB DDR5 @ 6000 MT/s`** (`pp_dpm_mclk = 3000 MHz *`, `pp_dpm_fclk = 2000 MHz *` 1:1 Infinity Fabric).
   - Verified CPU frequency scaling & scheduler: `amd-pstate-epp` (`performance` governor/EPP boosting to **`5.08 GHz`**) running under CachyOS/SteamOS **`scx_lavd 1.1.4`** (`--performance` BPF `sched_ext` scheduler) + `ananicy-cpp` (`cachyos-ananicy-rules-git`, `nice -5` on `dota2`) + Kernel `7.3.6-arch1-1` native `/dev/ntsync`.

2. **Instant `<1s` Vulkan Shader Loading (Eliminating Steam's 3.4 GB Fossilize Replay):**
   - Inspected `~/.local/share/Steam/logs/shader_log.txt` and `config.vdf`: Steam had queued `"ProcessingQueue" "570;"` against a `3.4 GB` `fozpipelinesv6` archive, even though `Mesa 26.3.1-arch1.3` (`RADV` + `ACO` + `VK_EXT_graphics_pipeline_library` / GPL) already held **`645 MiB` of pre-compiled native `PHOENIX2` binary shaders** inside `mesa_shader_cache_sf`.
   - Extracted and preserved the `645 MiB` compiled RADV binary cache into a dedicated NVMe path (`~/.cache/dota2_radv_cache/mesa_shader_cache_sf`), set `"DisableShaderCache" "1"` in `~/.local/share/Steam/config/config.vdf`, purged the redundant `3.4 GB` `fozpipelinesv6` replay queue, configured `~/.local/share/Steam/steam_dev.cfg` (`@unShaderBackgroundProcessingThreads 12` + HTTP/2 multi-connection downloads), and set `CompatToolMapping` global default (`"0"`, priority `75`) to `proton-cachyos-11.0-20261015-slr-x86_64_v3` while leaving `AppID 570` unmapped so Dota 2 defaults cleanly to **`Steam Linux Runtime 3.0 (sniper)`**.

3. **Secondary System & Engine Bottlenecks Discovered and Fixed Along the Way:**
   - **Radeon 740M GPU DPM Clock Lock (`800 MHz → 2799 MHz`):** Removing `gamemoderun` (which conflicted with `scx_lavd` / `ananicy-cpp` and threw `ioprio` + `pkexec` errors inside `pressure-vessel`) left `/sys/class/drm/card1/device/power_dpm_force_performance_level` in `auto`, keeping `sclk` downclocked at **`800 MHz`** instead of **`2799 MHz`**. Wired passwordless Polkit `gpuclockctl 1 set high` on launch (and `set auto` on exit) directly into `~/.local/bin/titan-game-run`, unlocking the full **`2799 MHz`** iGPU clock without `gamemoded` or `LD_PRELOAD` injection.
   - **Audio Mixer Underrun Stall (`snd_mixahead "0.001" → "0.025"`):** Found `"snd_mixahead" "0.001"` (`1 ms` mix buffer — smaller than PipeWire's `5.33 ms` `256/48000` quantum) and `"engine_no_focus_sleep" "30"` (`1000 ms / ~41.6 ms = 24 FPS` during unfocused/Spectacle screenshot events) persisted in `machine_convars.vcfg`. Normalized to `"0.025"` and `"0"`.
   - **KWin 6 Wayland Direct Scanout Restoration (`ICC → sRGB`):** `HDMI-A-1` (`1920x1080@74.99Hz`) had `"colorProfileSource": "ICC"`, causing KWin 6 to disable zero-copy Direct Scanout and run a full-screen color shader pass on every frame. Switched live to `kscreen-doctor output.HDMI-A-1.colorProfileSource.sRGB`, restoring zero-copy Direct Scanout + `AllowTearing=true`.

4. **Differential A/B Test (`Proton-CachyOS 11` vs `Native Linux Vulkan`):**
   - Testing Windows `dota2.exe` under `proton-cachyos-11.0` initially crashed at startup (`dota2_2026_1125_232857_0_accessviolation.mdmp`). Inspecting the minidump binary strings revealed `No valid vcs file found for shader spritecard.vfx` because `-vulkan` was passed to Windows `dota2.exe` without the optional Windows Vulkan DLC.
   - Added automatic `-vulkan → -dx11` translation for Proton sessions in `titan-game-run` (`DXVK 2.x` + `NTSYNC` → `RADV`).
   - **Crucial A/B Result:** Under `Proton-CachyOS 11` (`-dx11` → `DXVK`), Dota 2 immediately surged to **`120+ real FPS`** (`342%` multi-thread Zen 4 CPU load, `2799 MHz` SCLK, `~8.3 ms` frametime) — **proving 100% that BIOS, UMA VRAM, DDR5-6000, KWin, and RADV hardware performance were intact** — However, Valve intentionally blocks **VAC online matchmaking** when running Dota 2 through Proton on Linux (*"Valve Anti-Cheat was unable to verify that your machine is secure"*).
   - Switching back to **Native Linux (`Steam Linux Runtime 3.0`)** immediately dropped performance back from **`120 FPS` to `20 FPS`** (`143%` CPU, `39%` GPU busy), isolating the regression strictly to the **Native Linux Vulkan codepath**.

### 3. The Smoking Gun: Instruction-Level Disassembly (`Mesa 26.3.1` `VK_AMD_anti_lag` Sleep Bug) (`23:45 – 23:51`)
- Attached `eu-stack` and `gdb` to the live `20 FPS` Native Linux `dota2` process (`PID 158307`) across consecutive samples. **100% of main-thread samples (`TID 158307`) were blocked on identical program counters (`SYSCALL=230` = `clock_nanosleep`):**
  ```text
  #0  0x7f52baaa08f2 -> libc.so.6 + 0xa08f2
  #1  0x7f5283173c37 -> libvulkan_radeon.so + 0x373c37  (os_time_nanosleep_until + 0x67 -> call clock_nanosleep)
  #2  0x7f52b10d5d7e -> librendersystemvulkan.so + 0x4d4d7e  (CAMDAntiLagVulkan -> vkAntiLagUpdateAMD)
  #3  0x7f52b117e805 -> librendersystemvulkan.so + 0x57d805
  ```
- **Root Cause:**
  1. `Mesa 26.3.1` (`libvulkan_radeon.so`) advertises the **`VK_AMD_anti_lag`** device extension (`vkAntiLagUpdateAMD`).
  2. Whenever Dota 2's **AMD Anti-Lag 2** setting (`r_low_latency "1"`) is enabled on Native Linux Vulkan, Source 2's `CAMDAntiLagVulkan` invokes `vkAntiLagUpdateAMD` on Thread 1 every frame, which enters `os_time_nanosleep_until` (`clock_nanosleep`) inside `libvulkan_radeon.so` and **sleeps the main engine thread for ~40 ms per frame — hard-clamping framerate to `20–24 FPS`** while leaving both CPU and GPU mostly idle!
  3. Under `Proton-CachyOS` (`-dx11` → `DXVK`), `amd_ags_x64.dll` is a no-op under Wine and never touches `VK_AMD_anti_lag`, explaining why Proton ran at `120 FPS` while Native Vulkan stalled at `20 FPS`.
  4. Furthermore, whenever `"setting.useadvanced"` in `video.txt` drifted to `"0"` (*Use basic settings*), Source 2's startup preset generator saw `VK_AMD_anti_lag` advertised by RADV and **silently re-enabled `"setting.r_low_latency" "1"` on its own**!

### 4. Permanent Fix & Physical Guardrails (`titan-game-run v3.1`) (`23:51 – 23:58`)
- **Live Verification:** Executing `r_low_latency 0` inside the running Native Linux Dota 2 console **immediately jumped framerate from `20 FPS` back to `120+ real FPS`** with **100% valid VAC online matchmaking**.
- **Permanent Multi-Layer Lock (`~/.local/bin/titan-game-run v3.1` & `autoexec.cfg`):**
  1. Updated `autoexec.cfg` with `r_low_latency "0"` and `engine_low_latency_sleep_after_client_tick "false"`.
  2. Hardened `~/.local/bin/titan-game-run` (`v3.1`) to sanitize `video.txt` before every launch (`"setting.useadvanced" "1"`, `"setting.r_low_latency" "0"`, `"setting.shaderquality" "0"`, `"setting.cl_globallight_shadow_mode" "0"`, `"setting.mat_viewportscale" "0.850000"`, `"setting.r_dota_fsr_upsample" "1"`), enforce **`chmod 444` (read-only)** on `video.txt` so Source 2 / Steam Cloud can never flip `useadvanced` back to `"0"` or auto-enable `r_low_latency`, and append `+r_low_latency 0 +engine_no_focus_sleep 0 +fps_max 150` directly to the engine startup arguments.
- **Final Verified State:**
  - **Shader Load Time:** **`< 1 second`** (zero Steam Fossilize replay wait; `645 MiB` pre-compiled RADV cache on NVMe).
  - **In-Game Performance:** **`120–150 real FPS`** (`~6.6–8.3 ms` frametime, `2799 MHz` Radeon 740M, `5.08 GHz` Zen 4, `sRGB` Direct Scanout + `AllowTearing=true`).
  - **Anti-Cheat & Compatibility:** **100% Native Linux (`Steam Linux Runtime 3.0`) with VAC verified**, while all Windows Steam titles default globally to `Proton-CachyOS 11` (`NTSYNC`).

---

## 2026-12-02 — Post-Reboot Emergency Mode Forensic RCA (Orphan UKI `7.3.6-arch1-1` + `reparar-linux` / `modprobe` Bugs)

### 1. Incident Timeline (Verified via `journalctl` & `/var/log/pacman.log`)
- **2026-12-01 `05:41`:** `pacman -Syu` upgraded `linux` (`7.3.6-arch1-1` → `7.3.6-arch1-2`) while `7.3.6-arch1-1` was still running. `kernel-modules-hook` (`10-linux-modules-post.hook`) temporarily restored `/usr/lib/modules/7.3.6-arch1-1/` (including `vmlinuz`) for the live session.
- **2026-12-01 `05:49`:** Running `reinstall-kernels` while the restored `/usr/lib/modules/7.3.6-arch1-1/vmlinuz` still existed recreated an orphan UKI `/efi/EFI/Linux/68d2576fbfae4bdf976f4dc7854d0f10-7.3.6-arch1-1.efi`. After rebooting, `linux-modules-cleanup.service` deleted `/usr/lib/modules/7.3.6-arch1-1/`, leaving the `.efi` binary orphaned on the ESP without matching kernel modules.
- **2026-12-02 `03:35–03:36`:** `reparar-linux` ran, printed the orphan `7.3.6-arch1-1.efi` alongside `7.3.6-arch1-2.efi` and `6.18.66-1-lts.efi`, did **not** prune orphan UKIs, ran `reinstall-kernels` **before** applying `blindaje-seguridad` (`/etc/modprobe.d/*`), and pinned an exact kernel filename in EFI NVRAM via `bootctl set-default`.
- **2026-12-02 `03:41:29` (Boot `-1`):** System booted `Linux 7.3.6-arch1-1` (old cmdline `nvme_load=YES`). Because `/usr/lib/modules/7.3.6-arch1-1/` no longer existed:
  - `zram-generator` failed (`modprobe zram` exit 1) → timeout waiting for `/dev/zram0`.
  - `systemd-modules-load` failed on every module (`sch_cake`, `tcp_bbr`, `ntsync`, `sch_fq`, `i2c_dev`, `uinput`, etc.).
  - Mounting `/efi` failed with `mount: /efi: unknown filesystem type 'vfat'` → `local-fs.target` failed → dropped directly into **Emergency Mode**.
- **2026-12-02 `03:50–03:53`:** User rescued the machine via **Ventoy** chroot, rebuilt valid UKIs (`depmod` mtime `03:50`), removed the orphan `7.3.6-arch1-1.efi`, and booted cleanly into `7.3.6-arch1-2` (`Boot 0`, 0 failed systemd units).

### 2. Additional Active Bug Found in Boot `0`
- `/etc/modprobe.d/blacklist-legacy-netfilter.conf` used `install nf_conntrack_{irc,pptp,h323} /bin/false`, causing `NetworkManager` (`nm-shared` hotspot) to log 3 `<error>` entries on every boot when running `/usr/bin/modprobe --use-blacklist nf_nat_{irc,pptp,h323}` (exit code 1 instead of clean skip).

### 3. Permanent Guardrails Applied to Scripts (`~/.local/bin/`)
- **`~/.local/bin/reparar-linux`:**
  1. Applies `blindaje-seguridad --post-hook` **before** rebuilding UKIs so `dracut` packages up-to-date `/etc/modprobe.d/*` and `/etc/sysctl.d/*`.
  2. Replaces blind `reinstall-kernels` with per-kernel `kernel-install add` strictly gated on `pacman -Qo /usr/lib/modules/<kver>/vmlinuz` + `modules.dep` (immune to `kernel-modules-hook` temporary backups).
  3. Automatically prunes orphan UKIs in `/efi/EFI/Linux/` (only after verifying ≥1 valid pacman-owned UKI exists).
  4. Replaces hardcoded NVRAM version pins with a dynamic `systemd-boot` glob (`<machine-id>-*-arch*.efi`).
- **`~/.local/bin/blindaje-seguridad`:**
  1. Replaced `install ... /bin/false` with clean `blacklist` directives in `blacklist-watchdog.conf` and `blacklist-legacy-netfilter.conf` (`nf_conntrack_*` + `nf_nat_*`) so `modprobe --use-blacklist` exits `0` with zero journal errors.
  2. Replaced `reinstall-kernels` in section `[8/9]` with pacman-owned `kernel-install add`.
- **`~/.local/bin/titan-doctor`:**
  1. Reads `LoaderEntries` directly from `/sys/firmware/efi/efivars/` (no root required) and flags any orphan UKI whose kernel lacks `pacman -Qo` + `modules.dep` as `[FALLO]`.
  2. Flags hardcoded NVRAM `Default Entry` pins and active `modprobe '/bin/false'` errors in `journalctl -b 0`.

### 4. Evening Follow-Up (`18:37`): Broken `kernel-install` UKI Pipeline After `07:30` Reinstall + `AnimationDurationFactor=2` Desktop Slowness
- **Root Causes Found:**
  1. **Broken UKI Generator (`kernel-install`):** At `07:15–07:30`, switching `mkinitcpio` → `kernel-install-for-dracut` recreated the 0-byte package-owned mask `/etc/kernel/install.d/50-dracut.install` while `50-dracut-kifd.install -> /dev/null` remained masked. Result: `kernel-install inspect` had **zero** `50-dracut` plugins, `blindaje-seguridad.service` failed on boot (`Error: /usr/lib/modules/6.18.66-1-lts/vmlinuz is missing .efi suffix.`, `8.15 s` delay), and `systemd-boot` showed unmanaged `linux.efi` / `linux-lts.efi` (`10.92 s` loader delay because NVRAM glob `68d2576fbfae4bdf976f4dc7854d0f10-*-arch*.efi` did not match).
  2. **Slow-Motion Desktop UI:** `~/.config/kdeglobals` had `AnimationDurationFactor=2` (set `04:12:53`), making all Plasma/KWin transitions run ~2.66× slower than the tuned `0.75` setting.
- **Fixes Applied:**
  - Restored `AnimationDurationFactor=0.75` in `~/.config/kdeglobals` and reloaded KWin live (`qdbus6 org.kde.KWin /KWin reconfigure`).
  - Hardened `~/.local/bin/reparar-linux` and `~/.local/bin/blindaje-seguridad` to create an upgrade-proof symlink `/etc/kernel/install.d/50-dracut-uki.install -> /usr/lib/kernel/install.d/50-dracut.install` (untouched by `kernel-install-for-dracut` updates), safely prune legacy `linux.efi` / `linux-lts.efi` only after all pacman-owned `${MACHINE_ID}-${kver}.efi` UKIs pass `objcopy` verification, and reset/restart `blindaje-seguridad.service`.
  - Updated `~/.local/bin/titan-doctor` to flag missing `50-dracut` plugins in `kernel-install inspect` and unmanaged legacy `.efi` entries.
  - Pending single root elevation by user: run `reparar-linux` to apply the `/etc/kernel/install.d/` + `/efi/EFI/Linux/` UKI rebuild and clear `blindaje-seguridad.service`.

---

## 2026-12-08 — World of Warcraft 3.3.5a (`FMOD Ex 4.09.07` + `Wine 11.23` + `PipeWire 1.6.12`) Audio RCA & Fix

### 1. Forensic Findings (Live Inspection of `Wow.exe` PID `14543`, `SESound.log`, `pw-top` & `journalctl`)
1. **PipeWire Buffer Exhaustion & Quantum Clamp (`31+` drops in `journalctl --user -u pipewire`):**
   - `pipewire[3258]` logged `spa.audioconvert: out of buffers on port 0 2` repeatedly during gameplay while `wireplumber[3259]` logged `<WpSiStandardLink> link failed: 1 of 1 PipeWire links failed to activate`.
   - `~/.config/wireplumber/wireplumber.conf.d/50-alsa-hi-res-low-latency.conf` (`api.alsa.period-size = 256`, `period-num = 4`) clamped `alsa_output.pci-0000_0e_00.6.analog-stereo` (`ALC897`) to `node.max-latency = 512/48000` (`10.67 ms`), preventing the hardware sink from matching WoW's `1024+` quantum while `~/.config/pipewire/pipewire.conf.d/99-studio-quality.conf` forced `default.clock.quantum = 256` (`5.33 ms`) alongside heavy 256-tap sinc resampling (`resample.quality = 10`) and a 15-tap Hilbert PSD stereo upmixer (`channelmix.upmix = true`, `hilbert-taps = 15`).
2. **`PULSE_LATENCY_MSEC=60` Ignored by `Wine 11.23` (`winepulse.so`) + `99-low-latency-pulse.conf` Starvation:**
   - Binary inspection (`strings /usr/lib/wine/x86_64-unix/winepulse.so`) confirmed `PULSE_LATENCY_MSEC` is completely ignored in Wine 11.x. Combined with `pulse.default.tlength = 512/48000` and `pulse.min.req = 128/48000` in `99-low-latency-pulse.conf`, WoW received `tlength = 6784 B` and `prebuf = 5764 B` (`5.31 ms` underrun margin vs FMOD's `21.33 ms` `1024`-frame software mixer tick), triggering `30 ms` `prebuf` cutouts under DXVK/MPQ load.
3. **In-Game `FMOD Ex 4.09.07` & Device Routing Issues (`Config.wtf` + `SESound.log`):**
   - `WTF/Config.wtf` booted with `Sound_EnableSFX "0"` and `Sound_EnableAmbience "0"` (accidental `Ctrl+S` toggle in a prior session), `Sound_OutputQuality "1"` (`22.05 kHz` Medium internal FMOD mixer), `EnableVoiceChat "1"` (spawning a second idle `FMOD::System` stream pumping silence into PipeWire), and in-session toggles (`06:01–06:14` in `SESound.log`) had enabled `Sound_EnableSoftwareHRTF "1"` and `Sound_EnableReverb "1"` (muffled comb-filtering and software Freeverb distortion in FMOD `4.09.07` under Wine).
   - `alsa_card.pci-0000_0e_00.1` (Radeon HDMI) was on `pro-audio` profile (exposing 4 bogus `Pro 3/7/8/9` sinks in WoW's audio menu), and `module-stream-restore` attenuated `World of Warcraft` to `76% (-7.15 dB)`.

### 2. Verified Fixes Applied
- **PipeWire & WirePlumber (`~/.config/pipewire/`, `~/.config/wireplumber/`):**
  - `99-studio-quality.conf` & `client.conf.d/99-studio-gaming.conf`: set `default.clock.quantum = 512`, `min-quantum = 256`, `resample.quality = 6`, and `channelmix.upmix = false`.
  - `50-alsa-hi-res-low-latency.conf`: kept `S32LE @ 48000 Hz` (`suspend-timeout = 0`) and raised `api.alsa.period-size = 512` (`4` periods = `2048` frames, `headroom = 256`), unlocking `1024/48000` hardware quantum sync.
  - `99-low-latency-pulse.conf`: restored safe global `tlength` (`48000/48000`) and added `pulse.rules` matching `World of Warcraft` / `wine-preloader` / `Wow.exe` with `pulse.min.req = 1024/48000` and `pulse.min.quantum = 1024/48000` (`21.33 ms`, verified live via `pw-top`: `R 39 1024` + `R 75 1024`, `ERR 0`, `Volume 100% / 0.00 dB`, `21.31 ms` underrun margin).
  - Switched Radeon HDMI card from `pro-audio` (4 sinks) to `output:hdmi-stereo` (1 `[VX2457]` sink) with `ALC897 Analog Stereo` pinned as default.
- **WoW 3.3.5a (`~/.local/bin/jugar-wow` + `WTF/Config.wtf`):**
  - Added pre-launch CVars enforcing `Sound_EnableAllSound "1"`, `Sound_EnableSFX "1"`, `Sound_EnableAmbience "1"`, `Sound_EnableHardware "0"`, `Sound_EnableSoftwareHRTF "0"`, `Sound_EnableReverb "0"`, `Sound_OutputQuality "2"` (`48 kHz` High), `Sound_NumChannels "64"`, `Sound_OutputDriverName "System Default"`, and `EnableVoiceChat "0"`.

### 3. System-Wide Cinema, Netflix, YouTube & PC Video Mastering (`EasyEffects 8.3.3` + `MPV/Haruna`)
- **Root Cause Found:** `easyeffects 8.3.3` (`Qt6` rewrite), `lsp-plugins-lv2`, and `calf` were already installed and up-to-date, but `EasyEffects` was **not running**, had no XDG autostart entry, and the legacy Nov 18 preset lived in `~/.config/easyeffects/output/` (EasyEffects 7 path) with negative `Crystalizer` bands and no parametric EQ or dialogue leveler, leaving `~/.local/share/easyeffects/output/` empty. Additionally, `~/.config/mpv/` had no `mpv.conf` for 5.1→2.0 center-channel dialogue downmixing.
- **Fixes Applied & Verified Live (`pw-top` `ERR = 0`):**
  - Created [TITAN-Cinema-Netflix-YouTube.json](~/.local/share/easyeffects/output/TITAN-Cinema-Netflix-YouTube.json) (`6`-stage LV2 mastering chain: `8`-band APO Parametric EQ tuned for `ALC897` sub-bass + `280 Hz` mud cut + `2.4–4.6 kHz` vocal clarity + `10.8 kHz` air shelf → Calf `Bass Enhancer` → Calf `Exciter` → LSP Stereo Cinema `Compressor` dialogue leveler → Calf `Stereo Tools` `+12%` soundstage → LSP `-0.8 dBTP` `24-bit` True-Peak `Limiter`) with an explicit **gaming bypass blocklist** (`World of Warcraft`, `Wow.exe`, `wine-preloader`, `wine64-preloader`, `dota2`) so games route directly to `ALC897` (`0 ms` extra latency) while `Firefox` (Netflix/YouTube) and media players route through `easyeffects_sink`.
  - Added KDE Wayland background autostart (`~/.config/autostart/easyeffects-service.desktop` → `easyeffects --service-mode -w`) and port autoload profiles (`analog-output-lineout` & `analog-output-headphones`).
  - Created `~/.config/mpv/mpv.conf` (shared by `mpv` and `Haruna`) with native `ao=pipewire`, ITU-R 5.1/7.1→2.0 stereo downmix with `+3 dB` Center (`FC`) dialogue boost, and Radeon 740M `VA-API` (`vo=gpu-next`, `waylandvk`) hardware video decoding.


---

## 2026-12-13 — Post-Upgrade Stabilization (`KDE Frameworks 6.33.0` + `Dolphin 26.12.0` + `Kernel 7.3.8`) & Full XDG Folder Hygiene

### 1. Root Causes Identified After `23:05` System Upgrade
1. **Live Session Binary/QML Desync (`KF 6.32.0 → 6.33.0`, `qt6-base 6.12.1-2`, `dolphin 26.12.0`, `wireplumber 0.5.21`):**
   - 20+ user daemons (`plasmashell`, `kded6`, `xdg-desktop-portal-kde`, `baloo_file`, `wireplumber`, `powerdevil`) continued running pre-upgrade binaries against `6.33.0` QML/plugins and stale `ksycoca6` / `icon-cache.kcache` / `qmlcache`, producing a blank ghost tray entry in `luisbocanegra.panel.colorizer` and `wireplumber` `wp_properties_get: assertion 'self != NULL' failed` spam.
2. **`org_kde_powerdevil` DDC/CI I2C Bus Flood (>3,000 errors/day):**
   - Continuous `DDCRC_DPMS_ASLEEP in i2c_check_open_bus_alive` and `No Display_Ref found for i2c bus: 2` errors every ~10 s in `journalctl`.
3. **Desktop Config & Stale Spanish XDG Regressions:**
   - Duplicate `Keywords=` key in `~/.local/share/applications/code.desktop` broke XDG parser; `~/.config/gtk-3.0/settings.ini` was set to light `Breeze` instead of `Breeze-Dark`; KWin logged missing `org.kde.breeze.desktop` TabBox switcher; Firefox logged `wr_glyph_rasterizer` font transform errors; Deluge, Android Emulator, and DigiKam still pointed to stale Spanish paths (`/home/exeq/Descargas`, `/home/exeq/Escritorio`, `/home/exeq/Imágenes`).
4. **Accumulated Folder Clutter & `titan-git-autopush` Divergence:**
   - `7.2 GiB` in `~/.cache/yay`; SQLite `.db` files scattered in `~/Pictures/`; `.bak` and `old_node_backup/` inside `~/.local/bin/`; loose scripts at `~/Proyectos/` root; empty directory trees across `Documents`, `Downloads`, `Videos`, and `Music`; and 11-commit `origin/main` divergence blocking `titan-git-autopush`.

### 2. Verified Fixes Applied
- **KDE / Audio / Session Stabilization:**
  - Added `~/.config/systemd/user/plasma-powerdevil.service.d/override.conf` (`POWERDEVIL_NO_DDCUTIL=1`), fixed `code.desktop`, unified GTK3 to `Breeze-Dark`, set KWin `[TabBox] LayoutName=thumbnail_grid`, configured unified global `Dolphin 26.12.0` view properties, cleared stale `ksycoca6`/`icon-cache`/`qmlcache`, ran `kbuildsycoca6 --noincremental` + `fc-cache -f`, removed the ghost tray widget entry, and restarted `plasma-powerdevil`, `wireplumber`, `plasma-kded6`, `plasma-xdg-desktop-portal-kde`, `kde-baloo`, and `plasma-plasmashell`.
- **Zero-Data-Loss XDG & Home Folder Cleanup:**
  - Relocated DigiKam databases to `~/.local/share/digikam/` and updated `digikamrc`, `deluge`, and `Emulator.conf` to English XDG paths; consolidated loose backups under `~/optimizacion/`, notes to `~/Documents/Warmane`, `~/.local/bin` backups to `~/.local/share/titan-backups/local-bin-archive/`, and root `~/Proyectos/*.py` scripts to `~/Proyectos/_scripts-archivo/`; removed verified empty folder trees, byte-identical SHA-256 `(1)` duplicates, and `7.2 GiB` of `~/.cache/yay` artifacts; rebased `linux-escritorio-correcciones-programas` cleanly onto `origin/main`.

### 3. TITAN Rescue USB v4.0 Redesign ("Conecto y Anda" Zero-Typing Pipeline)
- **Root Causes of USB Friction Found (Verified via Dec 3 `endeavouros.dat` `.bash_history`):**
  - Booting `[01] SystemRescue` required waiting `30s` at `640x480` GRUB and manually typing `mount -L Ventoy /mnt/usb && bash /mnt/usb/EMPEZAR.sh` on a black root TTY; booting `[02] EndeavourOS KDE Live` landed on an empty desktop, forcing manual `mount`/`arch-chroot` commands; the USB root had `25` cluttered scripts/files; `INSTALAR_TODO_AQUI.sh` still restored deprecated Spanish XDG folders; and `Respaldo_PC_Exeq` dated back to Oct/Nov 2026.
- **v4.0 Redesign Applied & Verified (`4.0 GiB` free on `15 GiB` Ventoy USB):**
  - **Zero-Touch Boot (`ventoy.json` + `grubsrcd_us.cfg` + `autorun0`):** Disabled Ventoy secondary submenu (`VTOY_SECONDARY_BOOT_MENU=0`), upgraded to `1920x1080`, set `4s` SystemRescue GRUB timeout with `ar_source=/dev/disk/by-label/Ventoy ar_suffixes=0 ar_nowait`, and built `/autorun0` to auto-mount `/mnt/usb`, install `/usr/local/bin/reparar`, and auto-open `REPARAR.sh` on `tty1` (or maximized `xfce4-terminal` under `dostartx`).
  - **EndeavourOS Live Persistence (`endeavouros.dat`):** Injected `REPARAR-ESTA-PC.desktop`, `MINI-IA-LINUX.desktop`, `ABRIR-USB.desktop`, `.config/autostart/titan-reparar.desktop`, and `/home/liveuser/reparar` (`e2fsck -fn`: 0 errors).
  - **Clean Root & 1-Click Auto-Repair (`REPARAR.sh` v4.0):** Consolidated 17 root files into `/kit/{bin,ai_asistente,drivers_red_offline,manuales}` leaving only `REPARAR.sh`, `LEEME_PRIMERO.txt`, and `autorun0` at root; implemented automatic internal disk/OS discovery (`ext4`/`btrfs`/`xfs`/`LUKS`/`LVM`/`RAID`/`NTFS` + `fstab`-aware `/efi` mount, `fsck`, 96%+ full-disk emergency cache relief, pacman/dpkg unlock, UKI `pacman -Qo` + `50-dracut-uki.install` + `objcopy` rebuild, and GRUB multi-distro support); synced fresh `2026-12-14` backup + SHA-256 + `~/optimizacion/backup-usb-espejo`.

---

## 2026-12-18 — Kernel 7.3.9 / Mesa 26.3.2 / XWayland 26.1 Stack Upgrade, Matrix 2040 Desktop & 1080p Visual Sharpness Tuning

### 1. Post-Upgrade Clean Boot & Stack Verification (`14:28 -03`)
- Full system upgrade + clean reboot into **`linux 7.3.9-arch1-1`** (`DRM 3.64`, LTS fallback **`6.18.68-2-lts`**), **`Mesa 26.3.2-arch1.1`** (`radeonsi`/`phoenix2`/`ACO`), **`kwin 6.8.4-2`**, **`xorg-xwayland 26.1.0-1`** (major jump from `24.1.15-1`), **`vulkan-icd-loader 1.4.370.0-1`**, **`ffmpeg 2:9.1-4`**, **`libplacebo 7.387.0-2`**, **`firefox 162.0.1-2`**, **`chromium 159.0.8154.112-1`**, and **`scx_lavd 1.1.5`**.
- Verified `0` failed systemd units (system and user), native Wayland `1:1` (`Scale: 1`) at `1920x1080 @ 74.99 Hz` on `HDMI-A-1` (`ViewSonic VX2457`), and full Radeon 740M VA-API hardware decode profiles (`H.264`, `HEVC Main/Main10`, `VP9 Profile 0/2`, `AV1 Profile 0`, `JPEG`).
- Applied **Matrix 2040 / Proyecto Humano Trinity** visual stack (`org.matrix2040.volumetric` wallpaper, `Round-Corners` squircle outline + `better_blur_dx` targeted to IDE/terminal/apps, `Matrix2040` Plasma/KDE/GTK theme, automated daily snapshots via `titan-pkg-snapshot`).

### 2. Visual Sharpness, Color Pipeline, Typography & Video Tuning
Atomic pre-change backups archived in `~/.config/visual-upgrade-backup-2026-12-18/`.
- **KWin Display Pipeline (`kscreen-doctor` → `~/.config/kwinoutputconfig.json`):** Switched `HDMI-A-1` to **`rgbRange: Full` (0–255)** while keeping `colorPowerTradeoff: PreferEfficiency` (`Color resolution: automatic (10)` — avoiding 2 HDMI 1.4 `170 MHz` `Atomic commit failed: Invalid argument` errors seen under 16-bit `PreferAccuracy`), preserving `1920x1080@74.99Hz`, `Scale: 1`, and `sRGB` Direct Scanout.
- **Matrix 2040 Volumetric Wallpaper & KWin Return-to-Desktop Fix (`~/.local/share/plasma/wallpapers/org.matrix2040.volumetric/`, `~/.config/kwinrc`):**
  - Integrated `org.kde.kwindowsystem` (`KWindowSystem.showingDesktop`), bound `TaskManager.VirtualDesktopInfo` + `ActivityInfo`, and wired all `TasksModel` lifecycle signals (`rowsInserted`, `rowsRemoved`, `modelReset`, `activeTaskChanged`) with `Qt.callLater` so *Peek at Desktop* (`Meta+D`) and window minimize/close resume the 3D shader in **`0 ms`**.
  - Kept `PauseOnMaximized=true` + `PauseOnFullscreen=true`, reducing idle load behind maximized windows from **`48–58%` GPU / `27%` combined CPU** (`plasmashell` + `kwin_wayland`) down to **`14–16%` GPU / `<1%` shell+compositor CPU**; shortened `kwin6_effect_tv_glitch` close duration (`1200 ms` → `320 ms`) and wallpaper speed ramp (`500 ms` → `160 ms`); validated with `qmllint` (`0` errors).
- **Hardware Monitor (`ViewSonic VX2457` via DDC/CI):** Confirmed optimal neutral hardware defaults (`Contrast: 70`, `Color: 6500 K`, `Sharpness: 50`) and calibrated `Brightness` from `100` → **`78/100`** (`ddcutil setvcp 10 78`) for deeper black levels and dark-theme micro-contrast.
- **Typography (`FreeType` + `Fontconfig`):**
  - Added `~/.config/environment.d/20-visual-sharpness.conf` setting `FREETYPE_PROPERTIES="cff:no-stem-darkening=0 autofitter:no-stem-darkening=0"` (validated via `30-systemd-environment-d-generator` and exported to live `systemctl --user`).
  - Updated `~/.config/fontconfig/fonts.conf` (`antialias=true`, `hintslight`, `rgba=rgb`, `lcddefault`, `embeddedbitmap=false`) mapping `sans-serif`/`system-ui` → **`Adwaita Sans`** (Inter v4 variable) and `monospace` → **`JetBrainsMono Nerd Font`**, verified via `fc-cache -f` and `fc-match`.
- **Firefox (`~/.config/mozilla/firefox/TiBsr3bF.Profile 1/user.js`):** Enabled `media.ffmpeg.vaapi.enabled`, `media.hardware-video-decoding.force-enabled`, `media.av1.enabled`, `widget.dmabuf.force-enabled`, `gfx.webrender.all`, `gfx.webrender.compositor.force-enabled`, `gfx.color_management.mode = 1` + `enablev4 = true`, and `gfx.text.subpixel-position.force-enabled = true`.
- **Local Video (`~/.config/mpv/mpv.conf`):** Added `dscale=mitchell`, `correct-downscaling=yes`, `linear-downscaling=yes`, `sigmoid-upscaling=yes`, and `deband=yes` (`iterations=2`, `threshold=35`, `range=16`, `grain=12`) on top of `vo=gpu-next` + `vulkan` + `vaapi`; syntax verified with `mpv v0.42.0`.

### 3. Evening Incident RCA & TITAN Suite Stabilization (`18:03 – 18:18`)
- **Kernel Oops (`8188eu/5.3.9` NULL-BSSID Crash at `17:58:26` in Boot `-1`):**
  - **Root cause:** In `ioctl_cfg80211.c` (`rtw_cfg80211_indicate_disconnect`), private disconnect reason codes are zeroed (`reason = 0`), then passed to `rtw_cfg80211_connect_result(pwdev, NULL, NULL, 0, NULL, 0, reason, GFP_ATOMIC)`. On Linux `7.3.9-arch1-1`, status `0` (`WLAN_STATUS_SUCCESS`) with `bssid == NULL` dereferences NULL inside `__cfg80211_connect_result+0x292/0x800`, killing `cfg80211_event_work` with IRQs disabled and deadlocking NetworkManager (`90s` timeout).
  - **Trigger:** Turning off `Hotspot` (`17:58:21`) let `Personal Wifi Zone` (`autoconnect=yes`, priority `0`) hijack `wlan0` (`17:58:24`), while `baliza-watchdog.service` (which unconditionally reset `guard_mode=enabled` on boot) fired `nmcli connection up Hotspot` mid-association (`17:58:26`).
  - **Fixes:** Patched both `rtw_cfg80211_connect_result` calls to pass `WLAN_STATUS_UNSPECIFIED_FAILURE` in `~/.local/share/rtl8188eus` and `~/Proyectos/AirForge` (`patches/0005-cfg80211-connect-result-null-bssid-fix.patch`), compile-verified `8188eu.ko` on `7.3.9-arch1-1`, disabled `autoconnect` on `Personal Wifi Zone` / `Torales` and raised `Hotspot` priority to `50`, hardened `baliza` v1.4.0 (respects `guard_mode`, skips active/connecting profiles, `timeout 20 nmcli --wait 15`, backoff after 3 failures, `guard-on/off/status`).
- **Plasma Session `PATH` & TITAN Panel v4.1 / Beacon v2.0 / Updater v3.1 / Doctor v3.2:**
  - Persisted `~/.local/bin` and `~/.npm-global/bin` in `~/.config/environment.d/05-local-path.conf`, `~/.config/plasma-workspace/env/05-local-path.sh`, and live `systemctl --user set-environment`.
  - Stabilized `actualizar-todo` v3.1 (error-hold `on_exit` trap, `db.lck` check, `yay -Syu --combinedupgrade` with `pacman -Syu` fallback, non-blocking `titan-cachyos-sync`, `sudo env TITAN_SKIP_PACMAN_SYU=1`, user-mode `limpiar-sistema`), `mantenimiento` (explicit path), `limpiar-sistema` (skip `npm cache verify` as root), `titan-oneclick` / `titan-hardware-root` v3.3 (removed hidden silent `pacman -Syu --noconfirm` and silent orphan removal).
  - Upgraded `titan-doctor` v3.2 (summary counters, `timeout 8 checkupdates`, `--fast`, DKMS `8188eu` + NULL-BSSID patch check, boot Oops scan, NM autoconnect & `baliza-watchdog` checks), `blindaje-seguridad` (safe orphan UKI pruning), and `reparar-linux` (stage `[6/8]` patches & rebuilds `8188eu/5.3.9` DKMS for all installed kernels, enforces NM profiles, adds local AppArmor overrides for `curl` and `dnsmasq`).
  - Upgraded `compartir_internet.py` v2.0 (async `QThread` status/toggle, Matrix 2040 theme, unclipped `640x780` layout, clickable Watchdog toggle, driver patch indicator) and `centro_de_control.py` v4.1 (async `DoctorDialog` & `LogViewerDialog` with boot `-1` view, `run_in_terminal` wrapper, `Reparar Linux` button, replaced dead `GUIA_LEVANTAR_SERVIDORES.md` link with `LOGBOOK.md`, dynamic RAM header, throttled 10s async telemetry, unclipped pills, clean `closeEvent`).
- **Pending single root step for user:** run `sudo ~/.local/bin/reparar-linux` (rebuilds patched `8188eu/5.3.9` DKMS, removes orphan `7.3.8-arch1-1.efi` UKI, reloads `curl`/`dnsmasq` AppArmor overrides).

---

## 2026-12-19 — Daily 04:00 ART GitHub Auto-Push (Cloud + Local Failsafe + Zero-Conflict Sync)

### Root Causes Found
1. The previous centralized workflow (`ExeDevCentral/daily-log`) was deleted on `2026-12-14` during repo cleanup (backed up in `~/Proyectos/_backups/github-clean-2026-12-14/daily-log.bundle`), and 8 of the 9 repos it targeted were archived (read-only).
2. A single GitHub Actions `schedule` cron occasionally skipped/delayed (visible on `2026-12-07` and `2026-12-09`).
3. `~/.local/bin/titan-git-autopush` only pushed pre-existing commits / dirty WIP in `AUTOCOMMIT_REPOS` without pulling remote updates, causing repeated `CONFLICT` blocks (`2026-12-09`–`2026-12-13`) whenever the cloud pushed to `linux-escritorio-bitacora`.

### Architecture Deployed
- **Primary Cloud Engine (`.github/workflows/daily-readme-sync.yml` in 5 active, public, non-Vercel repos):**
  - `linux-escritorio-bitacora` (`04:03` & `08:03 ART`, visible stamp), `ExeDevCentral` (`04:07` & `08:07 ART`, HTML comment stamp), `AirForge` (`04:11` & `08:11 ART`, visible), `portalNoticias` (`04:15` & `08:15 ART`, visible), `RosarioEntiempoReal` (`04:19` & `08:19 ART`, visible).
  - Uses built-in `GITHUB_TOKEN` (`permissions: contents: write`), `[skip ci]`, verified primary email `exemetal@hotmail.com`, and daily idempotency in `America/Argentina/Buenos_Aires`.
  - Fixed `sed` alternation delimiter clash (`|` → `#`) caught during the initial live run on `linux-escritorio-bitacora`.
- **Local Failsafe (`~/.local/bin/titan-daily-readme` v1.0 + `titan-daily-readme.timer` at `04:30 ART`, `Persistent=true`):**
  - Checks `origin/<branch>:README.md` for today's date; fast-forwards clean local repos when already updated, pushes a local fallback if the cloud missed today (or runs `gh workflow run` if local WIP is dirty, keeping `AirForge` WIP untouched).
- **Zero-Conflict Sync (`~/.local/bin/titan-git-autopush` v1.1):**
  - Added `SYNC_PULL_REPOS` fast-forward for clean repos and safe clean `git pull --rebase` before pushing (aborting on real conflicts).

### Verification
- `5/5` live `workflow_dispatch` runs completed with `conclusion: success`, zero bot-triggered extra CI runs/failures.
- `2026-12-19` GitHub contribution calendar increased `0` → `15`.
- `titan-daily-readme` confirmed `checked=5 already_ok=5 pushed=0 dispatched=0 synced=1 errors=0`; `titan-daily-readme.timer` armed for `Sun 2026-12-20 04:30:10 -03`; `titan-git-autopush --dry-run` finished with `blocked=0 errors=0`.
- `AirForge` local WIP (`ioctl_cfg80211.c`, `patches/0005-cfg80211-connect-result-null-bssid-fix.patch`) preserved untouched.

---

## 2026-12-23 — Hardening, Fluidity & TITAN Sync

### Security & System
- **Upgrades:** `pacman -Syu` (`Mesa 26.3.3-1`, `power-profiles-daemon 0.30-2`, `base`, AUR) on kernel `7.3.9-arch1-1` (`6.18.70-1-lts` fallback).
- **LPE hardening:** `/usr/local/bin/{titan-blindaje-root.sh,optimizar-todo-hardware.sh}` locked to `root:root 755`; removed user-writable `$HOME`/`/tmp` execution and silent self-overwrite; logs routed via `mktemp /run/...` → `/var/log/titan-blindaje-last.log`.
- **Input & sandbox:** Removed `exeq` from `autologin` and `input`; scoped `70-titan-uinput.rules` `uaccess` ACL to `/dev/uinput` + Logitech G203 (`046d:c092`) only (keyboards locked to `root:input 0660`); restored Firefox RDD sandbox (removed `MOZ_DISABLE_RDD_SANDBOX`).
- **Services & network:** Enabled `docker.socket` on-demand (`docker.service`/`containerd.service`/`lactd.service` disabled); removed static `docker-forwarding.xml` and orphan `br-adf4fab8589c` in `firewalld`; blocked `kdeconnectd` (autostart + D-Bus `/usr/bin/false`, closing `1716` and `5353/udp`).
- **Kernel & perms:** Enabled `kernel.split_lock_mitigate=1`, `vm.compaction_proactiveness=20`, native `usbhid` polling (`0`), `0755` on drop-in dirs, and reordered `95-pipewire-realtime.conf` (`@gamemode` before `@audio`).

### Audio, Wi-Fi & Scheduling
- **Scheduler & Ananicy:** Switched `scx_loader` (`scx_lavd`) to `Auto`; capped `ananicy-cpp` at `MemoryHigh=48M` / `MemoryMax=128M` with `99-titan-antigravity.rules`.
- **Audio & input:** Applied WirePlumber `S32LE 48kHz` (`512x4`, `headroom=256`, `pause-on-idle=true`); moved `titan-mouse-debounce.service` to `graphical-session.target` to avoid boot `uaccess` race.
- **Wi-Fi `8188eu/5.3.9`:** Patched NULL-BSSID `cfg80211_connect_result` crash (`WLAN_STATUS_UNSPECIFIED_FAILURE`) and rebuilt DKMS for `7.3.9-arch1-1` and `6.18.70-1-lts`.

### TITAN Gaming/Work Sync
- **Alt-Tab GPU fix:** Set `engine_no_focus_sleep=50` and `fps_max_ui=75` in `titan-game-run`, `autoexec.cfg`, and `machine_convars.vcfg` so unfocused Dota 2 yields the 4-CU Radeon 740M while keeping `150 FPS` in-game; fixed `r_low_latency=0` + `chmod 0644` in `optimizar-dota2`.
- **Panel & HUD sync:** Added PID-verified `titan-game-active` marker (`AUTO:<GAME>`) and live `SCX:<MODE>` badge in `centro_de_control.py` and `matrix-hud-probe`; guarded `docker ps` in `matrix-hud-probe` so it never wakes `docker.socket`.

### Verification
- `sudo ~/.local/bin/reparar-linux` completed cleanly; `titan-doctor --fast`: **`32 OK · 0 warnings · 0 failures`**.
- `0` failed systemd units (system/user), `kdeconnectd` stopped, `docker.service` inactive (`docker.socket` active), `~/.cache/yay` trimmed `2084 MiB → 11 MiB`.

### In-Game Mouse & Keyboard Input Latency Fix (19:30)
- **Root causes identified live:**
  1. `kwinrc` had `XwaylandEavesdrops=All` + `XwaylandEavesdropsMouse=true` (re-enforced by `matrixctl`), saturating `Xwayland` `Send-Q` to `1,049,088 B` on `steam` (`nice +16`) and growing to `23,040 B` on `gameoverlayui` (`nice +16`).
  2. `titan-mouse-debounce` ran at `nice 0` (`109.8 s` wait vs `66.9 s` run in `schedstat`), logged synchronously to `stderr`/journald per bridged bounce, and swallowed genuine rapid `BTN_RIGHT` clicks (`135/157` journald entries were `41–70 ms` moving gaps with `0` bounces `<=10 ms`; `left_drag_ms=120` caused sticky drags).
  3. `kcminputrc` keyboard repeat (`RepeatDelay=200`, `RepeatRate=45`) triggered unintended triple repeats and 45 Hz XWayland key bursts.
  4. `scx_lavd` in `Auto` mode compacted threads during gameplay (`Xwayland` `301.8 s` wait), while `ananicy-cpp` assigned `steam`/`gameoverlayui` to `Launcher` (`nice +16`, `ioclass idle`).
  5. Physical USB contention: `Sino Wealth USB Keyboard` (`258a:013b`) shares Bus 008 (`xhci-pci-prom21`) with the `8188eu` Wi-Fi Hotspot dongle.
- **Changes applied:**
  - Set `XwaylandEavesdrops=None`, `XwaylandEavesdropsMouse=false`, `XwaylandEisNoPrompt=false` in `~/.config/kwinrc` and `/home/exeq/Proyectos/matrix-os/bin/matrixctl`, plus `RepeatDelay=350` / `RepeatRate=30` in `~/.config/kcminputrc` (`qdbus6 org.kde.KWin /KWin reconfigure`).
  - Upgraded `titan-mouse-debounce` with `Nice=-15`, `IOSchedulingClass=best-effort`/`0`, `verbose=false` (zero hot-path I/O), `0 ms` `BTN_RIGHT`/`middle_drag_ms`, refined desktop windows (`left=30/110ms`, `drag_hold=180ms`, `drag_dist=24`), automatic `GAMING` profile (`left=20/20ms`, `right=0/0ms`) triggered by `titan-game-active` or `modo-gamer`, and unit Test 5 in `--selftest`.
  - Wired `titan-game-run` and `modo-gamer` to reload `titan-mouse-debounce.service` immediately and switch `scxctl -m gaming/auto` when `/etc/polkit-1/rules.d/50-titan-scx-loader.rules` is installed.
  - Updated `~/.local/bin/blindaje-seguridad` with `/etc/ananicy.d/99-titan-gaming-input.rules` (`titan-mouse-deb` `nice -15`, `gameoverlayui` `nice 0`, `steam` `nice 5`, `ioclass best-effort`) and `/etc/polkit-1/rules.d/50-titan-scx-loader.rules` for passwordless local `wheel` scheduler mode switching.
  - Applied via `reparar-linux` (`pkexec`, exit 0, `0` failed units); verified effective rules in `ananicy-cpp dump rules`, live `titan-mouse-deb` at `NI -15`, and passwordless `scxctl switch -m gaming` / `auto`.

---

## 2026-12-24 — Boot Incident RCA & Hardening, Rescue USB Option 1 Fix, Mouse Drag-Drop Fix & Kitty → Konsole

### 1. Boot RCA & System Hardening
- **Timeline:** Boot `-1` (`7.3.9-arch1-1`) ended uncleanly on `2026-12-23 21:05:40` (`user-1000.journal` rotated). On `2026-12-24 04:21`, `[02] EndeavourOS KDE Live` ran `REPARAR.sh` Option 1 (`/etc/kernel/cmdline` + `50-dracut-uki.install`), followed by `pacman -Syu linux` inside `arch-chroot` (`04:45–04:47`), upgrading to `7.3.10-arch1-1` / `6.18.71-1-lts` and signing both UKIs. Boot `0` (`04:50:16`) verified clean (`sbctl verify` 5/5 signed, both UKIs valid `.cmdline` with `root=UUID=...`, `/var/log/boot.log` clean).
- **Bugs fixed in `blindaje-seguridad` & `reparar-linux`:**
  - `write_if_changed`: runs `chmod "$mode" "$tmp"` **before** `mv "$tmp" "$target"` so `polkitd` never sees `0600` on `50-titan-scx-loader.rules`.
  - Guarded `/sys/module/*` writes with `[ -w ... ]` to prevent `Read-only file system` errors inside chroot.
  - Guarded `systemctl enable/disable` calls with `is-enabled`/`is-active` checks to eliminate ~7 redundant systemd reloads on boot.
  - Extended `/etc/apparmor.d/local/usr.sbin.dnsmasq` overrides with `/systemd/userdb/io.systemd.DynamicUser rw,` (and fixed exact matching `grep -qxF` in `reparar-linux` for `/systemd/journal/dev-log w,`).

### 2. Rescue Pendrive (`Ventoy` / TITAN Rescue USB v4.1)
- **Root causes found on `01_SystemRescue-13.03-amd64.iso`:** `ar_source=/dev/disk/by-label/Ventoy` and `mount -L Ventoy` collide with Ventoy's device-mapper lock on `/dev/sda1`; `grubsrcd_us.cfg` also used `gfxmode=auto` and UTF-8 em-dashes; `REPARAR.sh` Option 1 ignored `run_in_chroot` exit codes, did not mask duplicate non-UKI `dracut` hooks, and did not always sync `99-matrix-cmdline.conf`.
- **Fixes applied:** Updated `ventoy/grubsrcd_us.cfg` (`gfxmode=640x480`, ASCII, removed conflicting `ar_source`/`ar_suffixes`/`ar_nowait`), added `/dev/mapper/VentoyPart` fallback in `autorun0`, updated `ventoy.json` labels (`[02] KDE Live` marked recommended), hardened `REPARAR.sh` Option 1 (masks duplicate non-UKI hooks, always syncs `*cmdline*.conf`, checks `pacman -Qk linux` with online `pacman -Syu --noconfirm linux` fallback, strictly verifies `CHROOT_RC`, `BUILT >= 1`, and `objcopy` `.cmdline` `root=`), switched backup config from `kitty` to `konsolerc` + `~/.local/share/konsole/`, synced backup + SHA-256 + `~/optimizacion/backup-usb-espejo/`.

### 3. Mouse Drag/Selection Release Fix (`titan-mouse-debounce`)
- **Evidence:** Before restart, `titan-mouse-debounce` recorded `saved=44 (drag=14 click=30 max_gap=110ms)` in only `13 min` on `Logitech G203 (046d:c092)`.
- **Fixes applied:** Updated `titan-mouse-debounce.c` + `~/.config/titan-mouse-debounce.conf` to `left=45/180ms`, `drag_hold=120ms`, `drag_min_motion_hold=40ms`, `drag_dist=10`, `game_left=25/25ms` (`BTN_RIGHT=0/0ms` untouched), and sticky-bridge flag `bridged_this_press`. Compiled cleanly (`-O2 -Wall -Wextra`), passed `6/6` `--selftest` scenarios (including `155ms` dropout, `38ms` bounce, and early text-selection dropout), restarted and verified attached to `/dev/input/event2`.

### 4. Kitty Removal → Konsole Default (`zsh` preserved)
- Uninstalled `kitty`, `kitty-shell-integration`, `kitty-terminfo`, and orphan dep `librsync` (`82.12 MiB`).
- Switched `kdeglobals`, `xdg-terminals.list`, `environment.d/10-terminal.conf`, `dconf`, `xdg-terminal-exec`, Plasma Task Manager launcher (live + `appletsrc`), `kwinrc` blur classes, `kwinrulesrc` (restored titlebar), `.desktop` launchers, `centro_de_control.py`, `matrix2040`, `mantenimiento`, `open-window.sh`, `org.matrix.hud`, `matrix-cockpit`, `matrix-deploy-hub`, `matrixctl`, and shell configs (`matrix-core.sh`, `matrix-fx.sh`, `.zshrc`) to **Konsole**; removed `~/.config/kitty` and generated kitty files.
- Verified `titan-doctor --fast`: **`32 OK · 0 avisos · 0 fallos`**, `0` failed systemd units (system and user).

### 5. Mouse Sticky-Release Regression Fix (`v3`) & Senior Arch Linux Audit Remediation
- **Root cause of ~1 s sticky `BTN_LEFT` release:** `bridged_this_press` promoted any single bounced click into `left_drag_ms=180` and repeatedly reset `release_deadline_ns` on chatter/rapid clicks (previous daemon logged `saved=51, drag=21, click=30, max_gap=132ms`).
- **Fix (`titan-mouse-debounce` v3):** Removed `bridged_this_press`; implemented bounded anti-chatter recovery (`repress_confirm_ms=35`, `repress_confirm_dist=10`, `max_click_chain_ms=55`, `max_drag_chain_ms=130`) with `left=32/95ms`, `drag_hold=180ms`, `drag_dist=25`, `game_left=22/22ms`. Compiled with `-O2 -Wall -Wextra -Werror`, passed `8/8` `--selftest` scenarios (incl. anti-chain and post-bounce double-click), restarted live on `/dev/input/event2`.
- **Full Arch Linux Audit Fixes (single `pkexec` root batch + user fixes):**
  - **Boot chain:** Disabled `clamav-freshclam.service` (running without `clamd`) and `NetworkManager-wait-online.service` (`+5.125s` delay); removed `network-online.target` dependency from `blindaje-seguridad.service` and `clamav-freshclam.service` auto-enable from `blindaje-seguridad`.
  - **Kernel, stability & memory:** Set `kernel.sysrq=176` (`Alt+SysRq+REISUB` recovery), `kernel.split_lock_mitigate=0`, `net.core.{r,w}mem_default=262144`, sanitized `tcp_{r,w}mem` autotune defaults; removed unused `/etc/modprobe.d/amdgpu.conf` (`ppfeaturemask=0xffffffff`, verified not embedded in UKIs); removed redundant `512 MiB` `/swapfile` (backup `/etc/fstab.pre-audit.bak`, leaving `13.5G zram0` prio `100`); updated `/etc/default/earlyoom` to protect `kwin_wayland|plasmashell|pipewire|wireplumber|titan-mouse-deb`.
  - **Audio (`PipeWire` / `WirePlumber`):** Removed conflicting orphan `/etc/pipewire/` overrides (`min-quantum=32`, `resample=10`); removed fixed `api.alsa.period-size`/`period-num` and raised `api.alsa.headroom=1024` in `~/.config/wireplumber/wireplumber.conf.d/50-alsa-hi-res-low-latency.conf`; restarted audio stack + EasyEffects cleanly (`0` `out of buffers` errors).
  - **Plasma, D-Bus, Input & AppArmor:** Uninstalled `kdeconnect` + exclusive deps (`kpeople`, `libfakekey`, `qt6-connectivity`, `10.15 MiB`), removed broken `Exec=/usr/bin/false` D-Bus stub, autostart entry, and `appletsrc` entries (eliminating 8 login unit failures); lowered `kwin6_effect_tv_glitch` `Duration=1200 -> 320`; removed corrupted escaped `[Libinput\x5d...]` block from `~/.config/kcminputrc`; applied and verified `/systemd/journal/dev-log w,` in `/etc/apparmor.d/local/usr.sbin.dnsmasq`.
- **Verification:** `titan-doctor --fast`: **`32 OK · 0 avisos · 0 fallos`**, `0` failed units (system & user), live sysctls/swap/services verified.

### 6. Focused Remediation: Docker Native, USB Power & Plasma 6 ABI Guard
- **Docker (Desktop → Native):** Uninstalled `docker-desktop 4.103.0-1` (`-1913.63 MiB`, source of `6,759` journal lines in Boot `-1` and hijacked `desktop-linux` context); installed official `extra/docker-compose 5.8.1-1` and `extra/docker-buildx 0.39.1-1` (`+94.52 MiB`); cleaned `~/.docker/{desktop,desktop-build,cli-plugins,daemon.json}` and `docker-desktop.service.d`, reset `~/.docker/config.json` to `{"auths": {}}`. Verified `docker context show` (`default`), `docker compose version`, `docker buildx version`, `docker ps` without `sudo`, and `docker.socket=enabled` / `docker.service=disabled` / `containerd.service=disabled`.
- **USB (`8188eu` low-latency & topology):** Added `0bda:{8179,0179,f179}` (`power/control="on"`, `power/autosuspend="-1"`) to `/etc/udev/rules.d/65-usb-peripherals-lowlatency.rules` via `blindaje-seguridad`; verified live `/sys/bus/usb/devices/8-9` at `ctrl=on auto=-1` alongside mouse `3-1`, keyboard `8-5`, and webcam `1-2`. Documented physical port guidance (keep G203 isolated on `Bus 003 / 0e:00.4`; move keyboard to rear USB 3.2 CPU ports `0f:00.3`/`0f:00.4`).
- **Plasma 6 / KWin:** Uninstalled unused AUR C++ plugin `klassy-bin`; removed orphaned `kdeconnect` applet block from `plasma-org.kde.plasma.desktop-appletsrc`; disabled `Module-bluedevil` (`autoload=false`) in `~/.config/kded6rc` (no Bluetooth hardware on A620M H); installed `/usr/local/bin/titan-kwin-abi-check.sh` + `/etc/pacman.d/hooks/98-kwin-abi-guard.hook` (verified `kwin 6.8.4-3 (6.8)`, `0` broken `.so` plugins).
- **Verification:** `titan-doctor --fast`: **`32 OK · 0 avisos · 0 fallos`**, `0` failed units (system & user), `NVMe libre: 205G`, `pacman -Dk` clean.
- **Resultado percibido y nota filosófica:** El sistema se siente notablemente más fluido y rápido, y el mouse viejo recuperó su utilidad práctica a pesar de su desgaste físico. Lección de la jornada: un buen sistema no se logra sumando parches ni capas encima de síntomas, sino quitando ruido, entendiendo la causa raíz y respetando los límites físicos del hardware; menos magia, más ingeniería.

---

## 2026-12-25 — Mouse Hold-and-Select Dropout Fix (`titan-mouse-debounce v4.0`)

- **Evidence (`SIGUSR1` telemetry):** In 11 min after boot (`09:04:10` → `09:15:08`), `Logitech G203 LIGHTSYNC (046d:c092)` `BTN_LEFT` logged `saved=69 (drag=13 click=56 max_gap=66ms)` (up to `110–132ms` previously), while `BTN_RIGHT` and `BTN_MIDDLE` logged `saved=0`.
- **Root causes found in `v3.0` (`titan-mouse-debounce.c`):**
  1. Line 385 inside `if (is_release_chatter)` forced `delay_ms = b->click_ms` (`32ms`) unconditionally even when `b->was_drag == true`, collapsing the drag deadline mid-selection on multi-bounce dropouts (`UP` → `<35ms` graze `DOWN..UP` → `40–130ms` dropout).
  2. `left_drag_ms=95` fell short of observed `110–132ms` mid-drag dropouts.
  3. Strict drag classification (`drag_hold_ms=180`, `drag_min_motion_hold_ms=65`, `drag_dist=25`) and no promotion for `<28ms` initial-press actuation dropouts dropped short/slow text selections.
- **Fixes applied (`v4.0`):**
  - Updated `debouncer_on_event()` to compute sticky `is_drag` / `b->was_drag` before `if (is_release_chatter)`, use `b->was_drag ? b->drag_ms : b->click_ms` in recovery, promote `<28ms` initial-press dropouts to drag on continued cursor motion (`>= drag_dist`) outside gaming mode, and clear `b->was_drag` on release (`EV_KEY 0`).
  - Calibrated desktop defaults & `~/.config/titan-mouse-debounce.conf` to `left=42/160ms`, `drag_hold=115ms`, `drag_min_motion_hold=48ms`, `drag_dist=10`, `repress_confirm=28ms/8`, `max_click_chain=65ms`, `max_drag_chain=220ms` (`BTN_RIGHT=0/0ms` and gaming profile unchanged).
  - Added `--selftest` Tests 9 (multi-bounce `>100ms` mid-drag dropout) and 10 (`<28ms` actuation bounce promotion); updated Test 8 to use `cfg.max_click_chain_ms`.
- **Verification:** Compiled cleanly (`gcc -O2 -Wall -Wextra -Werror`), passed `10/10` `--selftest`, installed atomically, restarted `titan-mouse-debounce.service` (`active`, PID `24619`, attached to `/dev/input/event2` with `left=42/160ms cap=65/220ms drag_hold=115ms drag_dist=10`).

---

## 2026-12-26 — 261-Pkg Upgrade, Cgroup Isolation & UKI `objcopy` Boot Brick RCA

- **Upgrade & resource isolation (`08:12`):** Upgraded 261 pkgs (~3 GiB) to `linux 7.3.11-arch1-2`, `linux-lts 6.18.71-2`, and `systemd 263-1`. Fixed post-upgrade `systemd-userdbd` `start-limit-hit`, regenerated live `depmod -a` after `kernel-install remove` wiped `modules.dep*`, and fixed `LoaderEntries` EFI-var false-positive orphan UKI warnings in `actualizar-todo`/`titan-doctor`. Enabled `MGLRU` (`lru_gen/enabled=0x0007`, `min_ttl_ms=1000`), tuned `titan-recursos` cgroup limits (`app-firefox` RSS `5.62 GB → 4.28 GB`, `CPUWeight=15`, `MemoryHigh=4G`), set `baloofilerc` to basic indexing, and paused shader wallpapers on `titan-game-active`.
- **Critical boot brick RCA (`08:30 → 11:47`):**
  - `reparar-linux` ran `objcopy --dump-section .cmdline="$tmp" "$uki"` **without an `OUTFILE`**. GNU `objcopy` with a single file rewrites `INFILE` in-place, stripping the `sbctl` Authenticode `WIN_CERTIFICATE` trailer while leaving PE32+ `OptionalHeader.DataDirectory[4]` (`Security Directory`) pointing **past `EOF`**.
  - AMI Aptio V / EDK2 (`PeCoffLoaderGetImageInfo()`) rejects out-of-bounds `Security Directory` with `Load Error` even with Secure Boot disabled, bricking both `7.3.11-arch1-2.efi` and `6.18.71-2-lts.efi`.
  - Rescue USB (`REPARAR.sh` / `RESCATE_UNIVERSAL.sh`) carried the same single-arg `objcopy` bug, re-corrupting the rebuilt UKI at `11:34` until manual regeneration at `11:47`.
- **Permanent fix & Rescue USB v4.1:** Replaced all `objcopy` UKI reads with strict `O_RDONLY` `python3` PE32+ validation (`is_valid_pe_file()` checking `Security Directory <= fsize`) across host and USB scripts; added 200 MiB offline EFI/kernel/net kit (`linux 7.3.11`, `systemd 263`, `dracut 113`, `amd-ucode`, `dkms`) to Ventoy (`42/42` SHA-256 verified); codified zero-`objcopy`-on-`/efi` rule in `lessons.md`.

---

## 2026-12-28 — systemd 263 TPM2 NvPCR Post-Initrd Failure Fix (`sys=4 → 0`)

- **Symptom:** Monday `10:00` `mantenimiento-check.timer` (`~/.local/bin/mantenimiento check`) fired `MATRIX // mantenimiento • unidades fallidas: sys=4 user=0` (`updates=0 failed=4/0 pacnew=0 huerfanos=0 disco=55% cache=13010M`) for `systemd-tpm2-setup-early.service`, `systemd-pcrproduct.service`, `systemd-pcrlogin@958.service`, and `systemd-pcrlogin@1000.service`.
- **Root cause:** After `systemd 262.3-1 → 263-1` (`2026-12-26 08:12`), booting UKIs via `systemd-stub` with AMD fTPM 2.0 active (`tpm_crb_acpi MSFT0101:00`) sets `ConditionSecurity=measured-os`. `dracut 113_eos-1` includes `11systemd-pcrextend` (`systemd-pcrnvdone.service` + `/usr/lib/nvpcr/*.nvpcr`) but omits `73tpm2-tss` (requires `tpm2` from uninstalled `tpm2-tools`), leaving NvPCRs uninitialized outside the initrd. In `systemd 263`, `--graceful` no longer ignores uninitialized NvPCRs post-initrd (`status=1/FAILURE`: `NvPCRs can only be initialized in the initrd` and `NvPCR 'hardware'/'login' is not initialized, cannot extend it`).
- **Fix applied (zero `/efi`, `dracut`, `kernel-install`, `bootctl`, or `sbctl` writes):**
  - Masked `/etc/nvpcr/{cryptsetup,hardware,login,verity}.nvpcr -> /dev/null` (`systemd-tpm2-setup` honors `CONF_FILES_FILTER_MASKED` via `conf_files_list_nulstr(..., 0xfa)`, keeps SRK export intact, and avoids unused fTPM NVRAM wear on unencrypted `ext4` root).
  - Added `ConditionPathExists=/run/systemd/nvpcr/hardware` in `/etc/systemd/system/systemd-pcrproduct.service.d/skip-if-uninitialized.conf` and `ConditionPathExists=/run/systemd/nvpcr/login` in `/etc/systemd/system/systemd-pcrlogin@.service.d/skip-if-uninitialized.conf` (`0755`/`0644`, avoiding `UnitMasked` D-Bus errors from `systemd-logind`).
  - Ran `systemctl daemon-reload`, `systemctl reset-failed`, `/usr/lib/systemd/systemd-tpm2-setup --early=yes --graceful`, and started the three measurement units.
- **Verification:** `systemctl --failed` (`0`), `systemctl --user --failed` (`0`), `/usr/lib/systemd/systemd-tpm2-setup --early=yes --graceful` exited `0`, and `~/.local/bin/mantenimiento check` logged `updates=3 failed=0/0 pacnew=0 huerfanos=0 disco=55% cache=12991M`.

---

## 2026-12-28 — Boot Speed Optimization & `PROJECT ZION` Plymouth Removal

- **Baseline (`systemd-analyze` / `journalctl -b -o short-monotonic`):** `kernel (3.999s) + initrd (5.843s) + userspace (8.319s) = ~18.16s` to `plasmalogin`, plus `+2.28s` post-login `ksplashqml` delay.
- **Bottlenecks removed:**
  1. **Plymouth (`PROJECT ZION // MATRIX OS v3.1`):** Uninstalled `plymouth 26.134.222-3` (`-2.21 MiB`), removed `splash` from `/etc/kernel/cmdline`, `/etc/dracut.conf.d/99-matrix-cmdline.conf`, and `~/.local/bin/reparar-linux`, added `/etc/dracut.conf.d/90-no-plymouth.conf` (`omit_dracutmodules+=" plymouth "`), disabled `force_drivers+=" amdgpu "` in `/etc/dracut.conf.d/eos_amd_amdgpu.conf` (eliminating `2.911s` sequential `dracut-pre-udev` stall, `433ms` `plymouth-start`, `~100ms` `optc314_disable_crtc` `REG_WAIT` timeout, and `148ms` `plymouth-quit-wait`; `amdgpu` now loads in parallel via `udev`).
  2. **UKI pipeline dedup & rebuild:** Masked `/etc/kernel/install.d/{50-dracut,90-loaderentry}.install -> /dev/null` (leaving `50-dracut-uki.install`), backed up and rebuilt both UKIs via `kernel-install add`, signed via `sbctl`, and verified strictly read-only (`python3` PE32+ `Security Directory` + `.cmdline`):
     - `68d2576fbfae4bdf976f4dc7854d0f10-7.3.11-arch1-2.efi`: `92 MiB → 54.3 MiB` (`-37.7 MiB`, `sig=(56939008+2104<=56941112)`)
     - `68d2576fbfae4bdf976f4dc7854d0f10-6.18.71-2-lts.efi`: `88 MiB → 54.2 MiB` (`-33.8 MiB`, `sig=(56834560+2104<=56836664)`)
  3. **`NetworkManager` / `8188eu` `5.32s` stall:** Set `wifi.scan-rand-mac-address=no` in `/etc/NetworkManager/conf.d/00-mac-randomization.conf` and `~/.local/bin/blindaje-seguridad` (`/usr/local/bin/titan-blindaje-root.sh`), retaining `wifi.cloned-mac-address=stable` and `ethernet.cloned-mac-address=stable` (`wlan0` runs solely as Hotspot with permanent MAC).
  4. **Critical-chain unblocking (`0` ordering cycles):** Switched `blindaje-seguridad.service` to `Type=exec` / `Nice=5` / `RemainAfterExit=yes` (`-699ms` off `multi-user.target`) and added `/etc/systemd/system/linux-modules-cleanup.service.d/idle-boot.conf` (`Type=exec`, `IOSchedulingClass=idle`, `Nice=19`).
  5. **Post-login KDE splash:** Created `~/.config/ksplashrc` (`Engine=none`, `Theme=None`), removing the `2.28s` `ksplashqml` delay (`plasmashell` starts in `497ms`).
- **Verification:** `systemd-analyze verify` (`0` ordering cycles), `sbctl verify` (`BOOTX64.EFI`, `systemd-bootx64.efi`, and both UKIs `✓ signed`; pre-existing unused `/efi/EFI/systemd/systemd-boot-fallbackx64.efi` left untouched), `titan-doctor --fast` (`31 OK · 1 aviso ~/.cache/yay · 0 fallos`), `0` failed units (system & user).

---

## 2026-12-30 — Wired NIC (`r8169` / `enp5s0`) Forensic Audit & NetworkManager Fix

- **Layer-1 root cause:** `r8169` (Realtek RTL8168h) logged >15 consecutive carrier flaps (`Link Up/Down`), `rx_errors=2`, `align_errors=1`, and forced link downshift (`1Gbps → 100Mbps → 10Mbps/Full`) — physical Cat5e/RJ45 pair or modem LAN port degradation.
- **Software misconfigurations identified (6):**
  1. `ethernet.cloned-mac-address=stable` (`4e:3e:fa:bf:c1:50`) broke residential modem DHCP/ARP state across reboots.
  2. Duplicate NM profile (`Wired connection 1` vs `Conexión cableada 1`).
  3. Strict DoT without SNI stalled DNS on brief modem port-853 drops.
  4. `98-network-security.conf` (`rp_filter=1`, `log_martians=1`) clashed with `wlan0` Hotspot (`10.42.0.0/24`), causing `2,355+` RX drops and martian log floods.
  5. Unbounded `CAKE` (`bandwidth unlimited`) + `txqueuelen=2000` in `20-titan-wired-ultra.sh` degraded BBR pacing (`fq` + `1000` preferred).
  6. `RPS=fff` across all 12 threads on hybrid Zen 4 + Zen 4c (`Ryzen 5 8500G`) induced L3/cache bounce on a single-queue 1GbE NIC.
- **Applied live (user/NM):** Purged duplicate profile, restored permanent hardware MAC (`10:ff:e0:8c:9e:e9`), enabled Cloudflare DoT with explicit SNI (`1.1.1.1#cloudflare-dns.com`, `dns-over-tls=1`), `ipv4.dhcp-timeout=15`, `autoconnect-retries=0`. Verified `1000Mb/s Full`, `0%` loss, `0.55 ms` gateway / `8.2 ms` `1.1.1.1`. Root sysctl/dispatcher patch (`rp_filter=2`, `fq pacing`, `RPS=0`) staged in `titan-wired-repair.sh`.

---

## Weekly Engineering Retrospective (`2026-12-23 – 2026-12-30`)

### 1. System Delta Snapshot

| Metric / Subsystem | Baseline (`Dec 23`) | Current (`Dec 30`) | Delta / Outcome |
| --- | --- | --- | --- |
| **Kernels (UKI)** | `7.3.9-arch1-1` / `6.18.70-1-lts` | `7.3.11-arch1-2` / `6.18.71-2-lts` | Upgraded + `sbctl` signed |
| **Systemd / Plasma** | `systemd 262.3` / `Plasma 6.8` | `systemd 263-1` / `Plasma 6.8.4` | `0` failed units (sys & user) |
| **`initrd` boot time** | `5.843s` | `1.302s` | **`-4.541s` (`-77.7%`)** |
| **UKI binary size** | `92 MiB` / `88 MiB` | `54.3 MiB` / `54.2 MiB` | **`-71.5 MiB`** ESP reclaimed |
| **Container runtime** | `docker-desktop` (`1.91 GiB`) | Native `docker` + `compose` + `buildx` | **`-1.82 GiB`**, `0` boot noise |
| **Input stack** | `debounce v1` (`nice 0`), `kitty` | `debounce v4.0` (`10/10` tests), `konsole` | Zero drag drops, `0` XWayland stalls |
| **Rescue USB** | Ventoy `v4.0` (`objcopy` bug) | Ventoy `v4.1` (`O_RDONLY` PE + 200M kit) | `42/42` SHA-256 verified |

### 2. Hard-to-Detect Bugs (High Diagnostic Cost)
- **`objcopy --dump-section` in-place UKI corruption:** Silent PE32+ `Security Directory` EOF truncation broke UEFI firmware loading (`AMI Aptio V`) even with Secure Boot OFF; masked further because the rescue USB carried the identical bug.
- **`systemd 263` NvPCR post-initrd regression:** `dracut` shipped `11systemd-pcrextend` without `73tpm2-tss` (`tpm2-tools` absent); `--graceful` stopped ignoring uninitialized NvPCRs post-initrd, surfacing as 4 delayed unit failures on Monday timer check.
- **Compound input latency & debouncer state-machine flaws:** `XwaylandEavesdrops=All` silently filled `Xwayland` `Send-Q` to `1.04 MiB` on `nice +16` Steam processes, while `titan-mouse-debounce` v2/v3 introduced sticky releases (`bridged_this_press`) and mid-drag collapse (`is_release_chatter` forcing `click_ms`).
- **Layered Layer-1 + Layer-3 Ethernet failure:** `ethernet.cloned-mac-address=stable` + `rp_filter=1` (`2,355+` RX drops against `wlan0` Hotspot) masked underlying `r8169` physical cabling downshifts (`1G → 100M/10M`).

### 3. Fast-to-Isolate Issues (Low Diagnostic Cost)
- **`LoaderEntries` EFI var stale snapshot:** False-positive orphan UKI alerts after live kernel upgrades (fixed by auditing `/efi/EFI/Linux/` directly).
- **Live `modules.dep*` removal:** `kernel-install remove` broke `libkmod`/`lspci` mid-session (`depmod -a` recovery).
- **Boot & login splash overhead:** `plymouth` + `force_drivers+=" amdgpu "` (`2.91s` sequential `dracut-pre-udev` stall) and `ksplashqml` (`2.28s` post-login block) cleanly isolated via `systemd-analyze` / monotonic journal.
- **Bloat & dead stubs:** `docker-desktop` (`6,759` journal lines), `kdeconnect` broken `/usr/bin/false` D-Bus stub (8 login failures), `NetworkManager-wait-online` (`+5.12s`), and `clamav-freshclam` without `clamd`.

### 4. What Worked Well (Engineering Wins)
- **Subtractive optimization:** Removing Plymouth, forced `amdgpu` initrd preload, `docker-desktop`, `kdeconnect`, and duplicate `dracut` hooks delivered the largest measurable gains (`-77.7%` initrd, `-71.5 MiB` ESP, `0` failed units).
- **Formalized testing & ABI guards:** Adding `10/10` deterministic `--selftest` cases (`-Werror`) to `titan-mouse-debounce v4.0`, `O_RDONLY` PE32+ signature verification, and `98-kwin-abi-guard.hook` turned recurring breakages into automated gates.
- **Workload isolation (`MGLRU` + cgroups):** `titan-recursos` cut live Firefox RSS `5.62 GB → 4.28 GB` under concurrent gaming without OOM kills or frame pacing drops.
- **Self-contained offline rescue:** Ventoy `v4.1` now validates PE32+ read-only and carries full offline `linux`/`systemd`/`dracut`/`amd-ucode` packages.

### 5. What Went Wrong (Regressions & Anti-Patterns)
- **Destructive inspection tooling:** Running mutating `objcopy` against live `/efi` binaries caused a full dual-kernel boot outage (`Dec 26`); permanently banned in `lessons.md`.
- **Reactive micro-patching on input state machines:** Shipping `v2` and `v3` debouncer tweaks before modeling multi-bounce invariants caused user-facing regressions (1s sticky click, broken text selection).
- **Blindly applied "tuning" cargo-cults:** `RPS=fff` on hybrid Zen 4/4c cores, unbounded `CAKE` over BBR, `ethernet.cloned-mac-address=stable` on a home LAN, and strict `rp_filter=1` on a local AP host all degraded stability instead of improving it.
- **Layered cosmetic/hook cruft:** Stacking Plymouth + forced early KMS + unmasked duplicate `kernel-install` hooks silently doubled UKI size and slowed boot by >4.5s.
