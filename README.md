# Unofficial UV-K10 Pro Firmware Patch (`8.01.49x4.0`)

> [!IMPORTANT]
> **Unofficial Project & Non-Affiliation Notice**
> This repository distributes an **unofficial, independent binary delta patch and patch script** for **Quansheng UV-K10 Pro (`PY32F071xB`)** firmware, intended for technical learning, experimentation, and amateur-radio technical exchange based on stock firmware `8.01.49`.
> No stock vendor firmware binary or vendor flashing tool is redistributed here. This project is **not affiliated with, endorsed by, or supported by Quansheng**. All trademarks and product names belong to their respective owners.

> [!CAUTION]
> **Lawful Use & Radio Regulatory Compliance**
> - Do not use this modification for any unlawful or unauthorized radio operation.
> - You are solely responsible for complying with all applicable radio and telecommunications laws in your jurisdiction (such as PRC SRRC / MIIT regulations, FCC Part 97, EU RED, or your local radio authority).
> - Transmit only with a valid operator license and strictly within authorized frequencies, modes, and RF power limits.
> - Stock factory frequency/power locks and `SUPER CHECK` protections (Menu Page 12) remain **completely intact and unmodified** in this public release.

> [!WARNING]
> **Hardware Safety & No-Warranty Disclaimer**
> - **USE ENTIRELY AT YOUR OWN RISK.** Everything in this repository is provided **"AS IS"** without warranty of any kind. The maintainer assumes no liability for bricked devices, hardware damage, or regulatory violations.
> - Apply and flash **only** on a **Quansheng UV-K10 Pro (`PY32F071xB`)**. Back up your factory calibration and channel/settings data before flashing.

---

## How to Build `firmware-uvk10pro-8.01.49x4.0.bin`

You must supply your own legitimately obtained official **UV-K10 Pro `8.01.49`** firmware `.bin` file. `apply_patch.py` uses only the Python 3 standard library (no third-party packages required) and strictly verifies both the input stock binary and the synthesized output binary before writing.

```bash
python3 apply_patch.py /path/to/K10PRO_CHI_v8.01.49_publish.bin
```

*(On Windows, use `python` or `py -3` if `python3` is not mapped.)*

Default output file: `firmware-uvk10pro-8.01.49x4.0.bin` (use `-o <path>` to customize). When synthesis succeeds, the script prints the generated file size, **SHA-1**, and **SHA-256**.

---

## Integrity Checksums

| Artifact | Size (bytes) | SHA-1 | SHA-256 |
| :--- | ---: | :--- | :--- |
| **Required Input:** Official `8.01.49` `.bin` *(not included)* | `120,830` | `df0296fa43dae6f5b8ef9bba8028a99a27656987` | `e9f1779cb1017aeba22dd5d5299c351399bb0ee409ed72e45b7bc203e30f50fd` |
| **Patch File:** `firmware-uvk10pro-8.01.49x4.0.patch` | `18,484` | `5117aeb977d5d205f602f12621e5db70291cbe7b` | `439f87e50e092f23e5f2fe6a8919c89c7bfe93a5581daad0b1c8fbb584207e34` |
| **Synthesized Output:** `firmware-uvk10pro-8.01.49x4.0.bin` | `122,750` | `e9972f967810cee4d17c796ceecead5de340157c` | `69ed148b579ecd096efe2cf697d5ba91420b564b61ee976ca7664ff8cbb267cc` |

---

## What's New (`8.01.49` Baseline to `8.01.49x4.0`)

All improvements below are usability and display enhancements relative to official `8.01.49` (stock RF limits, Page 12 hidden-menu gating, `SUPER CHECK`, and hardware verification remain untouched):

### 1. Memory Channel Management (`MEM-CH` & `DEL-CH`)
- **`MEM-CH` (`02-21` & long-press `5` shortcut):**
  - Defaults to the current MR channel when opened from MR mode, and automatically selects the first empty MR slot (`0..998`, displayed as `CH-001`..`CH-999`, checking raw flash occupancy flags including restricted-band slots) when opened from VFO mode.
  - Marks empty slots as `CH-xxx(空)` while browsing (suppressed during numeric entry and confirmation prompts).
- **`DEL-CH` (`02-22`):**
  - Defaults to the currently active occupied MR channel before falling back to the next allowed channel.
  - Marks empty slots as `CH-xxx(空)` consistently with `MEM-CH`.
  - Displays the occupied channel's ASCII name — or its 5-decimal MHz frequency fallback — on the lower display line during both browsing and the `SURE?` confirmation prompt.
  - Blocks deleting empty or `NULL` slots with an error beep.

### 2. TX/RX Backlight Brightness Control (`01-22`)
- Adds menu **`01-22` (`TRX BRIGHTNESS` / `收发背光亮度`)**, adjustable from `0%` to `100%` (stored in previously reserved settings byte `0x01303F`; stock `0xFF` defaults to `100%`).
- Drives RX (green) and TX (red) indicator backlight brightness proportionally instead of a fixed `100%`.
- Provides **live green backlight preview** strictly while editing `01-22` in the submenu without key-press flashes, restoring normal/RX/standby PWM cleanly on save, exit, side-key jump, PTT, or popup preemption.

### 3. Idle Standby Dim Backlight & Synchronized Keypad Dimming (`01-23`)
- Adds menu **`01-23` (`IDLE BRIGHTNESS` / `待机背光亮度`)**, adjustable from `0%` to `100%` (stored in previously reserved settings byte `0x01303E`; stock `0xFF` defaults to `0%` / off).
- Keeps LCD and keypad lighting at a configurable low brightness after backlight timeout instead of turning completely off, with live preview while editing.
- **Synchronized keypad (`PA13`) PWM dimming:** Reuses `TIM3` `CH3` IRQ during `1%` to `99%` standby/preview dim (zero IRQ overhead at `0%`, `100%`, or active backlight) while keeping `TIM3_CH2` Blue LCD PWM intact and shutting down cleanly before power-off.
- Respects safety cutoffs: turns backlight off completely when `backlight_time == 0`, on low-battery shutdown, or on device lockout.

### 4. LCD RGB Hardware Deadzone Linearization (`8.01.49x4.0`)
- Compensates for the LCD RGB driver's ~33% hardware turn-on cutoff (`825 / 2500` timer ticks) by linearly mapping logical `1%` to `100%` onto `825` to `2500` ticks (`33%` to `100%` hardware duty; `0%` stays off).
- Scales standby dim proportionally against the user's configured `01-15 / 01-16 / 01-17` R/G/B settings above the hardware floor so low-brightness standby keeps the configured color balance.
- **Upgrade note:** After updating from stock `8.01.49`, your existing `01-15 / 01-16 / 01-17` values may look brighter or cooler than before; readjust white balance once (e.g., around `78 / 55 / 25` to approximate a stock `85 / 70 / 50` balance).

### 5. Version Identification
- Updates the on-device version string and packed firmware header to `8.01.49x4.0`.

---

## Flashing Procedure & Rollback Notes

- **Flashing procedure:** Follow the **official manufacturer flashing procedure** for the Quansheng UV-K10 Pro. Official flashing software is not included in this repository.
- **Before flashing:**
  1. Confirm your radio is a **Quansheng UV-K10 Pro (`PY32F071xB`)**.
  2. Back up your radio's factory calibration and channel/settings memory.
  3. Confirm `apply_patch.py` reports the exact target **SHA-1** (`e9972f967810cee4d17c796ceecead5de340157c`) and **SHA-256** (`69ed148b579ecd096efe2cf697d5ba91420b564b61ee976ca7664ff8cbb267cc`).
  4. Ensure a charged battery and stable cable connection; never power off mid-flash.
- **Returning to stock firmware:** Custom options `01-22` and `01-23` use previously reserved external-Flash settings bytes `0x01303E`–`0x01303F`. If reverting to stock firmware, restore your pre-flash backup or reset settings if needed.

---

## License & Third-Party Notices

- **MIT License (Original Repository Files Only):** `README.md`, `apply_patch.py`, and original release documentation authored by the maintainer are licensed under the **MIT License** (see [`LICENSE`](LICENSE)).
- **Scope Limitation:** The MIT License applies strictly to original materials authored in this repository and does **not** grant or alter rights in stock vendor firmware or third-party components present in a user-synthesized firmware image.
- **Third-Party Attributions:** See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
- **Takedown:** If you are a rights holder and believe any material in this repository infringes your rights, please open an issue or contact the maintainer for prompt removal.
