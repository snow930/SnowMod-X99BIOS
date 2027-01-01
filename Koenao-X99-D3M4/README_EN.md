# KOENAO X99-D3M4 (Modded BIOS)

> `兼容性体检.bat` creates a local hardware report without running FPT. Review it and press C to copy. Share only the JSON, never logs or backups.

> **Windows kit v6.5**　Run `一键刷写BIOS.bat`. Match the filename in `board.json` as menu numbers can change. `B` backs up, `R` restores a matching local backup, `I` shows details. Keep `backups/` and `logs/`. Use `A → B` for a full backup or `A → E` to flash only the BIOS region from a registered ROM.

### Variant Selection (MBR OS Drives MUST Use `_DEF`)

| Edition | File | Defaults | Best For |
| :--- | :--- | :--- | :--- |
| **Stock Defaults (`_DEF`)** | `D3M4ZH_DEF_8M.bin` | All modded features kept; CSM on, 4G/ReBAR off, `0 mV` | **Required for MBR OS drives (Legacy boot)!** Also legacy/non-ReBAR GPUs (e.g. `R9 390`), mining/non-GOP cards, or when unsure |
| **Sweet-Spot Default** | `D3M4ZH_8M.bin` | CSM off, 4G/ReBAR on, tuned turbo preset | **Only if** OS drive is confirmed **GPT (UEFI boot)** + UEFI/GOP GPU compatible with Above 4G/ReBAR |

> **Supported Motherboard**: KOENAO X99-D3M4 (Single-socket LGA2011-3, DDR3, `$FID = X99M4005`, `03/06/2024`, non-C612 8-series PCH ME `9.1.x` / `PCHSTRP0 = 0x0020D783`, 16 MB SPI Flash); **NEVER cross-flash with 8 MB [`Koenao-ZX-X99D3M-V1.21`](../Koenao-ZX-X99D3M-V1.21/) (`$FID = 99D3M006`) or DDR4 [`Koenao-ZX-X99D4M4-V1.11`](../Koenao-ZX-X99D4M4-V1.11/) / [`Koenao-X99D4M4`](../Koenao-X99D4M4/) (`$FID = X99M4003` / `X99M4004`)!**
> **Verification Status**: ✅ Community-tested (confirmed flashed and running normally by Bilibili users [米咻丶](https://www.bilibili.com/video/BV1mQCqz5ExC#reply322710423329), [新时代的废弃物](https://www.bilibili.com/video/BV1mQCqz5ExC) with ReBAR active, and [起笔就很愁](https://www.bilibili.com/video/BV1mQCqz5ExC); `FM25W128` 16MB flash definition has also been added to `fparts.txt`; all FV/FFS checksums, LZMA round-trips, zero-missing-glyph SimSun 16px bitmap font, 4-store default synchronization, byte-identical stock IFD/ME verification, and `capstone` disassembly audits have passed)
>
> [Discussion #51](https://github.com/snow930/SnowMod-X99BIOS/discussions/51) — Yuexiq reported a first-try boot with `D3M4ZH_DEF_8M.bin` on an E5-2698B v3, P104-100 and R5 340X. All-core turbo reached 3.4 GHz. ReBAR was off.
> **Quick Entry**: [📦 Download All-in-One Flash Kit (Release Zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/X99-D3M4-flash-kit.zip) · [📄 Stock Base Image Backup](bak/X99D3M4_dump.bin) ｜ [中文说明](README.md)

This modded BIOS is crafted from the KOENAO **X99-D3M4** stock 16 MB firmware [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) (`$FID = X99M4005`, BIOS Version `5.11` / Date `03/06/2024`), providing **Chinese–English reference-and-annotation menus, E5 v3 all-core turbo unlock with 3-rail independent undervolting, native Resizable BAR out of the box, and full unlocking of hidden memory timing menus**, while leaving stock IFD/ME and hardware drivers completely intact.

---

## ✨ What Do You Get After Flashing?

- **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; built-in `SimSun 16px` bitmap font with 0 missing glyphs and crisp rendering.
- **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting**: Injects the `A134C001` v5.6 + `A134S3Pei` v5.6 drivers (while **retaining unmodified stock `PpmInitialize`**, matching sibling `D4M4 V1.11/V1.13` to prevent 8-series PCH black-screen/reboot loops) to automatically unlock max all-core turbo and tune Core / Ring / SA undervolting and ratio limits directly in BIOS—no more frequent disassembly and re-flashing.
- **Stock Native Resizable BAR Out of the Box (No `ReBarState.exe` Needed)**: Preserves and directly enables stock native `PciBus` ReBAR support; the Sweet-Spot edition enables `Above 4G` and `Re-Size BAR Support` and disables `CSM` by default.
- **Full Unlock of Hidden Overclocking & `0x0081` Memory Timings**: Exposes the stock-hidden overclocking submenu and the previously unreachable `Memory Timings & Voltage Override` menu for free tuning of memory timings and voltages.
- **Precision Microcode Cleanup & Stability Presets**: Removes only the trailing `0x000306F2` microcode while keeping E5 v4 `0x406F1` support and `MPDT`, with Package C0/C1 limit and Vdroop-prevention presets enabled by default.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Hardware Revision**: Confirm your board is **KOENAO X99-D3M4 (Single-socket LGA2011-3, DDR3, `$FID = X99M4005`, `03/06/2024`, 8-series PCH `PCHSTRP0 = 0x0020D783`, 16 MB SPI Flash)**; **NEVER cross-flash with 8 MB `ZX-X99D3M V1.21` (`99D3M006`) or DDR4 `ZX-X99D4M4 V1.11/V1.13` (`X99M4003`/`X99M4004`)!** This firmware is **✅ Community-tested** (3 Bilibili community reports confirmed flashing, ReBAR, and tuning options working; on 2026-12-31, rebuilt with zero-move `PAD (0xF0)` `FV_MAIN`, stock `PpmInitialize`, and `v5.6` drivers in response to black-screen/post-no-display reports); still ensure stable power before flashing and keep a backup or hardware programmer on hand.
> 2. **Select `[1]` Sweet-Spot Defaults or `[2]` Stock-Defaults (`_DEF`) Based on Your GPU**: The flash script interactively asks you to choose a version—**for modern UEFI GOP GPUs, choose `[1]` Sweet-Spot Defaults Edition** (CSM disabled, Above 4G / Re-Size BAR and stability tuning enabled by default); **for legacy / non-GOP display GPUs, choose `[2]` Stock-Defaults Edition (`D3M4ZH_DEF_8M.bin` / `D3M4ZH_DEF.ROM`)**, which restores CSM enabled and Above 4G/ReBAR disabled by default to prevent a black screen while keeping 100% of the modded features (Chinese–English reference-and-annotation UI, turbo/undervolt, microcode cleanup, native ReBAR, and unlocked menus).
> 3. **Prefer the 8 MB BIOS-Only Flash Script**: On Windows, strongly prefer running **`一键刷写BIOS.bat`**, which updates only the 8 MB BIOS region and leaves stock IFD and Intel ME partitions untouched for maximum safety.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.
> 5. **Rebadged Variant (MSEOI X99M-V5-PLUS-D3) & Memory Compatibility Note**: This board is also sold rebadged as **MSEOI X99M-V5-PLUS-D3** (same firmware family). **Confirmed by real-world testing** (2027-01, on the rebadged board): 1 / 2 / 3 DIMMs all boot and run stably (the `DIMM_A1 + DIMM_B1` dual-channel combo verified), while **populating all 4 DIMM slots always hangs at POST**. The issue reproduces on both the stock/"chicken-blood" firmware (`X99M4004`) and this Sweet-Spot build (`X99M4005`), so it is **a hardware-level memory compatibility limitation of the board, unrelated to the BIOS version** — **use at most 3 DIMMs in daily operation; do not populate all 4 slots**. For first boot, BIOS flashing, or after clearing CMOS, start with a single DIMM to complete POST and flashing, then add the remaining DIMMs one by one.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: Flash Firmware
- **Windows Recommended (8 MB BIOS Region Only)**: Place the extracted `Koenao-X99-D3M4` folder in a **short ASCII-only path** (e.g., `D:\D3M4\`), right-click **`一键刷写BIOS.bat`** → **Run as administrator**. The script performs hardware pre-checks, backs up the current BIOS region to **`backups/<run>-bios.bin`**, flashes your selected image (`[1]` or `[2]`), and verifies read-back via `fc /b` (press **`Y`** when FPT prompts).
> Full writes are disabled by default. Reserve full ROMs for programmer recovery after checking the board.

### Step 2: Clear CMOS & Tune Undervolting / Multipliers as Needed
1. After flashing, power off and clear CMOS, or enter BIOS and press **`F3`** to load optimized defaults then **`F4`** to save and reboot.
2. The overclocking master switch, native ReBAR (`Above 4G` / `Re-Size BAR`), pure UEFI, and Package C0/C1 limit are now active by default (Sweet-Spot defaults: `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Tau = 56s`, `1.2x/1.4x TDP`; `_DEF` keeps `0 mV` stock defaults).
3. To undervolt for lower temps or cap multipliers, open **`Intel 平台设置 → 超频设置`** (`Intel Platform Setup → OverClocking Feature`) and tune per the table below:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Plain-English Description |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo & voltage offsets |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or cap as needed | `0` auto-unlocks max all-core turbo; set a manual ratio cap to reduce sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `50` ~ `65` / `[-]` | Start stress testing from `-50 mV` (`5 mV` steps) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache & IMC stability under heavy large-RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / `[-]` | Avoid undervolting cache too far to prevent WHEA errors (`5 mV` steps) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Probes `0x80000310` before applying; auto-skipped safely if Domain 3 is fused off on retail steppings |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C0/C1 状态` (`C0/C1 state`) / `禁用` / `禁用` (default) | Prevents Vdroop freezes during sudden light-to-heavy load switches under deep undervolting |

> [!WARNING]
> **When adjusting voltage offsets, the `偏移符号` (`Offset Prefix`) below MUST be set to `[-]` (negative undervolt)! Entering `[+]` has no effect.**

> [!CAUTION]
> **⚡ v5.6 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.6` **sweet-spot builds** default to `PL1 Ovrd = Enabled`, `PL1 / PL2 = Auto` (**`1.2x / 1.4x`** factory fused TDP), `PL1 Time Window (Tau) = 56 s`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, and `C0/C1`; **`*_DEF` companion builds default to `OverClocking Feature = Disabled` (skipping `A134C001` undervolt/power-limit overrides to keep stock power/voltage behavior, `0 mV`, `Tau = 1 s`)**. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, lower `PL1 Tau` to `1 s` / disable `PL1 Ovrd` (or flash `_DEF`), and NEVER blindly raise wattage or disable SVID for prolonged stress tests!**

### Step 3: Optional Windows 10/11 Microcode Safe Bypass
- Check **CPU-Z / HWiNFO** first to see if all-core turbo is already active: **if it is already active, do NOT run this toggle** (enabling the bypass can add ~`11–12 ns` RAM latency). Only if turbo fails to activate, right-click [`微码开关工具.bat`](微码开关工具.bat) → **Run as administrator**, press **`Y`**, and reboot (run again and press **`R`** anytime to restore losslessly; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win10/11 will enter an automatic repair BSOD loop). E5 v4 or Linux / ESXi users can skip this step.
- This build uses native `PciBus` Resizable BAR—**no need to run `ReBarState.exe`**; check `Resizable BAR` status directly in GPU-Z after booting into Windows.

---

## ❓ FAQ & Rollback

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| Every reboot enters BIOS | Flashed Sweet-Spot (CSM off) on an **MBR** OS drive | **Disable `Above 4G` & `Re-Size BAR` first** → enable **`CSM`** → set **`Storage = Legacy`** (keep **`Video = UEFI`** to avoid garbled text) → save; or re-flash **`D3M4ZH_DEF_8M.bin`** |
| Boots to `640×480` / `Microsoft Basic Display Adapter` / grayscale | Legacy GPU (e.g. `R9 390`) conflicts with `Above 4G` / `ReBAR`, or missing driver | Disable **`Above 4G`** & **`Re-Size BAR`** (or re-flash **`D3M4ZH_DEF_8M.bin`**) and reinstall GPU driver; press `Win + Ctrl + C` to check grayscale filter |
| Black screen / no display after flash | Legacy / mining GPU lacks UEFI GOP | Clear CMOS or use a GOP GPU to re-flash **`D3M4ZH_DEF_8M.bin`** |
| Garbled Chinese BIOS text | `Above 4G` enabled with `CSM Video = Legacy` | Power off and clear CMOS; never combine both |

- **Q: Black screen on boot, cannot enter OS, or older GPU shows no display?**
  - The Sweet-Spot edition disables `CSM` and enables `Above 4G` / `Re-Size BAR` by default; some older GPUs or non-UEFI-GOP display cards cannot initialize display output in pure UEFI mode.
  - Clear CMOS or temporarily swap in a UEFI-capable GPU to enable `CSM 兼容支持` (`CSM Support`) in BIOS; or re-flash selecting **`[2]` Stock-Defaults Edition (`D3M4ZH_DEF_8M.bin` / `D3M4ZH_DEF.ROM`)**.
- **Q: GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Confirm you flashed the Sweet-Spot edition, then check BIOS to ensure both `大于 4G 地址解码 (Above 4G Decoding)` and `Re-Size BAR Support` are **`启用`** (`Enabled`), and `CSM 兼容支持` (`CSM Support`) is **`禁用`** (`Disabled`).
  - Also verify that your GPU and its driver support Resizable BAR, and that your OS drive boots in GPT + pure UEFI mode (no need to run `ReBarState.exe`).
- **Q: How do I roll back to my pre-flash backup or the stock factory image?**
Use R in 一键刷写BIOS.bat to restore a verified local BIOS backup.
  - **Restore stock factory image**: Copy [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) to the same directory and run `fptw64.exe -f X99D3M4_dump.bin` (or flash via a hardware programmer).
  - **Restore stock Windows Intel microcode**: Run **`微码开关工具.bat`** again as Administrator and press **`R`** for a lossless restore.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Technical Details</summary>

1. **Full Preservation of Stock Base (IFD / ME / SMBIOS / Hardware Drivers)**
   - The first 8 MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `D3M4ZH.ROM` is byte-for-byte identical to [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) (`$FID = X99M4005`, BIOS Version `5.11` / Date `03/06/2024`);
   - Completely preserves stock `DAF4BF89` SMBIOS Type 2 vendor/model; `SnowModBrandDxe` updates only BIOS Brand/Version (`SnowMod-D3M4-v5.6`) and Type 2 Version at `ReadyToBoot`.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   - Fully localized core interactive menus in `AMITSE`, `Setup`, and `Platform`, injecting an **897-glyph** (103 half-width + 794 wide glyphs) `SimSun 16px` 1bpp `SimpleFont` bitmap font verified by `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank bitmaps, and 0 terminology blacklist hits**.
3. **`A134C001` v5.6 + `A134S3Pei` v5.6 Full Dynamic Turbo + 3-Rail Undervolting + PCU CSR RAPL Sync + Stock `PpmInitialize` Retained**
   - Injected `A134C001` v5.6 driver (`DEPEX = VariableWriteArch AND CpuCsrAccess`, with `SmPerfSnap` / `SmPwrSnap` / `1AF[63]` and `OC_LOCK` hardening) and `FV_BB` 32-bit XIP `A134S3Pei` v5.6 targeting this board's `IntelSetup` (total length **`0x17CA`**: `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F`);
   - Supports independent `[-]` undervolting for IA / CLR / SA (`5–1000 mV` overflow-safe clamp, `5 mV` steps) and synchronous RMW updates to `MSR 0x610` and PCU CSR **`0x0A0040E8 / 0x0A0040EC`** (Lock bit never set); **retains unmodified stock `PpmInitialize (3FFCAE95)` in-place at `0x0C3B80` (15,008 B)**, matching sibling `D4M4 V1.11 / V1.13` (`PCHSTRP0 = 0x0020D783`) to prevent 8-series PCH reboot loops or black screens (note: sustained power on retail CPUs with `MSR 0xCE[29] == 0` such as retail `E5-2696 v3` remains bounded by the chip's 145W fuse ceiling).
4. **Zero-Move `PAD (0xF0)` `FV_MAIN` Rebuild + Hidden Overclocking / `0x0081` Memory Timings / `0x03A3` PP0 Unlock + `$SPF` Offset Synchronization**
   - Rebuilt from [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) using **zero-move in-place `PAD (0xF0)` `FV_MAIN`** encapsulation: every untouched stock module (including `PpmInitialize @ 0x0C3B80` and `PciBus @ 0x18D5C0`) stays at its **exact stock offset**; recomputed PE `CheckSum` on `GraphicsConsole (43E7ABDD)` and `CsmVideo (29CF55F8)` (`800×600` Mode 0);
   - Unlocked `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, `XE Ratio Limit (0x0381)`, and `PP0_CURT_CFG_CTRL_MSR (0x03A3)`;
   - Inserted a 15 B `EFI_IFR_REF` in `Platform` IFR to expose the stock-unreachable **`Memory Timings & Voltage Override (0x0081)`**, and precisely shifted and verified **2,187** `Platform` IFR pointers by `+15` inside `AMITSE $SPF (FE612B72)` (strictly monotonic and 100% aligned to valid opcode boundaries).
   - **`SnowMod-D3M4-v5.6` Rebuild Note (2026-12-31)**: Rebuilt from stock using zero-move `PAD (0xF0)` `FV_MAIN` (per `X99-CD4-GAMING` `d6` fix), restored unmodified stock `PpmInitialize` (added to `ORIG_PPM_BOARDS`), upgraded `A134C001 / A134S3Pei / SnowModBrandDxe` to `v5.6`, fixed `43E7ABDD`/`29CF55F8` PE `CheckSum`, and added batch prechecks in `board.json`.
5. **Precision Microcode Cleanup (Preserves `0x406F1` & `MPDT`)**
   - Removed only the trailing `0x000306F2` microcode and updated `FIT` accordingly, retaining `0x000306F0/1`, `0x000406F0`, **E5 v4 `0x000406F1 rev 0x0B000036`** (2019-03-02), and `MPDT`.
6. **Stock Native `PciBus` Resizable BAR Enabled Out of the Box (Path A)**
   - Preserves stock native `PciBus (3C1DE39F)` with built-in ExtCap `0x15` support (bound to `Setup(0x55)`/`IntelSetup(0x17CA)`), enabling `Above 4G` / `Re-Size BAR Support` and disabling `CSM` by default.
7. **Full 4-Store Default Synchronization**
   - Sweet-Spot Defaults Edition settings: `OverClocking Feature = Enabled`, `Overclocking Lock = Disabled`, `Above 4G = Enabled`, `Re-Size BAR = Enabled`, `CSM = Disabled`, `OpROM = UEFI`, `Quiet Boot = Enabled`, `Core -30 mV` / `CLR -20 mV` / `SA 0 mV`, `PL1 Ovrd = Enabled` / `PL1/PL2 = Auto (1.2x/1.4x TDP)` / `PL1 Tau = 56s`, `CPU C State = Enabled`, `Package C State limit = C0/C1`, `CPU C3/C6 = Disabled`, `Bi-directional PROCHOT# = Enabled`, `MemTest = Disabled`.
   - Stock-Defaults Edition (`D3M4ZH_DEF_*`): Restores core stock factory defaults (`CSM = Enabled`, `Above 4G / ReBAR = Disabled`, `OverClocking Feature = Disabled`, `0 mV`, `Tau = 1 s`; keeps `Quiet Boot = Enabled` per repo unified policy) while preserving all modded features listed above.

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
├─ 一键刷写BIOS.bat     # SnowMod v6.5
├─ board.json     # Board policy, images and SHA256
├─ X_DOS.bat / X_DOS_NOBACKUP.bat     # DOS: full 16MB flash scripts
├─ 微码开关工具.bat            # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ bak/
   └─ X99D3M4_dump.bin                  # Stock 16MB base image
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`D3M4ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `c2a06b5f84adf994b78060b0b45730bf` | `d3add38b4bd53514515ab7e26850987f15327d8dd6d73a5a9c9b0a1a320a2022` |
| **`D3M4ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (keeps stock defaults, legacy/non-GOP GPU compatible) | `de87730ba002aacfc448667083cb1cb3` | `34b8447f155775c64dbd241ca1d5217f41cf1f953938a8d9501e8ee55969c29f` |
| **`D3M4ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `8a4f59b25e2368c8b75f7abe8add5c8f` | `7f1a32d55ac5758050fa536943b23b723e1dcce632701851ad16d5347a085ca6` |
| **`D3M4ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, keeps stock defaults, legacy GPU compatible) | `24815c61bf02f4d33f472cc401f7ffb9` | `0d4adefb642ac4a45aa78e36eebc98b685b55457e70f705210a8c7bbbf39bad5` |
| [`bak/X99D3M4_dump.bin`](bak/X99D3M4_dump.bin) | `16,777,216` | Stock 16MB base image | `74ba47493916b43838b174c2ddf3d645` | `86346ab4ebef455070440ef825da928e86d43068c386c799ae9fe3e5e1edceff` |

</details>
