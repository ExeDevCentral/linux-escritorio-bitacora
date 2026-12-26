# Lessons & Permanent Guardrails

## 2026-12-26 — `objcopy --dump-section` sin `OUTFILE` corrompe UKIs firmados con `sbctl`

- **Incidente:**
  1. `pacman -Syu` (`08:13`) construyó y firmó `7.3.11-arch1-2.efi` y `6.18.71-2-lts.efi` con `sbctl sign`, anexando el trailer Authenticode `WIN_CERTIFICATE` al final del archivo y registrando `(FileOffset, Size)` en `PE OptionalHeader DataDirectory[4]` (`Security Directory`).
  2. A las `08:30:51`, `reparar-linux` invocó `read_uki_cmdline()`, que ejecutaba `objcopy --dump-section .cmdline="$tmp" "$uki"` **sin argumento `OUTFILE`**.
  3. GNU `objcopy` con un solo archivo **reescribe `INFILE` in-place**: al reescribir un binario PE32+ firmado, descarta el trailer Authenticode (achicando el archivo al `EOF` previo) pero deja `DataDirectory[4]` (`Security Directory`) apuntando **pasado `EOF`**.
  4. Aunque Secure Boot esté deshabilitado, el firmware UEFI AMI Aptio V / EDK2 (`PeCoffLoaderGetImageInfo()`) rechaza cualquier binario PE32+ con `Security Directory` fuera de rango (`Unsupported` / `Load Error`). Como afectó tanto al kernel principal como al LTS, la PC quedó sin poder arrancar a las `11:26:53`.
  5. `REPARAR.sh` y `kit/bin/RESCATE_UNIVERSAL.sh` en el backup del pendrive de rescate repetían el mismo `objcopy --dump-section` de un solo archivo, por lo que el rescate de las `11:34` volvió a corromper la UKI recién reconstruida hasta la regeneración manual de las `11:47`.

- **Regla dura (nunca violar):**
  - **PROHIBIDO** ejecutar `objcopy` contra archivos reales en `/efi` (ni siquiera con `--dump-section` o `/dev/null`).
  - Para leer secciones `.cmdline` u otras secciones de un UKI/PE32+, abrir el archivo estrictamente en solo lectura (`O_RDONLY` vía `python3` `open(..., "rb")`) validando además que `DataDirectory[4]` (`Security Directory`) no apunte más allá de `fsize`, o usar `objdump`. Como fallback sin `python3`, pasar siempre un `OUTFILE` temporal explícito (`"$tmp_out"`) y borrarlo después.
  - **NO** ejecutar scripts privilegiados de arranque/EFI (`reparar-linux`, `blindaje-seguridad`, `kernel-install`, `dracut`, `bootctl`, `sbctl`) desde una sesión de IA salvo pedido explícito del usuario.
