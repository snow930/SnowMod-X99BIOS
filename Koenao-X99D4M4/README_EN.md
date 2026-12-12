# KOENAO X99D4M4 (Modded BIOS)

> **Supported Motherboard**: KOENAO X99D4M4 (`ZX-X99D4M4 V1.13` / `$FID: X99M4004`, 16 MB SPI Flash)
> **Verification Status**: ⚠️ Not yet hardware-tested (full firmware structure, checksums, font, `$SPF`/NVAR defaults, and instruction-level relocation static checks passed; real-hardware power-on feedback pending)
> **Quick Entry**: [📦 Download All-in-One Flash Kit (Release Zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip) · [📄 Stock Base Image Backup](bak/X99D4M4.ROM) ｜ [中文说明](README.md)

This modded BIOS is built from the **KOENAO X99D4M4 (`ZX-X99D4M4 V1.13`, `$FID: X99M4004`, Build `10/30/2023`)** stock 16 MB base image [`bak/X99D4M4.ROM`](bak/X99D4M4.ROM) archived by e5450.com, delivering **Chinese–English reference-and-annotation menus, E5 v3 all-core turbo with 3-rail Core/Ring/SA independent undervolting (`A134C001` v5), native Resizable BAR enabled out of the box, and full unlocking of hidden overclocking and memory timing menus**, while keeping stock IFD/ME and onboard drivers completely intact.

---

## ✨ What Do You Get After Flashing?

- **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; built-in `SimSun 16px` bitmap font with 0 missing glyphs.
- **E5 v3 All-Core Turbo + Direct Core/Ring/SA Undervolting**: Injects the `A134C001` v5 DXE driver (keeping unmodified stock `PpmInitialize`) to automatically apply BIOS-configured Core / Ring / SA 3-rail negative voltage offsets (`5–110 mV`) and min/max multipliers while syncing IFR PL1/PL2 and PCU CSR power limits—tune directly inside BIOS without repeated re-flashing.
- **Native Resizable BAR Out of the Box (No `ReBarState.exe` Needed)**: Preserves the stock `PciBus` module that already has native Resizable BAR enumeration built in; the Sweet-Spot edition enables `Above 4G` and `Re-Size BAR Support` and disables `CSM` by default.
- **Hidden Overclocking & `0x0081` Memory Timings Fully Unlocked**: Unlocks hidden submenus including OverClocking Feature, Page Policy, Memory Training, and XE Ratio Limit, and adds direct access under `Intel 平台设置 → 内存配置` (`Intel Platform Setup → Memory Configuration`) to **`内存时序与电压手动调节`** (`Memory Timings & Voltage Override`; change `DIMM 配置文件` / `DIMM Profile` from `禁用` / `Disabled` to `手动` / `Manual` to reveal Command Rate, primary/secondary timings, and DIMM voltage options).
- **Precision Microcode Cleanup & Power-State Stability Tuning**: Removes `0x000306F2` microcode while keeping `MPDT` and E5 v4 `0x406F1` support, with Package C2 limit preset and ASPM / L1 Substates / S3 Sleep disabled to reduce driver-drop risk under high-load undervolting.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Hardware Revision**: Confirm your board is **KOENAO X99D4M4 (`ZX-X99D4M4 V1.13` / `X99M4004`, 16 MB SPI Flash)**. This firmware is currently **⚠️ not yet hardware-tested**; ensure stable power before flashing, avoid flashing under heavy load, and keep a backup or hardware programmer ready.
> 2. **Select `[1]` Sweet-Spot Defaults or `[2]` Stock-Defaults (`_DEF`) Based on Your GPU**: The flash script interactively asks you to choose a version—**for modern UEFI GOP GPUs, choose `[1]` Sweet-Spot Defaults Edition** (CSM disabled, Above 4G/ReBAR and turbo/C-State/ASPM tuning enabled by default); **for legacy / non-GOP display GPUs, choose `[2]` Stock-Defaults Edition (`D4M4ZH_DEF_8M.bin` / `D4M4ZH_DEF.ROM`)**, which restores CSM enabled and Above 4G/ReBAR disabled by default to prevent a black screen while keeping 100% of modded features (Chinese–English reference-and-annotation UI, turbo/undervolt, microcode cleanup, native ReBAR, and menu unlocks).
> 3. **Prefer the 8 MB BIOS-Only Flash Script**: On Windows, strongly prefer running **`FLASH_WINDOWS_D4M4_BIOS_ONLY.bat`**, which overwrites only the 8 MB BIOS region and leaves stock IFD and Intel ME partitions untouched for maximum safety.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: Flash Firmware
- **Windows Recommended (8 MB BIOS Region Only)**: Extract the entire `Koenao-X99D4M4` folder to an **ASCII-only path** (e.g., `D:\Koenao-X99D4M4`), right-click **`FLASH_WINDOWS_D4M4_BIOS_ONLY.bat`** → **Run as administrator**. After selecting `[1]` or `[2]`, the script automatically backs up the current 8 MB BIOS region to **`BACKUP_BIOS_PRE_D4M4.BIN`** and writes the firmware (press **`Y`** when FPT prompts for confirmation).
- **Other Flashing Methods**: To flash the full 16 MB image, run **`FLASH_WINDOWS_D4M4_FULL.bat`** (backs up `BACKUP_PRE_D4M4.BIN` and flashes `D4M4ZH.ROM`); under DOS, copy files to a FAT32 DOS bootable USB drive and run `X_D4M4.bat` (or `X_D4M4_NOBACKUP.bat` if you already kept a backup).

### Step 2: Clear CMOS & Tune Undervolting / Multipliers as Needed
1. After flashing, power off and clear CMOS (or enter BIOS, press **`F3`** to load optimized defaults + **`F4`** to save and exit).
2. The overclocking master switch, native ReBAR (`Above 4G` / `Re-Size BAR`), pure UEFI, and Package C2 limit are now active by default and can be tuned directly inside BIOS as needed.
3. Open **`Intel 平台设置 → 超频设置`** (`Intel Platform Setup → OverClocking Feature`) and tune per the table below (e.g., test stability incrementally at `-20/-45/-70 mV`):

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Plain-English Description |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Enables E5 v3 dynamic all-core turbo & Core/Ring undervolting |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or cap as needed | Unlocks max all-core turbo; cap manually to lower temps under sustained full load |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `45` ~ `70` / `[-]` | Start stress testing from `-45 mV` / `-50 mV` |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins helps stability under heavy large-RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / `[-]` | Avoid undervolting cache too deeply to prevent WHEA errors |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Supports `5–110 mV` (`5 mV` steps); probes `0x80000310` before applying |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C2 状态` (`C2 state`) / `禁用` / `禁用` (default) | Prevents Vdroop freezes during sudden light-to-heavy load transitions under deep undervolting |

> [!WARNING]
> **When adjusting voltage offsets, the `偏移符号` (`Offset Prefix`) below MUST be set to `[-]` (negative undervolt)! Entering `[+]` has no effect.**

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Windows 11 Microcode Safe Bypass
- If Windows 11/10 reloads `306F2` microcode via built-in `mcupdate_GenuineIntel.dll` and disables turbo unlock, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → Run as administrator and press **`Y`** to enable the safe bypass (run again to check status or press `R` for lossless restore; **never manually delete `System32\mcupdate_GenuineIntel.dll`**).
- This build uses official native `PciBus` Resizable BAR—**no need to run `ReBarState.exe`**; check `Resizable BAR` status directly in GPU-Z after booting into Windows.

---

## ❓ FAQ & Rollback

- **Q: Cannot find memory timing options in BIOS, or only see Memory Frequency without `tCL/tRP/tRCD/tRAS`?**
  - The full menu path is: **`Intel 平台设置 → 内存配置 → 内存时序与电压手动调节`** (`Intel Platform Setup → Memory Configuration → Memory Timings & Voltage Override`, under the top-level `Intel 平台设置` tab, not under `Advanced` or `OverClocking Feature`).
  - Inside `内存时序与电压手动调节`, only `DIMM 配置文件 [禁用]` (`DIMM Profile [Disabled]`) and `内存频率 [自动]` (`Memory Frequency [Auto]`) are visible by default—change **`DIMM 配置文件` (`DIMM Profile`) from `禁用` (`Disabled`) to `手动` (`Manual`)** to reveal `内存电压` (`Memory Voltage`), `命令时序` (`Command Timing 1N/2N/3N`), and primary/secondary timings (`tCL`, `tRP`, `tRCD`, `tRAS`, etc.).
- **Q: Black screen on boot, cannot enter OS, or older GPU shows no display?**
  - The Sweet-Spot edition disables `CSM` and enables `Above 4G` / `Re-Size BAR` by default; some older GPUs or non-UEFI-GOP display cards cannot initialize display output in pure UEFI mode.
  - Clear CMOS or temporarily swap in a UEFI-capable GPU to enable `CSM 兼容支持` (`CSM Support`) in BIOS; or re-flash selecting **`[2]` Stock-Defaults Edition (`D4M4ZH_DEF_8M.bin` / `D4M4ZH_DEF.ROM`)**.
- **Q: GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Confirm you flashed the Sweet-Spot edition, then check BIOS to ensure both `大于 4G 地址解码 (Above 4G Decoding)` and `Re-Size BAR Support` are **`启用`** (`Enabled`), and `CSM 兼容支持` (`CSM Support`) is **`禁用`** (`Disabled`).
  - Also confirm your GPU and its driver support Resizable BAR, and that the OS drive boots in GPT + pure UEFI mode (this board does not require running `ReBarState.exe`).
- **Q: How do I roll back to my pre-flash backup or the stock factory image?**
  - **Restore pre-flash backup**: Run `fptw64.exe -f BACKUP_BIOS_PRE_D4M4.BIN -bios` as Administrator in the kit directory to restore the 8 MB BIOS region (or `BACKUP_PRE_D4M4.BIN` if you used the `FULL` script).
  - **Restore stock factory image**: Copy [`bak/X99D4M4.ROM`](bak/X99D4M4.ROM) to the same directory and run `fptw64.exe -f X99D4M4.ROM` (or flash using a CH341A / XGecu programmer).
  - **Restore stock Windows Intel microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** again as Administrator and press **`R`** for a lossless restore.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Technical Details</summary>

1. **Full Preservation of Stock Hardware Base**
   - Completely preserves stock `0x000000..0x7FFFFF` (IFD + Intel ME), onboard SMBIOS/DMI (`DAF4BF89`), boot Logo (`Logo.bmp`), and stock audio/LAN/USB/chipset drivers; only repacks `FV_MAIN` (`0x890000..0xD90000`), cleans microcode (`FV_BB` + `FIT`), and updates default configuration (`FV_NVRAM`).
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   - Fully localized the three interactive modules `AMITSE` (`B1DA0ADF`), `Setup` (`899407D7`), and `Platform` (`ABBCE13D`), preserving `[Original English Name]` references and `[本固件]` default-value notes.
   - Embedded in `AMITSE` a **SimSun 16px 1bpp `SimpleFontPkg`** extracted from this repository's font pool (`narrow=95`, `wide=791`), covering all `886` unique display characters with **0 missing glyphs**.
3. **Dynamic All-Core Turbo Unlock (`A134C001` v5 E5 v3 Turbo DXE Driver)**
   - Relocated and injected the `A134C001-0001-4C34-9A00-000000000001` v5 DXE driver targeting this board's `Platform` `IntelSetup` variable layout (total length **`0x17CA`** bytes: `OverClocking Feature @0x161E`, `PL1/PL2 @0x13B5/0x13BC`, `Core Max OC Ratio @0x1640`, `Core Voltage Offset @0x1644`/`Prefix @0x1646`, `CLR Max OC Ratio @0x167B`, `CLR Voltage Offset @0x167F`/`Prefix @0x1681`, `SA Voltage Offset @0x1684`/`Prefix @0x1686`, `CLR Min Ratio @0x17A6`; unmodified stock `PpmInitialize` retained).
   - When `0x306F2` (Haswell-EP E5 v3) is detected and `OverClocking Feature` is enabled, automatically applies BIOS-configured IA / CLR / SA 3-rail undervolts (`5–110 mV`; Domain 3 probed via `0x80000310` first), IFR PL1/PL2 + PCU CSR `0x0A0040E8/EC` power limits, and min/max multiplier limits—directly modifiable in BIOS without re-flashing.
4. **Microcode Cleanup & Compatibility Preservation**
   - Removed Haswell-EP `0x000306F2 rev 0x00000043` microcode from the `FV_BB` microcode region (`17088572`, `0xEC0320..0xEC8B20`) and `FIT[5]` (`0xD90050`) (completely preserving trailing `MPDT` structure), allowing E5 v3 dynamic turbo to take effect directly.
   - Preserved `0x000406F1 rev 0x0B000036` (Broadwell-EP E5 v4 normal support), `0x000406F0`, `0x000306F0`, and `0x000306F1`.
5. **Native Resizable BAR Out of the Box (No ReBarState Needed)**
   - Stock `PciBus` (`3C1DE39F`) on this board natively includes PCIe Extended Cap `0x15` (Resizable BAR) enumeration logic, directly bound to `Setup[0x001D]` (`Above 4G Decoding`) and `Setup[0x001E]` (`Re-Size BAR Support`).
   - Keeps stock native `PciBus` untouched with no third-party replacement, no `ReBarDxe` injection, and **no `ReBarState.exe` required**, enabling `Above 4G Decoding` and `Re-Size BAR Support` and disabling `CSM Support` (pure UEFI boot) by default.
6. **Hidden Overclocking & Memory Timings Menus Fully Unlocked**
   - Unlocked hidden submenus: `OverClocking Feature` (overclocking master switch), `Page Policy`, `Memory Training`, and `XE Ratio Limit`.
   - Kept stock `Memory Map` (`0x008A`) inside `Memory Configuration` (`0x0004`) while adding direct access to **`Memory Timings & Voltage Override` (`0x0081`)** to adjust memory Command Rate (1N/2N/3N), primary timings (`tCL`/`tRCD`/`tRP`/`tRAS`), secondary timings, and DIMM voltages (switch **`DIMM 配置文件` / `DIMM Profile`** from `禁用` / `Disabled` to `手动` / `Manual` inside this menu to expand all timing and voltage items); synchronized all `2,111` shifted `Platform` IFR offsets (`+15` bytes) and updated the `Platform` FormSet length field at `$SPF + 0x762A4` (`0x32882 → 0x32891`).
   - **`SnowMod-D4M4-V2` Fix Notes**: Fixed stale `$SPF + 0x762A4` FormSet length causing Setup entry hang/failure, restored unmodified stock `PpmInitialize` while removing the invalid `00000000` PAD, fixed 16-byte alignment for `17088572` in `FV[2]`, and fixed `A134C001` little-endian `DEPEX`.
7. **Full 4-Store Default Synchronization (Including Power-Management Stability Presets)**
   - Synchronized `FV_NVRAM StdDefaults`, `9221315B`, `FE612B72 ($SPF)`, and `Setup`/`Platform` IFR default option flags:
     - Sweet-Spot Defaults Edition: `Above 4G Decoding = Enabled`, `Re-Size BAR Support = Enabled`, `CSM Support = Disabled`, `OverClocking Feature = Enabled`, `Overclocking Lock = Disabled`, `Package C State limit = C2 state`, `CPU C3 report = Disabled`, `CPU C6 report = Disabled`, `PCH DMI ASPM = Disabled`, `PCIe ASPM / L1 Substates = Disabled`, `S3 Suspend = Disabled` (reduces driver-drop risk under high-load turbo/undervolt or light sleep).
     - Stock-Defaults Edition (`D4M4ZH_DEF_*`): Restores all 4 default stores to stock factory defaults (CSM enabled, Above 4G/ReBAR disabled, etc.) while keeping all modded features listed above intact.
8. **Acknowledgements**
   - Thanks to [e5450.com](https://e5450.com/socket-2011-3/envinda-x99d4m4/) for archiving and providing the stock firmware and chipset specifications for this board.
   - Follows the standard build conventions of [SnowMod-X99BIOS](https://github.com/snow930/SnowMod-X99BIOS) for Chinese–English reference-and-annotation localization, font embedding, and turbo/native ReBAR builds.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Koenao-X99D4M4/
├─ D4M4ZH_8M.bin                        # 8MB BIOS region image (preferred, preserves stock IFD/ME)
├─ D4M4ZH_DEF_8M.bin                    # Stock-defaults 8MB BIOS region (legacy GPU compatibility)
├─ D4M4ZH.ROM                           # 16MB full image (stock IFD/ME + modded BIOS region)
├─ D4M4ZH_DEF.ROM                       # Stock-defaults 16MB full image (legacy GPU compatibility)
├─ FLASH_WINDOWS_D4M4_BIOS_ONLY.bat     # Windows preferred: elevation + backup + 8MB BIOS-only flash
├─ FLASH_WINDOWS_D4M4_FULL.bat          # Windows fallback: elevation + backup + full 16MB flash
├─ X_D4M4.bat / X_D4M4_NOBACKUP.bat     # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ bak/
   └─ X99D4M4.ROM                       # Official/stock 16MB full base image backup (X99M4004)
```

| File | Size | Description | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| [`bak/X99D4M4.ROM`](bak/X99D4M4.ROM) | `16,777,216` bytes (`16MB`) | Official/stock 16MB full base image backup (`X99M4004`) | `be54a67067be40407e3c471a7e393621` | `383d618828c9de9202b06f4d3247f1a583b6cc3a45ce16514092ddd2ba40d522` |
| `D4M4ZH.ROM` | `16,777,216` bytes (`16MB`) | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `5158478c60d63cf854e2baf2903bbb06` | `f9653b27b3644ceb360a6ac9c150cd6d5fc11ca9676f8308c2f4a057a5d105bd` |
| `D4M4ZH_DEF.ROM` | `16,777,216` bytes (`16MB`) | Stock-defaults 16MB full image (first 8MB stock IFD/ME, keeps stock defaults, legacy GPU compatible) | `e6ea86e3e41f2a43d5616a1745bdfac5` | `52ef0cb7ec1c30ef524ef636abc7aff7acd68ca1c06cd54f44d20b9bfa529458` |
| `D4M4ZH_8M.bin` | `8,388,608` bytes (`8MB`) | Modded 8MB BIOS-only region (`0x800000..0xFFFFFF`, recommended for Windows FPT `-bios`) | `fa7f5f0f54eb25cbe2ea45d28031dec5` | `9bdef8ff5b4aa6f2097235f5b9142dc22f004677733d5873737939425feb017b` |
| `D4M4ZH_DEF_8M.bin` | `8,388,608` bytes (`8MB`) | Stock-defaults 8MB BIOS-only region (keeps stock defaults, legacy/non-GOP GPU compatible) | `a17e869ffc3b973f859604adaa064aad` | `69c5809ab3744664d028f02866bea1ba20910f15292020fb1a2958d21ca1908e` |

</details>
