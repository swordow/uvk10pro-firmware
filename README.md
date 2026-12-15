# Unofficial UV-K10 Pro Custom Firmware (`8.01.49x5.0`)

> [!IMPORTANT]
> **Unofficial Project & Non-Affiliation Notice**
> This repository distributes an **unofficial, independent community firmware binary** for the **Quansheng UV-K10 Pro (`PY32F071xB`)**, intended for technical learning, experimentation, and amateur-radio technical exchange based on stock firmware `8.01.49`.
> No vendor flashing tool is redistributed here. This project is **not affiliated with, endorsed by, or supported by Quansheng**. All trademarks and product names belong to their respective owners.

> [!CAUTION]
> **Lawful Use & Radio Regulatory Compliance**
> - Do not use this firmware for any unlawful or unauthorized radio operation.
> - You are solely responsible for complying with all applicable radio and telecommunications laws in your jurisdiction (such as PRC SRRC / MIIT regulations, FCC Part 97, EU RED, or your local radio authority).
> - Transmit only with a valid operator license and strictly within authorized frequencies, modes, bandwidths, and RF power limits.
> - Stock factory frequency/power locks, hidden Menu Page 12 gating, and `SUPER CHECK` password protections remain **completely intact and unmodified** in this release.

> [!WARNING]
> **Hardware Safety & No-Warranty Disclaimer**
> - **USE ENTIRELY AT YOUR OWN RISK.** Everything in this repository is provided **"AS IS"** without warranty of any kind. The maintainer assumes no liability for bricked devices, hardware damage, or regulatory violations.
> - Flash **only** on a **Quansheng UV-K10 Pro (`PY32F071xB`)** with a compatible bootloader (verified with Bootloader `8.01.10`). Back up your factory calibration and channel/settings memory before flashing.

---

## Release Binary & Integrity Checksums

Download [`firmware-uvk10pro-8.01.49x5.0.bin`](firmware-uvk10pro-8.01.49x5.0.bin) and verify its checksums before flashing:

| Field | Value |
| :--- | :--- |
| **File** | `firmware-uvk10pro-8.01.49x5.0.bin` |
| **Target Hardware** | Quansheng UV-K10 Pro (`PY32F071xB`) |
| **Baseline Reference** | Stock `8.01.49` |
| **Release Version** | `8.01.49x5.0` |
| **Toolchain** | Arm GNU Toolchain `13.3.Rel1` (`arm-none-eabi-gcc 13.3.1`) |
| **File Size** | `121,614` bytes (`475` flash pages) |
| **SHA-1** | `b8ccc0e7f6715e3a760dad8948c1f4cdb48fa82c` |
| **SHA-256** | `a74a2f0f6e85be77ee93bcb621e1c88574f4642798fa8e8347ba0bea7e5aeb84` |

Check on Windows (PowerShell):

```powershell
Get-FileHash firmware-uvk10pro-8.01.49x5.0.bin -Algorithm SHA256
Get-FileHash firmware-uvk10pro-8.01.49x5.0.bin -Algorithm SHA1
```

Check on Linux / macOS:

```bash
sha256sum firmware-uvk10pro-8.01.49x5.0.bin
sha1sum firmware-uvk10pro-8.01.49x5.0.bin
```

*(The previous `8.01.49x4.0` delta-patch release remains preserved under git tag [`8.01.49x4.0`](../../tree/8.01.49x4.0).)*

---

## What's New (`8.01.49` Baseline to `8.01.49x5.0`)

All changes below are usability, display, toolchain, and stability improvements relative to official `8.01.49` (stock RF limits, Menu Page 12 hidden-menu gating, `SUPER CHECK` password entry, and hardware verification remain intact):

### 1. Open-Source ARM GCC 13.3 Toolchain Migration & Stability Hardening (`8.01.49x5.0`)
- Migrated the firmware build to the open-source **Arm GNU Toolchain `13.3.Rel1` (`arm-none-eabi-gcc`)** using `newlib-nano` and `libgcc`, eliminating proprietary compiler runtime libraries (`armlib`) and `libm` while leaving `1,284` bytes of free App Flash headroom (`121,596 / 122,880` bytes; reclaiming `1,188` bytes vs. the prior ARMCC build and `1,136` bytes vs. `8.01.49x4.0`).
- Replaced all 6 legacy floating-point computations with overflow-free fixed-point integer math (including 6th-order cosine 5-tone/selcall receive-detection calibration and tone frequency tables).
- Hardened interrupt concurrency, memory bounds, and stack margins across the firmware: `volatile` ISR-shared state with DMA/USB compiler barriers, reduced DMA IRQ stack usage, Flash sector cache invalidation on partial LCD redraws, USB control endpoint bounds checks, GNSS/APRS bearing octant math and compass direction index bounds, and buffer-length guards across APRS, serial commands, Air-Copy, text editor, and Pinyin lookup paths.

### 2. Copy Memory Channel (MR) to VFO (`8.01.49x4.1`+)
- Long-pressing `V/M` in Memory (MR) mode copies the active channel's complete RX/TX parameters (RX/TX frequencies, offset direction, CTCSS/DCS tones, bandwidth, power, modulation, squelch, step alignment fallback, and AM/USB/CW tone mirror) into the matching band's VFO and switches directly to VFO mode.
- Preserves the target band's existing VFO scan frequency limits (`frequency_lower` / `frequency_upper`) rather than resetting them.
- Preserves compatibility with the stock `PTT + V/M` power-on lock toggle (boot mode 4).

### 3. Memory Channel Management (`MEM-CH` & `DEL-CH`)
- **`MEM-CH` (`02-21` & long-press `5` shortcut):**
  - Defaults to the current MR channel when opened from MR mode, and automatically selects the first empty MR slot (`0..998`, displayed as `CH-001`..`CH-999`, checking raw flash occupancy flags including restricted-band slots) when opened from VFO mode.
  - Marks unoccupied channels with a centered localized label: `CH-xxx(空)` in Chinese mode and `CH-xxx(EMPTY)` in English mode (suppressed during numeric entry and confirmation prompts).
- **`DEL-CH` (`02-22`):**
  - Defaults to the currently active occupied MR channel before falling back to the next allowed channel.
  - Uses the same centered `CH-xxx(空)` / `CH-xxx(EMPTY)` marker for empty slots.
  - Displays the occupied channel's centered ASCII name — or its 5-decimal MHz frequency fallback — on the lower display line during both browsing and the `SURE?` confirmation prompt.
  - Blocks deleting empty or `NULL` slots with an error beep.
- **Centered Menu Sublines:** Centers the lower menu value subline across the full display width (`0..127`) for `DEL-CH` channel info, GNSS coordinates (`10-02` / `10-05`), and clock date (`11-04`).

### 4. TX/RX Backlight Brightness Control (`01-22`)
- Adds menu **`01-22` (`TRX BRIGHTNESS` / `收发背光亮度`)**, adjustable from `0%` to `100%` (stored in previously reserved settings byte `0x01303F`; stock `0xFF` defaults to `100%`).
- Drives RX (green) and TX (red) indicator backlight brightness proportionally instead of a fixed `100%`.
- Provides **live green backlight preview** strictly while editing `01-22` in the submenu without key-press flashes, restoring normal/RX/standby PWM cleanly on save, exit, side-key jump, PTT, or popup preemption.

### 5. Idle Standby Dim Backlight & Synchronized Keypad Dimming (`01-23`)
- Adds menu **`01-23` (`IDLE BRIGHTNESS` / `待机背光亮度`)**, adjustable from `0%` to `100%` (stored in previously reserved settings byte `0x01303E`; stock `0xFF` defaults to `0%` / off).
- Keeps LCD and keypad lighting at a configurable low brightness after backlight timeout instead of turning completely off, with live preview while editing.
- **Synchronized keypad (`PA13`) PWM dimming:** Reuses `TIM3` `CH3` IRQ during `1%` to `99%` standby/preview dim (zero IRQ overhead at `0%`, `100%`, or active backlight) while keeping `TIM3_CH2` Blue LCD PWM intact and shutting down cleanly before power-off.
- Respects safety cutoffs: turns backlight off completely when `backlight_time == 0`, on low-battery shutdown, or on device lockout.

### 6. LCD RGB Hardware Deadzone Linearization
- Compensates for the LCD RGB driver's ~33% hardware turn-on cutoff (`825 / 2500` timer ticks) by linearly mapping logical `1%` to `100%` onto `825` to `2500` ticks (`33%` to `100%` hardware duty; `0%` stays off).
- Scales standby dim proportionally against the user's configured `01-15 / 01-16 / 01-17` R/G/B settings above the hardware floor so low-brightness standby keeps the configured color balance.
- **Upgrade note:** After updating from stock `8.01.49`, your existing `01-15 / 01-16 / 01-17` values may look brighter or cooler than before; readjust white balance once (e.g., around `78 / 55 / 25` to approximate a stock `85 / 70 / 50` balance).

### 7. Version Identification
- Updates the on-device version string and packed firmware header to `8.01.49x5.0`.

---

## Flashing Procedure & Rollback Notes

- **Flashing procedure:** Follow the **official manufacturer flashing procedure** for the Quansheng UV-K10 Pro. Official flashing software is not included in this repository.
- **Before flashing:**
  1. Confirm your radio is a **Quansheng UV-K10 Pro (`PY32F071xB`)**.
  2. Back up your radio's factory calibration and channel/settings memory.
  3. Verify `firmware-uvk10pro-8.01.49x5.0.bin` matches **SHA-1** `b8ccc0e7f6715e3a760dad8948c1f4cdb48fa82c` and **SHA-256** `a74a2f0f6e85be77ee93bcb621e1c88574f4642798fa8e8347ba0bea7e5aeb84`.
  4. Ensure a charged battery and stable cable connection; never power off mid-flash.
- **Returning to stock firmware:** Custom options `01-22` and `01-23` use previously reserved external-Flash settings bytes `0x01303E`–`0x01303F`. If reverting to stock firmware, restore your pre-flash backup or reset settings if needed.

---

## License & Third-Party Notices

- **MIT License (Original Documentation Only):** `README.md` and original release documentation authored by the maintainer are licensed under the **MIT License** (see [`LICENSE`](LICENSE)).
- **Scope Limitation:** The MIT License applies strictly to original documentation authored in this repository and does **not** apply to, relicense, or alter rights in the compiled firmware binary, stock vendor firmware components, or third-party open-source libraries.
- **Third-Party Attributions & Licenses:** See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) and [`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt).
- **Notice & Takedown:** If you are a rights holder and believe any material in this repository infringes your rights, please open an issue or contact the maintainer for prompt removal.
