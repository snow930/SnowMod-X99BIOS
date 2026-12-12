# KOENAO / PlexHD X99-EV3 (Modded BIOS)

> **Supported Motherboard**: KOENAO / PlexHD / Atermiter `ZX-99EV3 V1.51` (`$FID: A9EV3403`, 16 MB SPI Flash; verified to share the same hardware base as earlier `V1.31 (KLX99109)`)
> **Verification Status**: ⚠️ Not yet hardware-tested (full firmware structure, checksums, font, `$SPF`/NVAR defaults, and instruction-level relocation static checks passed; real-hardware power-on feedback pending)
> **Quick Entry**: [📦 Download All-in-One Flash Kit (Release Zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/X99-EV3-flash-kit.zip) · [📄 Stock Base Image Backup](bak/ZX-99EV3_V1.51.rom) ｜ [中文说明](README.md)

This modded BIOS is deeply customized from the **`ZX-99EV3 V1.51` (`$FID: A9EV3403`, Build `03/31/2023`)** stock 16 MB base image [`bak/ZX-99EV3_V1.51.rom`](bak/ZX-99EV3_V1.51.rom) archived by e5450.com, providing **Chinese–English reference-and-annotation menus, E5 v3 dynamic all-core turbo with 3-rail Core/Ring/SA independent undervolting (`A134C001` v5), transplanted native Resizable BAR, and full unlocking of hidden overclocking and memory timing menus**, while keeping stock IFD/ME, fan/thermal control, and LAN/audio drivers completely intact.

---

## ✨ What Do You Get After Flashing?

- **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; embedded `SimSun 16px` bitmap font with zero missing glyphs.
- **E5 v3 Dynamic All-Core Turbo + Core/Ring/SA 3-Rail Independent Undervolting**: Injects the `A134C001` v5 DXE driver (retaining unmodified stock `PpmInitialize`) to automatically unlock max all-core turbo and sync IFR PL1/PL2 and PCU CSR power limits (default `PL1=220W / PL2=250W`), letting you configure Core / Ring / SA undervolts (`5–110 mV`) and multipliers directly in BIOS.
- **Native Resizable BAR Out of the Box (No `ReBarState.exe` Needed)**: Transplants the hardware-verified native ReBAR `PciBus` driver linked to the single `大于 4G 地址解码` (`Above 4G Decoding`) switch; the Sweet-Spot edition enables pure UEFI and ReBAR by default.
- **Hidden Overclocking & `0x0081` Memory Timings Fully Unlocked**: Unlocks hidden submenus including OverClocking Feature, Page Policy, Memory Training, and XE Ratio Limit, and adds direct access to `Memory Timings & Voltage Override` to tune command rate and primary/secondary memory timings.
- **Precision Microcode Cleanup & Stability Tuning**: Removes `0x000306F2` microcode while retaining `MPDT` and E5 v4 support, with Package C2 limit preset and ASPM / L1 Substates disabled for high-load stability under turbo and undervolting.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Hardware Revision**: Confirm your board is **KOENAO / PlexHD / Atermiter `ZX-99EV3` (`V1.51` / `A9EV3403` base, 16 MB SPI Flash)**. This firmware is currently **⚠️ not yet hardware-tested**; ensure stable power before flashing, avoid flashing under heavy load, and keep a backup or hardware programmer ready.
> 2. **Select `[1]` Sweet-Spot Defaults or `[2]` Stock-Defaults (`_DEF`) Based on Your GPU**: The flash script interactively asks you to select a version—**for modern UEFI GOP GPUs, choose `[1]` Sweet-Spot Defaults Edition** (CSM disabled, Above 4G/ReBAR and turbo/C-State/ASPM tuning enabled by default); **for legacy / non-GOP display GPUs, choose `[2]` Stock-Defaults Edition (`EV3ZH_DEF_8M.bin` / `EV3ZH_DEF.ROM`)**, which restores CSM enabled and Above 4G/ReBAR disabled by default to prevent a black screen while keeping 100% of modded features (Chinese–English reference-and-annotation UI, turbo/undervolt, microcode cleanup, native ReBAR, and menu unlocks).
> 3. **Prefer the 8 MB BIOS-Only Flash Script**: On Windows, strongly prefer running **`FLASH_WINDOWS_EV3_BIOS_ONLY.bat`**, which overwrites only the 8 MB BIOS region and leaves stock IFD and Intel ME partitions untouched for maximum safety.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: Flash Firmware
- **Windows Recommended (8 MB BIOS Region Only)**: Extract the entire `Koenao-X99-EV3` folder to a **short ASCII-only path** (e.g., `D:\Koenao-X99-EV3`), right-click **`FLASH_WINDOWS_EV3_BIOS_ONLY.bat`** → **Run as administrator**. After selecting `[1]` or `[2]`, the script automatically backs up the current 8 MB BIOS region to **`BACKUP_BIOS_PRE_EV3.BIN`** and writes the firmware (press **`Y`** when FPT asks to continue).
- **Other Flashing Methods**: To flash the full 16 MB image, run **`FLASH_WINDOWS_EV3_FULL.bat`** (backs up `BACKUP_PRE_EV3.BIN` and flashes `EV3ZH.ROM`); under DOS, copy files to a FAT32 DOS bootable USB drive and run `X_EV3.bat` (or `X_EV3_NOBACKUP.bat` if you have already backed up).

### Step 2: Clear CMOS & Tune Undervolting / Multipliers as Needed
1. After flashing, power off and clear CMOS (or enter BIOS, press **`F3`** to load optimized defaults + **`F4`** to save and exit).
2. The overclocking master switch, native ReBAR (enabled alongside `大于 4G 地址解码` / `Above 4G Decoding`), pure UEFI, and Package C2 limit are now active by default, starting safely at **`0 mV` default undervolt**.
3. To tune undervolting or multipliers, open **`Intel 平台设置 → 超频设置`** (`Intel Platform Setup → OverClocking Feature`) and adjust per the table below:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Plain-English Description |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Enables E5 v3 dynamic all-core turbo & Core/Ring undervolting |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or cap as needed | Unlocks max all-core turbo; cap manually to lower temps under sustained full load |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `50` ~ `65` / `[-]` | Supports `5–110 mV` (`5 mV` steps); start testing from `-50 mV` |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins helps stability under heavy large-RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / `[-]` | Supports `5–110 mV` (`5 mV` steps); avoid undervolting cache too deeply |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Supports `5–110 mV` (`5 mV` steps); probes `0x80000310` before applying |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C2 状态` (`C2 state`) / `禁用` / `禁用` (default) | Prevents Vdroop freezes during sudden light-to-heavy load transitions under deep undervolting |

> [!WARNING]
> **When adjusting voltage offsets, the `偏移符号` (`Offset Prefix`) below MUST be set to `[-]` (negative undervolt)! Entering `[+]` has no effect.**

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Windows 11 Microcode Safe Bypass
- If Windows 11/10 reloads `306F2` microcode via built-in `mcupdate_GenuineIntel.dll` and disables turbo unlock, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → Run as administrator and press **`Y`** to enable the safe bypass (run again to check status or press `R` for lossless restore; **never manually delete `System32\mcupdate_GenuineIntel.dll`**).
- This build uses native `PciBus` Resizable BAR—**no need to run `ReBarState.exe`**; check GPU-Z in Windows to confirm `Resizable BAR` shows `Enabled`.

---

## ❓ FAQ & Rollback

- **Q: Black screen on boot, cannot enter OS, or older GPU shows no display?**
  - The Sweet-Spot edition disables `CSM` and enables `Above 4G Decoding` by default; some older GPUs or non-UEFI-GOP display cards cannot initialize display output in pure UEFI mode.
  - Clear CMOS first or borrow a UEFI-capable GPU to enable `CSM 兼容支持` (`CSM Support`) in BIOS; or re-flash selecting **`[2]` Stock-Defaults Edition (`EV3ZH_DEF_8M.bin` / `EV3ZH_DEF.ROM`)**.
- **Q: Why is there no separate `Re-Size BAR` toggle below "Above 4G Decoding" in BIOS, and what if GPU-Z shows `Disabled`?**
  - **This is normal, not a missing ReBAR feature**: `ZX-99EV3 V1.51` stock menus and `$SPF` do not reserve a standalone `Re-Size BAR Support` item, so under `高级 → PCI 子系统设置` (`Advanced → PCI Subsystem Settings`), **`SR-IOV 虚拟化支持` (`SR-IOV Support`) sits directly below `大于 4G 地址解码` (`Above 4G Decoding`)**.
  - This firmware binds native `Re-Size BAR` directly to the **`大于 4G 地址解码` (`Setup[0x17]`) single-switch link** (no `ReBarState.exe` required). As long as **`大于 4G 地址解码` = `启用`** (`Enabled`) and **`CSM 兼容支持` = `禁用`** (`Disabled`), GPU-Z in Windows will show `Resizable BAR: Enabled`; if a specific legacy device requires disabling ReBAR, simply set `大于 4G 地址解码` to `禁用` (`Disabled`).
- **Q: How do I roll back to my pre-flash backup or the stock factory image?**
  - **Restore pre-flash backup**: Run `fptw64.exe -f BACKUP_BIOS_PRE_EV3.BIN -bios` as Administrator in the kit directory to restore the 8 MB BIOS region (or `BACKUP_PRE_EV3.BIN` if you used the `FULL` script).
  - **Restore stock factory image**: Copy [`bak/ZX-99EV3_V1.51.rom`](bak/ZX-99EV3_V1.51.rom) to the same directory and run `fptw64.exe -f ZX-99EV3_V1.51.rom` (or flash using a CH341A / XGecu programmer).
  - **Restore stock Windows Intel microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** again as Administrator and press **`R`** for a lossless restore.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Technical Details</summary>

1. **Full Preservation of Stock Hardware Base (Including `V1.31` / `V1.51` Comparison)**
   - Comparison confirmed that earlier `V1.31 (KLX99109)` and latest `V1.51 (A9EV3403)` share the same IFD layout, Intel ME (`11.0.9.1`), `NCT5532D` Super I/O, `Azalia` audio, and `IntelSetup (0x17CA)` hardware base, while `V1.51` adds the Realtek UEFI UNDI driver (`8D59EBC8`) and updates firmware structure—so all mods are unified on the latest `V1.51` stock image [`bak/ZX-99EV3_V1.51.rom`](bak/ZX-99EV3_V1.51.rom).
   - Fully preserves stock `0x000000..0x7FFFFF` (IFD + Intel ME), `FV_NVRAM` boundary layout, onboard SMBIOS/DMI (`DAF4BF89`), boot Logo (`Logo.bmp`), `NCT5532D` SmartFan thermal control, Realtek UEFI UNDI (`8D59EBC8`), and stock audio/USB/NVMe drivers; only `FV_MAIN` (`0x890000..0xD90000`) is repacked, `0x306F2` microcode is cleaned (`FV_BB` + `FIT`), and default stores are updated.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   - Fully localized `AMITSE` (`B1DA0ADF`, 152 entries), `Setup` (`899407D7`, 471 left-pane / 111 help), and `Platform` (`ABBCE13D`, 4,080 left-pane / 862 help), preserving `[Original English Name]` references and `[本固件]` practical notes.
   - Built from scratch and embedded in `AMITSE` a **SimSun 16px 1bpp `SimpleFontPkg`** (`narrow=103`, `wide=796`, total `899` glyphs), independently verified across all firmware strings with **0 missing glyphs** and **0 machine-translation blacklist words**.
3. **Dynamic All-Core Turbo Unlock (`A134C001` v5 E5 v3 Turbo DXE Driver)**
   - Injected an exact-matched `A134C001-0001-4C34-9A00-000000000001` v5 DXE driver targeting this board's `Platform` `IntelSetup` variable layout (total length **`0x17CA`** bytes: `OverClocking Feature @0x161E`, `PL1/PL2 @0x13B5/0x13BC`, `Core Max OC Ratio @0x1640`, `Core Voltage Offset @0x1644`/`Prefix @0x1646`, `CLR Max OC Ratio @0x167B`, `CLR Voltage Offset @0x167F`/`Prefix @0x1681`, `SA Voltage Offset @0x1684`/`Prefix @0x1686`, `CLR Min Ratio @0x17A6`; unmodified stock `PpmInitialize` retained).
   - When `0x306F2` (Haswell-EP E5 v3) is detected with `MSR 0x8B == 0` and `超频功能总开关` (`OverClocking Feature`) enabled, automatically unlocks max all-core turbo, syncs IFR PL1/PL2 (`205W / 230W` fallback when `0`/disabled) to `MSR 0x610` and PCU CSR `0x0A0040E8/EC`, and dynamically applies IA / CLR / SA 3-rail independent undervolts (`5–110 mV`, `5 mV` steps; Domain 3 probed via `0x80000310` first; starts safely at `0 mV` default).
4. **Precision Microcode Cleanup & Compatibility Preservation**
   - Removed Haswell-EP `0x000306F2 rev 0x43` microcode from the `FV_BB` microcode region (`0xEC0360..0xEC8B60`) and `FIT[5]` (`0xD90050`), **completely preserving the trailing `MPDT` structure** (`0xEC8B60`) plus `0x000406F1 rev 0x0B000036` (Broadwell-EP E5 v4), `0x000406F0`, `0x000306F0`, and `0x000306F1`.
5. **Transplanted Native Resizable BAR `PciBus` Engine (Single-Switch Linked to `大于 4G 地址解码`, No `ReBarState.exe`)**
   - Transplanted the official native ReBAR `PciBus` (`3C1DE39F`) module from the hardware-verified [`Huananzhi-X99-TF-V3.0-ReBAR-Native/`](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) in this repository and performed binary offset relocation for this board's `Setup (0x4F)` / `IntelSetup (0x17CA)` layout;
   - Bound `Re-Size BAR Support` directly to **`大于 4G 地址解码` (`Setup[0x17]`)**, enabling `Above 4G Decoding` and disabling `CSM Support` by default so native Resizable BAR activates automatically at boot.
6. **Hidden Overclocking & Memory Timings Menus Fully Unlocked**
   - Unlocked hidden submenus: `OverClocking Feature`, `Page Policy`, `Memory Training`, and `XE Ratio Limit`.
   - Kept stock `Memory Map` inside `Memory Configuration` while adding direct access to **`Memory Timings & Voltage Override` (`0x0081`)** to adjust memory Command Rate (1N/2N/3N), primary timings (`tCL`/`tRCD`/`tRP`/`tRAS`), secondary timings, and DIMM voltages; synchronized all `2,113` shifted `Platform` IFR offsets (`+15` bytes) in `$SPF` (`FE612B72`).
   - **`SnowMod-EV3-V2` Fix Note**: Synced `Platform` FormSet package length at `$SPF + 0x75E54` (`206978 → 206993`, `+15`), fixed `A134C001` little-endian `DEPEX`, normalized PAD GUIDs, aligned `FV_MAIN` `17088572` to 16 bytes, and synced active NVRAM tails.
7. **Full 4-Store Default Synchronization (Including Stock Active List Tail Nodes & Stability Presets)**
   - Synchronized `FV_NVRAM StdDefaults` (including active NVRAM list tail nodes `Setup @0x80AB07` / `IntelSetup @0x810D74`), `9221315B`, `FE612B72 ($SPF)`, and `Setup`/`Platform` IFR default option flags:
     - Sweet-Spot Defaults Edition: `Above 4G Decoding = Enabled` (linked native ReBAR on), `CSM Support = Disabled`, `Storage / Video / Other PCI OpROM = UEFI`, `ACPI Sleep State = Suspend Disabled`, `OverClocking Feature = Enabled`, `Overclocking Lock = Disable`, `CPU C State = Enable`, `Package C State limit = C2 state`, `CPU C3 report = Disable`, `CPU C6 report = Disable`, `PCH DMI ASPM = Disabled`, `PCIe Root Port 1~8 L1 Substates = Disabled`, `MemTest = Disable`, `Command Timing = Auto`.
     - Stock-Defaults Edition (`EV3ZH_DEF_*`): Restores all 4 default stores to stock factory defaults (CSM enabled, Above 4G/ReBAR disabled, etc.) while keeping all modded features listed above intact.
8. **Acknowledgements**
   - Thanks to [e5450.com](https://e5450.com/socket-2011-3/plexhd-x99/) for archiving and providing stock firmware and hardware documentation for the `ZX-99EV3` series.
   - Follows the standard build conventions of [SnowMod-X99BIOS](https://github.com/snow930/SnowMod-X99BIOS) for Chinese–English reference-and-annotation localization, font embedding, turbo drivers, and native ReBAR porting.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Koenao-X99-EV3/
├─ EV3ZH_8M.bin                         # 8MB BIOS region image (preferred, preserves stock IFD/ME)
├─ EV3ZH_DEF_8M.bin                     # Stock-defaults 8MB BIOS region (legacy GPU compatibility)
├─ EV3ZH.ROM                            # 16MB full image (stock IFD/ME + modded BIOS region)
├─ EV3ZH_DEF.ROM                        # Stock-defaults 16MB full image (legacy GPU compatibility)
├─ FLASH_WINDOWS_EV3_BIOS_ONLY.bat      # Windows preferred: elevation + backup + 8MB BIOS-only flash
├─ FLASH_WINDOWS_EV3_FULL.bat           # Windows fallback: elevation + backup + full 16MB flash
├─ X_EV3.bat / X_EV3_NOBACKUP.bat       # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ bak/
   └─ ZX-99EV3_V1.51.rom                # Stock ZX-99EV3 V1.51 16MB base image (A9EV3403)
```

| File | Size | Description | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| [`bak/ZX-99EV3_V1.51.rom`](bak/ZX-99EV3_V1.51.rom) | `16,777,216` bytes (`16MB`) | Stock `ZX-99EV3 V1.51` 16MB base image backup (`A9EV3403`) | `a7030e1c38acf8245fcc83eb81bfcaa6` | `375734107e30855a40ab459a4d63aeda12cb10788d9ebc22f7767f0487a6d756` |
| `EV3ZH.ROM` | `16,777,216` bytes (`16MB`) | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `20f1b93ec532b58c96c8c742b86845c6` | `ac7b4aa9a22245a1b761b7d82d24b34a0b06e97c3599e5753f76c574926e17bd` |
| `EV3ZH_DEF.ROM` | `16,777,216` bytes (`16MB`) | Stock-defaults 16MB full image (first 8MB stock IFD/ME, keeps stock defaults, legacy GPU compatible) | `c1b6e3383c6b70cfe959b5994d478f67` | `6b968b1343757640bae5c844caff10c7c66cd43d566fea1607123edb63555dbc` |
| `EV3ZH_8M.bin` | `8,388,608` bytes (`8MB`) | Modded 8MB BIOS-only region (`0x800000..0xFFFFFF`, recommended for Windows FPT `-bios`) | `18d22cdf3714cc4e431438ea19886afa` | `d288873c719bfab6e86df71aa61ee6ef0ab06716d7e6a923807589a0da3c291c` |
| `EV3ZH_DEF_8M.bin` | `8,388,608` bytes (`8MB`) | Stock-defaults 8MB BIOS-only region (keeps stock defaults, legacy/non-GOP GPU compatible) | `2a0d695d7bf3f371f0d80c97307daef2` | `44f84451ea13d0b2831891fcd822048d5433d545c60f966b43f93ee4be9a3000` |

</details>
