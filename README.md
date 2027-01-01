```c
/* ============================================================================
 *  LINUX_DESKTOP(7)           SYSTEM LOGBOOK & FIXES           LINUX_DESKTOP(7)
 *
 *  FILE:    README.md
 *  HOST:    EndeavourOS (Arch Linux) // Kernel 7.3.11-arch1-2 (+ LTS 6.18.71-2) // x86_64
 *  ARCH:    AMD Ryzen 5 8500G (5.08 GHz) + Radeon 740M (2799 MHz, 4GB UMA) + 32GB DDR5-6000
 *  SCHED:   sched_ext scx_lavd 1.1.5 (Auto) + ananicy-cpp + /dev/ntsync
 *  AUTHOR:  Exequiel Echevarria <ExeDevCentral>
 *  LICENSE: MIT
 *
 *  DESCRIPTION:
 *    Engineering logbook, forensic root-cause analyses, hardware compatibility
 *    matrix, UKI boot architecture, 8-layer security hardening, and CachyOS-grade
 *    low-latency gaming pipeline on EndeavourOS (KDE Plasma 6 Wayland).
 * ============================================================================ */
```

```text
+------------------------------------------------------------------------------+
|  COMPATIBILITY & FIXES MATRIX  [ VERIFIED: 2026-12-30 ]                      |
+--------------------+----------------------------------+----------------------+
| SUBSYSTEM          | HARDWARE / STACK                 | STATUS & FIX         |
+--------------------+----------------------------------+----------------------+
| [01] APU / GPU     | Ryzen 5 8500G / Radeon 740M      | [OK] 2799 MHz DPM +  |
|                    | Mesa 26.3.3 RADV + VA-API AV1    |      RGB Full 10-bit |
+--------------------+----------------------------------+----------------------+
| [02] MEMORY        | 32 GiB Dual-Channel DDR5 EXPO    | [OK] 6000 MT/s       |
|                    | MCLK 3000 MHz / FCLK 2000 MHz    |      + 13.5G ZRAM    |
+--------------------+----------------------------------+----------------------+
| [03] GAMING        | Dota 2 Native (VAC) / WoW 3.3.5a | [FX] r_low_latency=0 |
|                    | scx_lavd + NTSYNC + NVMe Shaders |    no_focus_sleep=50 |
+--------------------+----------------------------------+----------------------+
| [04] USB WIFI      | Realtek 8188eu (wlan0 Hotspot)   | [FX] NULL-BSSID fix  |
|                    | + WIRELESS_REGDOM="AR"           | + blacklist rtl8xxxu |
+--------------------+----------------------------------+----------------------+
| [05] NET / DNS     | enp5s0 (r8169) + resolved        | [OK] TCP BBR + CAKE  |
|                    |                                  |  DoT + -mDNS/-LLMNR  |
+--------------------+----------------------------------+----------------------+
| [06] AUDIO         | PipeWire + WirePlumber + ALC897  | [OK] S32LE 48k+PS=0  |
+--------------------+----------------------------------+----------------------+
| [07] HARDENING     | TITAN Suite + AppArmor + earlyoom| [OK] DROP + uaccess  |
+--------------------+----------------------------------+----------------------+
| [08] BOOT / UKI    | systemd-boot + dracut UKI (x2)   | [OK] initrd 1.30s +  |
|                    | 7.3.11-arch1-2 & 6.18.71-2-lts   |      O_RDONLY PE chk |
+--------------------+----------------------------------+----------------------+
| [09] RESCUE USB    | Ventoy v4.1 "Conecto y Anda"     | [OK] 200M Offline +  |
|                    | REPARAR.sh 1-Clic + KDE Live     |      42/42 SHA-256   |
+--------------------+----------------------------------+----------------------+
| [10] VISUAL / UI   | KDE Plasma 6.8 + XWayland 26.1   | [OK] 75Hz 1:1 sRGB + |
|                    | Matrix 2040 + FreeType SD + DDC  |      VA-API + Deband |
+--------------------+----------------------------------+----------------------+
```

## /* DOCUMENTATION INDEX */

| File | Description |
| --- | --- |
| [LOGBOOK.md](LOGBOOK.md) | Complete chronological engineering timeline (`Oct 21 – Dec 30, 2026`), forensic debugging sessions, regressions, and verified fixes. |
| [UPSTREAM_BUG_REPORT_MESA_16959.md](UPSTREAM_BUG_REPORT_MESA_16959.md) | Upstream triage & ready-to-file bug reports for **Mesa GitLab `#16959`** (`VK_AMD_anti_lag` / `vk_frame_pacer` 20 FPS stall) and **Valve `Dota-2`**. |
| [SECURITY.md](SECURITY.md) | 8-layer TITAN security architecture (`sysctl`, `firewalld` DROP, DNS-over-TLS, MAC randomization, Docker isolation, AppArmor, ClamAV). |
| [INVENTORY.md](INVENTORY.md) | Verified map of `~/.local/bin/` automation scripts, user symlinks, XDG paths, and `/etc/` kernel/udev overrides. |
| [README-MATRIX2040.md](README-MATRIX2040.md) | Proyecto Humano // Trinity (Matrix 2040) visual stack, Plymouth builder, safe reboot checklist, and atomic rollback guide. |
| [snapshots/system-state.md](snapshots/system-state.md) | Automated daily package & system health snapshot (`pkglist-native.txt`, `pkglist-aur.txt`, `systemd-enabled.txt`). |
| [LICENSE](LICENSE) | MIT License. |

## /* FEATURED FORENSIC CASE STUDIES */

- **[2026-11-25 — Dota 2 Native Vulkan `120 FPS → 20 FPS` Regression (`Mesa 26.3.1` `VK_AMD_anti_lag`)](LOGBOOK.md#2026-11-25--dota-2-20-fps-regression-forensic-investigation-mesa-2631-vk_amd_anti_lag-1s-radv-shader-cache--pure-cachyos-gaming-pipeline):** Live stack sampling (`eu-stack`/`gdb`) and ELF disassembly (`objdump`) of `librendersystemvulkan.so` + `libvulkan_radeon.so` isolated a ~40 ms main-thread `clock_nanosleep` stall inside `vkAntiLagUpdateAMD` (`os_time_nanosleep_until`) triggered by `r_low_latency 1`. Resolved via read-only config guardrails in `titan-game-run v3.1`, dedicated NVMe RADV shader caching (`<1s` boot), `2799 MHz` GPU DPM unlocking, and `sRGB` Direct Scanout (`120–150 real FPS` + 100% VAC compliance).
- **[2026-11-21 — Dracut UKI Boot Lockout Recovery & `.cmdline` Guardrail](LOGBOOK.md#2026-11-21--uki-boot-lockout-recovery-log-hygiene-32-gib-nvme-cleanup-offline-docs--rescue-usb-v20):** Recovered unbootable UKI PE images lacking `root=UUID=...` when `kernel_cmdline+=` bypassed dracut's `hostonly_cmdline`, and built pre-flight `objcopy` `.cmdline` verification.
- **[2026-11-19 — Awakened PoE Trade Electron `app.asar` `ENOENT` & FUSE `SIGBUS` Fix](LOGBOOK.md#november-19--awakened-poe-trade-appasar-enoent--fuse-mount-crash-fix--system-wide-us-english-locale--keyboard-lock):** Binary-patched Electron ASAR stream error handling and eliminated `/tmp/.mount_*` AppImage FUSE volatility.

## /* SYSTEM SPECIFICATION */

```c
struct system_state {
    const char *distro;       /* "EndeavourOS (Arch Linux, BUILD_ID=2026.08.15)" */
    const char *installed_at; /* "2026-10-21 17:56 -03" */
    const char *kernel;       /* "7.3.11-arch1-2 (+ linux-lts 6.18.71-2 fallback UKI)" */
    const char *scheduler;    /* "sched_ext scx_lavd 1.1.5 (Auto) + ananicy-cpp" */
    const char *desktop;      /* "KDE Plasma 6.8.4 / Wayland + XWayland 26.1 (RGB Full + 10-bit Direct Scanout)" */
    const char *cpu_gpu;      /* "AMD Ryzen 5 8500G (5.08 GHz) / Radeon 740M (2799 MHz, Mesa 26.3.3)" */
    const char *memory;       /* "32 GiB DDR5-6000 (28 GiB OS + 4 GiB UMA VRAM) + 13.5 GiB ZRAM" */
    const char *storage;      /* "/dev/nvme0n1p2 - 467 GiB NVMe PCIe 4.0" */
};
```

## /* ACTIVE DAEMONS & SERVICES */

```text
[SYSTEMD // SYSTEM]
  * blindaje-seguridad.service   * firewalld.service        * systemd-resolved.service
  * NetworkManager.service       * scx_loader.service       * ananicy-cpp.service
  * apparmor.service             * earlyoom.service         * clamav-freshclam.service
  * docker.socket (on-demand)    * power-profiles-daemon    * fstrim.timer / paccache.timer

[SYSTEMD // USER]
  * baliza-watchdog.service      * pipewire.socket          * wireplumber.service
  * matrix-auto-backup.timer     * xdg-user-dirs.service    * titan-mouse-debounce.service
  * docker-desktop (15s stop cap)
```

## /* FIELD NOTE: MID-LEVEL DEV + LINUX + AI */

Running Arch/EndeavourOS as a mid-level developer is an honest mix of **control** and **friction**:

- **The friction:** One update can stall a game at 20 FPS, break a UKI boot entry, or pin an iGPU to 99% on Alt-Tab. Alone, jumping from app code to kernel and driver triage feels heavy — hours of stale forum threads and fear of breaking your daily machine.
- **The shift with AI:** Paired with AI, Linux stops being blind copy-paste and becomes a live workshop. You feel the real symptom and stay the operator; AI reads `journalctl`, `/proc`, and system configs beside you, turning days of low-level debugging into minutes.
- **The result:** Friction turns into literacy. Instead of fearing the OS, you gradually understand every layer you live in — kernel, scheduler, firewall, GPU, and desktop — while keeping your time for building software.

_Última revisión: 2027-01-01 09:41 ART_
