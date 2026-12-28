# System Security — TITAN Security Shield

Technical documentation of kernel hardening, network privacy, firewall rules, and access controls deployed on EndeavourOS.

- **Master script:** `~/.local/bin/blindaje-seguridad` (installed at `/usr/local/bin/titan-blindaje-root.sh`)
- **Boot persistence:** `/etc/systemd/system/blindaje-seguridad.service` (`enabled`, `Type=exec`, `Nice=5`, `RemainAfterExit=yes`, `After=firewalld.service NetworkManager.service systemd-resolved.service`)

---

## 1. Kernel & Network Hardening (`/etc/sysctl.d/98-network-security.conf`)

- **Stealth Mode (ICMP):**
  - `net.ipv4.icmp_echo_ignore_all = 1`
  - `net.ipv4.icmp_echo_ignore_broadcasts = 1`
  - `net.ipv4.icmp_ignore_bogus_error_responses = 1`
- **IPv6 Privacy Extensions (RFC 4941):**
  - `net.ipv6.conf.all.use_tempaddr = 2` and `default.use_tempaddr = 2` (rotating temporary addresses).
- **Anti-Spoofing, ARP & Anti-MITM Protection:**
  - `rp_filter = 1`, `log_martians = 1` (Reverse Path Filtering and logging of spoofed/martian packets).
  - `arp_ignore = 1`, `arp_announce = 2` (LAN ARP hardening).
  - `accept_redirects = 0`, `secure_redirects = 0`, and `send_redirects = 0` on IPv4/IPv6.
  - `accept_source_route = 0` on IPv4/IPv6.
- **TCP Hardening & Anti-Fingerprinting:**
  - `net.ipv4.tcp_timestamps = 0` (prevents uptime leakage; later tuned to `1` on Nov 16 for `TCP BBR` RTT accuracy and PAWS protection using randomized per-connection offsets).
  - `net.ipv4.tcp_syncookies = 1`, `tcp_rfc1337 = 1`, `tcp_fin_timeout = 15`, `tcp_max_syn_backlog = 4096`, `somaxconn = 4096`.
- **Kernel Memory, BPF, Process & Filesystem Protections:**
  - `net.core.bpf_jit_harden = 2`, `kernel.unprivileged_bpf_disabled = 1`.
  - `kernel.kptr_restrict = 2`, `kernel.dmesg_restrict = 1`, `fs.suid_dumpable = 0`.
  - `kernel.yama.ptrace_scope = 1`, `kernel.randomize_va_space = 2`, `kernel.sysrq = 176` (`sync`/`remount-ro`/`reboot` seguros `Alt+SysRq+REISUB`), `dev.tty.ldisc_autoload = 0`.
  - `fs.protected_hardlinks = 1`, `fs.protected_symlinks = 1`, `fs.protected_fifos = 2`, `fs.protected_regular = 2`.

---

## 2. Firewall (`firewalld`)

Verified status: `running`.

- **`public` zone (default, `enp5s0` interface):**
  - Target set to **`DROP`** (silently drops unsolicited inbound packets).
  - `ssh` and `dhcpv6-client` services permanently removed.
- **`nm-shared` zone (`wlan0` interface — Hotspot):**
  - Only `dhcp`, `dns`, and `masquerade` enabled to allow NAT traffic for the `Red-Exeq-WiFi` hotspot.
- **Docker zones:** `docker0` assigned to the `docker` zone (removed from `trusted`); static `docker-forwarding.xml` and orphan `br-adf4fab8589c` removed.
- **Idempotent boot hook:** `blindaje-seguridad.service` only invokes `firewall-cmd --reload` when permanent zone settings actually drift, preventing boot-time races against `dockerd` iptables chains.

---

## 3. MAC Address Privacy (`/etc/NetworkManager/conf.d/00-mac-randomization.conf`)

- `wifi.scan-rand-mac-address=no` (avoids 5.32s synchronous 8188eu USB eFuse stall before NetworkManager D-Bus registration; `wlan0` operates strictly as Hotspot with permanent MAC, while client connections retain `cloned-mac-address=stable`).
- `wifi.cloned-mac-address=stable` and `ethernet.cloned-mac-address=stable`.
- `Hotspot` profile (`RTL8188EUS` adapter) pinned to `permanent` MAC and `nm-shared` zone to prevent client disconnects.

---

## 4. Encrypted DNS & Local Broadcast Silencing

- **DNS-over-TLS (`/etc/systemd/resolved.conf.d/security.conf`):**
  - Primary: Cloudflare (`1.1.1.1`, `1.0.0.1`, `2606:4700:4700::1111#cloudflare-dns.com`).
  - Fallback: Quad9 (`9.9.9.9`, `149.112.112.112#dns.quad9.net`).
  - `Domains=~.` (enforces encrypted DNS globally over router DHCP), `DNSOverTLS=yes`, `DNSSEC=allow-downgrade`.
- **Local broadcast protocols disabled:**
  - `LLMNR=no` and `MulticastDNS=no` in `systemd-resolved`.
  - `avahi-daemon` stopped and disabled.
  - `kdeconnect` package cleanly uninstalled (`2026-12-24`), removing `kdeconnectd`, D-Bus stub, autostart entry, and Plasma tray applet (`1716` and `5353/udp` eliminated).

---

## 5. Docker Isolation, Coredumps & Logs

- **Docker (`/etc/docker/daemon.json`):** configured with `"ip": "127.0.0.1"` and `"live-restore": true` so published ports bind to `localhost` by default. `docker.socket` runs on-demand (`docker.service` and `containerd.service` disabled).
- **Coredumps (`/etc/systemd/coredump.conf.d/security.conf`):** `Storage=none` and `ProcessSizeMax=0` (prevents dumping sensitive process memory to disk).
- **Journald:** retention/size cap applied (`--vacuum-size=100M --vacuum-time=7d`).

---

## 6. Antivirus, Secure Boot & Directory Permissions

- **ClamAV:** installed on `2026-11-04`; `clamav-freshclam.service` disabled at boot (`2026-12-24`) since `clamd` is not running (on-demand usage via `sudo freshclam` + `clamscan`).
- **AppArmor:** active (`apparmor.service` enabled; kernel LSM stack `capability,landlock,lockdown,yama,apparmor,bpf` loaded via UKI cmdline).
- **OOM Protection:** `earlyoom.service` active (`-m 5 -s 10`, D-Bus notifications) with explicit protection for `kwin_wayland`, `plasmashell`, `pipewire`, `wireplumber`, and `titan-mouse-deb`.
- **Desktop Hardware Services Posture (`2026-11-21`):**
  - `irqbalance.service` disabled (unnecessary on single-socket AMD Ryzen 5 8500G; eliminates thermal and NVMe managed-IRQ `Permission denied` log spam).
  - `usbguard.service` disabled by default (package retained for opt-in use via `ENABLE_USBGUARD=1`, preventing silent lockout of hotplugged USB drives, phones, and ESP32/UART microcontrollers).
- **Secure Boot (`sbctl`):** installed on `2026-10-27` (UKIs automatically signed via `91-sbctl.install` when keys are enrolled).
- **Restrictive permissions (`700` / `drwx------`) verified on:**
  - `~/.seguridad/` (contains `credenciales.txt` with `600` permissions)
  - `~/.ssh/`
  - `~/.gnupg/`
  - `~/.password-store/`
- **Sensitive files hygiene (`2026-11-21`):** verified `~/Downloads/` is completely clean of exposed IDs (`dni_*`) and recovery keys (`Mozilla-Recovery-Key*` relocated to `~/.seguridad/documentos/`).
- **Automated Configuration Vault (`matrix-auto-backup.timer`, `2026-11-21`):** daily persistent `systemd --user` timer (`Nice=19`, `IOSchedulingClass=idle`) running `~/.local/bin/matrix-auto-backup` to store rolling 7-day `chmod 600` snapshots in `~/.local/share/matrix-backups/` (`chmod 700`) protecting KDE/KWin, Matrix OS, `~/.local/bin`, and `~/.gemini/config/`.

---

## 7. Input, Privilege & Sandbox Hardening (`2026-12-23`)

- **Least-privilege input:** `exeq` removed from `autologin` and `input`; `70-titan-uinput.rules` grants `uaccess` ACL only to `/dev/uinput` and Logitech G203 (`046d:c092`), keeping keyboards restricted to `root:input 0660`.
- **Root script isolation:** `/usr/local/bin/{titan-blindaje-root.sh,optimizar-todo-hardware.sh}` locked to `root:root 755`; removed `$HOME`/`/tmp` execution, fixed `/tmp` log redirects, and silent self-overwrite.
- **CPU tuning:** `kernel.split_lock_mitigate = 0` (adjusted `2026-12-24` in `99-ryzen-gaming.conf` to avoid microstutters in Wine/Proton/gaming).
- **Browser sandbox:** Firefox RDD sandbox restored (removed `MOZ_DISABLE_RDD_SANDBOX`).
