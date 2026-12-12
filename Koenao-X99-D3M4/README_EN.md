# KOENAO X99-D3M4 (Modded BIOS)

> **Supported Motherboard**: KOENAO X99-D3M4 (Single-socket LGA2011-3, `$FID = X99M4005`, 16 MB SPI Flash)
> **Verification Status**: ⚠️ Not yet hardware-tested (all FV/FFS checksums, LZMA round-trips, zero-missing-glyph SimSun 16px bitmap font, 4-store default synchronization, byte-identical stock IFD/ME verification, and `capstone` disassembly audits have passed; real-hardware power-on feedback is pending)
> **Quick Entry**: [📦 Download All-in-One Flash Kit (Release Zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/X99-D3M4-flash-kit.zip) · [📄 Stock Base Image Backup](bak/X99D3M4_dump.bin) ｜ [中文说明](README.md)

This modded BIOS is crafted from the KOENAO **X99-D3M4** stock 16 MB firmware [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) (`$FID = X99M4005`, BIOS Version `5.11` / Date `03/06/2024`), providing **Chinese–English reference-and-annotation menus, E5 v3 all-core turbo unlock with 3-rail independent undervolting, native Resizable BAR out of the box, and full unlocking of hidden memory timing menus**, while leaving stock IFD/ME and hardware drivers completely intact.

---

## ✨ What Do You Get After Flashing?

- **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; built-in `SimSun 16px` bitmap font with 0 missing glyphs and crisp rendering.
- **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting**: Injects the `A134C001` v5 driver to automatically unlock max all-core turbo and lets you tune Core / Ring / SA undervolting and ratio limits directly in BIOS—no more frequent disassembly and re-flashing.
- **Stock Native Resizable BAR Out of the Box (No `ReBarState.exe` Needed)**: Preserves and directly enables stock native `PciBus` ReBAR support; the Sweet-Spot edition enables `Above 4G` and `Re-Size BAR Support` and disables `CSM` by default.
- **Full Unlock of Hidden Overclocking & `0x0081` Memory Timings**: Exposes the stock-hidden overclocking submenu and the previously unreachable `Memory Timings & Voltage Override` menu for free tuning of memory timings and voltages.
- **Precision Microcode Cleanup & Stability Presets**: Removes only the trailing `0x000306F2` microcode while keeping E5 v4 `0x406F1` support and `MPDT`, with Package C2 limit and Vdroop-prevention presets enabled by default.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Hardware Revision**: Confirm your board is **KOENAO X99-D3M4 (Single-socket LGA2011-3, 16 MB SPI Flash)**. This firmware is currently **⚠️ not yet hardware-tested**; ensure stable power before flashing and keep a backup or hardware programmer on hand.
> 2. **Select `[1]` Sweet-Spot Defaults or `[2]` Stock-Defaults (`_DEF`) Based on Your GPU**: The flash script interactively asks you to choose a version—**for modern UEFI GOP GPUs, choose `[1]` Sweet-Spot Defaults Edition** (CSM disabled, Above 4G / Re-Size BAR and stability tuning enabled by default); **for legacy / non-GOP display GPUs, choose `[2]` Stock-Defaults Edition (`D3M4ZH_DEF_8M.bin` / `D3M4ZH_DEF.ROM`)**, which restores CSM enabled and Above 4G/ReBAR disabled by default to prevent a black screen while keeping 100% of the modded features (Chinese–English reference-and-annotation UI, turbo/undervolt, microcode cleanup, native ReBAR, and unlocked menus).
> 3. **Prefer the 8 MB BIOS-Only Flash Script**: On Windows, strongly prefer running **`FLASH_WINDOWS_D3M4_BIOS_ONLY.bat`**, which updates only the 8 MB BIOS region and leaves stock IFD and Intel ME partitions untouched for maximum safety.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: Flash Firmware
- **Windows Recommended (8 MB BIOS Region Only)**: Place the extracted `Koenao-X99-D3M4` folder in a **short ASCII-only path** (e.g., `D:\D3M4\`), right-click **`FLASH_WINDOWS_D3M4_BIOS_ONLY.bat`** → **Run as administrator**. The script performs hardware pre-checks, backs up the current BIOS region to **`BACKUP_BIOS_PRE_D3M4.BIN`**, flashes your selected image (`[1]` or `[2]`), and verifies read-back via `fc /b` (press **`Y`** when FPT prompts).
- **Other Flashing Methods**: To flash the full 16 MB image, run **`FLASH_WINDOWS_D3M4_FULL.bat`**; under DOS, copy files to a FreeDOS bootable USB drive and run `X_D3M4.bat` then press `Y`.

### Step 2: Clear CMOS & Tune Undervolting / Multipliers as Needed
1. After flashing, power off and clear CMOS, or enter BIOS and press **`F3`** to load optimized defaults then **`F4`** to save and reboot.
2. The overclocking master switch, native ReBAR (`Above 4G` / `Re-Size BAR`), pure UEFI, and Package C2 limit are now active by default, starting safely at **`0 mV` default undervolt**.
3. To undervolt for lower temps or cap multipliers, open **`Intel 平台设置 → 超频设置`** (`Intel Platform Setup → OverClocking Feature`) and tune per the table below:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Plain-English Description |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo & voltage offsets |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or cap as needed | `0` auto-unlocks max all-core turbo; set a manual ratio cap to reduce sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `50` ~ `65` / `[-]` | Start stress testing from `-50 mV` (`5 mV` steps) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache & IMC stability under heavy large-RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / `[-]` | Avoid undervolting cache too far to prevent WHEA errors (`5 mV` steps) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Probes `0x80000310` before applying; auto-skipped safely if Domain 3 is fused off on retail steppings |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C2 状态` (`C2 state`) / `禁用` / `禁用` (default) | Prevents Vdroop freezes during sudden light-to-heavy load switches under deep undervolting |

> [!WARNING]
> **When adjusting voltage offsets, the `偏移符号` (`Offset Prefix`) below MUST be set to `[-]` (negative undervolt)! Entering `[+]` has no effect.**

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Windows 11 Microcode Safe Bypass
- In Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → Run as administrator and press **`Y`** to enable the Microsoft-signed microcode safe bypass (prevents Windows from auto-loading `0x306F2` microcode and breaking E5 v3 turbo; run again to check status or press `R` for lossless restore; **never manually delete `System32\mcupdate_GenuineIntel.dll`**).
- This build uses native `PciBus` Resizable BAR—**no need to run `ReBarState.exe`**; check `Resizable BAR` status directly in GPU-Z after booting into Windows.

---

## ❓ FAQ & Rollback

- **Q: Black screen on boot, cannot enter OS, or older GPU shows no display?**
  - The Sweet-Spot edition disables `CSM` and enables `Above 4G` / `Re-Size BAR` by default; some older GPUs or non-UEFI-GOP display cards cannot initialize display output in pure UEFI mode.
  - Clear CMOS or temporarily swap in a UEFI-capable GPU to enable `CSM 兼容支持` (`CSM Support`) in BIOS; or re-flash selecting **`[2]` Stock-Defaults Edition (`D3M4ZH_DEF_8M.bin` / `D3M4ZH_DEF.ROM`)**.
- **Q: GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Confirm you flashed the Sweet-Spot edition, then check BIOS to ensure both `大于 4G 地址解码 (Above 4G Decoding)` and `Re-Size BAR Support` are **`启用`** (`Enabled`), and `CSM 兼容支持` (`CSM Support`) is **`禁用`** (`Disabled`).
  - Also verify that your GPU and its driver support Resizable BAR, and that your OS drive boots in GPT + pure UEFI mode (no need to run `ReBarState.exe`).
- **Q: How do I roll back to my pre-flash backup or the stock factory image?**
  - **Restore pre-flash backup**: Run `fptw64.exe -f BACKUP_BIOS_PRE_D3M4.BIN -bios` as Administrator in the kit directory to restore the 8 MB BIOS region.
  - **Restore stock factory image**: Copy [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) to the same directory and run `fptw64.exe -f X99D3M4_dump.bin` (or flash via a hardware programmer).
  - **Restore stock Windows Intel microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** again as Administrator and press **`R`** for a lossless restore.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Technical Details</summary>

1. **Full Preservation of Stock Base (IFD / ME / SMBIOS / Hardware Drivers)**
   - The first 8 MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `D3M4ZH.ROM` is byte-for-byte identical to [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) (`$FID = X99M4005`, BIOS Version `5.11` / Date `03/06/2024`);
   - Completely preserves stock `DAF4BF89` SMBIOS Type 2 vendor/model; `SnowModBrandDxe` updates only BIOS Brand/Version (`SnowMod-D3M4-V2`) and Type 2 Version at `ReadyToBoot`.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   - Fully localized core interactive menus in `AMITSE`, `Setup`, and `Platform`, injecting an **888-glyph** (103 half-width + 785 wide glyphs) `SimSun 16px` 1bpp `SimpleFont` bitmap font verified by `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank bitmaps, and 0 terminology blacklist hits**.
3. **`A134C001` v5 Full Dynamic Turbo + 3-Rail Undervolting + PCU CSR RAPL Sync + `PpmInitialize` Decoupling**
   - Injected `A134C001` v5 driver (`DEPEX = VariableWriteArch AND CpuCsrAccess`) targeting this board's `IntelSetup` (total length **`0x17CA`**: `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F`);
   - Supports independent `[-]` undervolting for IA / CLR / SA (`5–110 mV`, `5 mV` steps), synchronous RMW updates to `MSR 0x610` and PCU CSR **`0x0A0040E8 / 0x0A0040EC`** (Lock bit never set), and 3 anti-overwrite/anti-lock patches in `PpmInitialize (3FFCAE95)` (note: sustained power on retail CPUs with `MSR 0xCE[29] == 0` such as retail `E5-2696 v3` remains bounded by the chip's 145W fuse ceiling).
4. **Full Hidden Overclocking & `0x0081` Memory Timings Unlock + `$SPF` Offset Synchronization**
   - Unlocked `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`;
   - Inserted a 15 B `EFI_IFR_REF` in `Platform` IFR to expose the stock-unreachable **`Memory Timings & Voltage Override (0x0081)`**, and precisely shifted and verified **2,187** `Platform` IFR pointers by `+15` inside `AMITSE $SPF (FE612B72)` (strictly monotonic and 100% aligned to valid opcode boundaries).
   - **`SnowMod-D3M4-V2` Fix Note**: Synced `Platform` FormSet package length at `$SPF + 0x761C4` (`206978 → 206993`, `+15`), fixed `A134C001` little-endian `DEPEX`, normalized PAD GUIDs, and synced active NVRAM tails.
5. **Precision Microcode Cleanup (Preserves `0x406F1` & `MPDT`)**
   - Removed only the trailing `0x000306F2` microcode and updated `FIT` accordingly, retaining `0x000306F0/1`, `0x000406F0`, **E5 v4 `0x000406F1 rev 0x0B000036`** (2019-03-02), and `MPDT`.
6. **Stock Native `PciBus` Resizable BAR Enabled Out of the Box (Path A)**
   - Preserves stock native `PciBus (3C1DE39F)` with built-in ExtCap `0x15` support (bound to `Setup(0x55)`/`IntelSetup(0x17CA)`), enabling `Above 4G` / `Re-Size BAR Support` and disabling `CSM` by default.
7. **Full 4-Store Default Synchronization**
   - Sweet-Spot Defaults Edition settings: `OverClocking Feature = Enabled`, `Overclocking Lock = Disabled`, `Above 4G = Enabled`, `Re-Size BAR = Enabled`, `CSM = Disabled`, `S3 = Disabled`, `CPU C State = Enabled`, `Package C State limit = C2`, `CPU C3/C6 = Disabled`, `Bi-directional PROCHOT# = Enabled`, `MemTest = Disabled`.
   - Stock-Defaults Edition (`D3M4ZH_DEF_*`): Restores all 4 default stores to stock factory defaults (CSM enabled, Above 4G/ReBAR disabled, etc.) while preserving all modded features listed above.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

> **`bak/` Folder Note**: [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) in this directory is the stock 16 MB BIOS image used as the base for this mod, provided for byte-level IFD/ME verification of the first 8 MB and stock rollback.

```text
Koenao-X99-D3M4/
├─ D3M4ZH_8M.bin                        # 8MB BIOS region image (preferred, preserves stock IFD/ME)
├─ D3M4ZH_DEF_8M.bin                    # Stock-defaults 8MB BIOS region (legacy GPU compatibility)
├─ D3M4ZH.ROM                           # 16MB full image (stock IFD/ME + modded BIOS region)
├─ D3M4ZH_DEF.ROM                       # Stock-defaults 16MB full image (legacy GPU compatibility)
├─ FLASH_WINDOWS_D3M4_BIOS_ONLY.bat     # Windows preferred: elevation + backup + 8MB BIOS-only flash + read-back verify
├─ FLASH_WINDOWS_D3M4_FULL.bat          # Windows fallback: elevation + backup + full 16MB flash
├─ X_D3M4.bat / X_D3M4_NOBACKUP.bat     # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ bak/
   └─ X99D3M4_dump.bin                  # Stock 16MB base image
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`D3M4ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `1aa0bc483599c8b83ca25b6ad4b456f3` | `fc22bee02e6a776bfe7089102db46a9699ed1c908732cc41f36cf00f6cbb8201` |
| **`D3M4ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (keeps stock defaults, legacy/non-GOP GPU compatible) | `be10dafaa0368ede39ef6527b42e7ea4` | `265b6fdcdb12c428aee965a6b12c4209ac86022fbeb256e0f6276e92d61b8906` |
| **`D3M4ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `59f420ac3a0abff52d8b03a6ef59a3d5` | `cb0417b14cb3c870e34aed4af037773fd5d6fe0882a153d28cc54bbb03171e9c` |
| **`D3M4ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, keeps stock defaults, legacy GPU compatible) | `e78735cda1dcb0325475ac5f5eec9e58` | `350a129c920f094a364d9298f5d5b87248259b54c1a0e5d9b92474e5b33f073e` |
| [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) | `16,777,216` | Stock 16MB base image | `74ba47493916b43838b174c2ddf3d645` | `86346ab4ebef455070440ef825da928e86d43068c386c799ae9fe3e5e1edceff` |

</details>
