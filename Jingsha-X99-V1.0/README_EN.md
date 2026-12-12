# JINGSHA X99 V1.0 (KLX99018 2023 New Revision) (Custom BIOS)

> **Supported Motherboard**: JINGSHA X99 V1.0 (KLX99018 2023 New Revision) (LGA2011-3 DDR3/ECC, 16MB SPI chip, `$FID = KLX99018`) ｜ **Verification Status**: ⚠️ Untested on real hardware  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/Jingsha-X99-V1.0-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the JINGSHA `X99 V1.0` stock 2023 new-revision base image `jingsha_x99_orig.bin` (`$FID = KLX99018`, SMBIOS `X99-D3 / 1.0`, 2023-04-21), fully preserving the stock IFD/ME, hardware drivers, and original motherboard model strings. Designed to be **tool-free and ready out of the box**: once flashed, you can directly tune IA/CLR/SA 3-rail undervolting and all-core turbo unlock in the BIOS Chinese–English reference & annotation menu, with native Resizable BAR support included.

---

## ✨ What This Mod Brings

* **Player-Focused Chinese–English Reference & Annotation Menu**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right pane for reference, and `[本固件]` practical effect notes added to key options; embeds a `SimSun 16px` bitmap font with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolt**: No external EFI driver needed—built-in `A134C001` v5 engine + `Js8d3MpAll` (`425CA10D`, `7,794 B`, supporting single-socket skip and dual-socket Socket 1 sync) paired with the 3-site `PpmInitialize` safety patch (preventing power limit and ratio lockouts). Tune Core (IA), Cache/Ring (CLR), and Uncore (SA) negative voltage offsets (`5–110 mV`, `5 mV` steps) and power limits/ratios directly in BIOS, starting safely at `0 mV` by default; E5 v4 CPUs also work drop-in.
* **Built-In Native ReBAR (Single-Toggle Linked, Tool-Free)**: Integrates the sibling `KLX99017` (`Jingsha-X99-8D3`, `Setup=0x70`, `Above 4G = Setup[0x39]`), linked to **`大于 4G 地址解码` (`Above 4G Decoding`)**, active out of the box after clearing CMOS—**no need to run `ReBarState.exe`** (having no standalone ReBAR option in the BIOS menu is by design).
* **Hidden Menus Unlocked + Out-of-the-Box Stability Tuning**: Unlocks `超频设置` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), `XE 倍频限制` (`XE Ratio Limit`), and `内存时序与电压手动调节` (`Memory Timings & Voltage Override`); tunes C-States by default (Package C2 limit, C3/C6 disabled), disables PCIe ASPM/L1 power saving, and disables MemTest for fast boot, reducing undervolt idle freezes and GPU drop-outs.
* **Win11 Anti-BSOD Microcode Toggle Included**: Bundled with a Microsoft-signed microcode bypass script, fully compatible with Windows 11 24H2 / 25H2.

---

## ⚠️ Must-Read Before Flashing (3 Red Lines)

> [!CAUTION]
> 1. **Verify Board Model & Untested Notice**: This firmware is built on the 2023 new-revision `KLX99018` base image (with built-in `A134C001` + `Js8d3MpAll`, supporting single/dual-socket detection). Users of the older `KLX99017` dual-socket revision should refer to [`Jingsha-X99-8D3/`](../Jingsha-X99-8D3/README.md). This firmware is **⚠️ untested on real hardware** (all FV/FFS checksums, LZMA round-trips, bitmap font checks, 4-store defaults sync, byte-for-byte stock IFD/ME verification, and `audit-ffs` DXE audits have passed, awaiting real-hardware feedback). Always keep a backup and have an SPI programmer ready before your first flash.
> 2. **Pick the Right Variant Before Flashing (Script Prompts You to Choose 1 of 2)**:
>    * Choose **`[1]` Sweet-Spot Default (`甜点默认版`)** (`JSV10ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, pick this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock Default (`原版默认版`)** (`JSV10ZH_DEF_8M.bin`): **For legacy GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! All modded features are included, except stock CSM Enabled defaults are preserved to **guarantee a safe POST without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g. `C:\JSV10\`), and prefer running **`FLASH_WINDOWS_JSV10_BIOS_ONLY.bat`** to flash only the upper 8MB without touching the stock IFD/ME—lowest risk and includes automatic read-back verification.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the folder to a **short ASCII-only path** (e.g. `C:\JSV10\`).
2. Right-click **`FLASH_WINDOWS_JSV10_BIOS_ONLY.bat`** → **Run as Administrator**.
3. Follow the prompt to enter **`1`** (Sweet-Spot Default) or **`2`** (Stock Default), verify the board info and enter **`Y`**; the script first backs up your current BIOS as `BACKUP_BIOS_PRE_JSV10.BIN` (verifying `8,388,608` bytes), then writes the firmware (press **`Y`** when FPT prompts) and performs automatic read-back verification.
   * To flash the full 16MB chip, use `FLASH_WINDOWS_JSV10_FULL.bat`; under DOS, boot into FreeDOS and run `X_JSV10.bat`.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After flashing and rebooting, **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then press **`F4`** to Save & Exit).
2. By default, voltage offsets start safely at **`0 mV`**. Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup → OverClocking Feature`) to tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Beginner Recommended Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for turbo unlock and voltage control |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (Auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a ratio manually to cap temp/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Prefix`) | `50` ~ `65` / **`[-]`** | Start stress testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Prefix`) | `35` ~ `45` / **`[-]`** | Avoid undervolting too aggressively with large RAM to prevent WHEA errors (`5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache & IMC stability under heavy large-RAM loads |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Probes `0x80000310` before applying; safely skipped if locked on retail stepping |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2 state / Disabled / Disabled`, default) | Prevents voltage droop freezes during light-to-heavy load transitions under heavy undervolting |

> [!WARNING]
> **Must-Read Before Undervolting: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (negative, pre-set in this firmware)!** Never change it to `[+]` (the engine safely skips positive offsets); valid undervolt range for `A134C001` v4 is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Bypass & Verify

1. After booting into Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → Run as Administrator, and press **`Y`** to enable the Microsoft-signed microcode bypass (**NEVER delete `System32\mcupdate_GenuineIntel.dll` directly**, or Windows 11 24H2/25H2 will enter an Automatic Repair BSOD loop).
2. This build includes native `PciBus` ReBAR—**no need to run `ReBarState.exe`**. After rebooting, check CPU-Z / HWiNFO / GPU-Z to confirm all-core turbo unlock, undervolt, and `Resizable BAR = Enabled`.

---

## ❓ FAQ & Rollback

**Q: What if the screen stays black after flashing or an older GPU shows no display?**  
A: The Sweet-Spot Default variant disables CSM (pure UEFI) by default. If you use an older/mining GPU without UEFI GOP support, re-flash **`[2]` Stock Default (`JSV10ZH_DEF_8M.bin`)**, or temporarily boot with a GOP-capable GPU to enable `CSM 兼容支持` (`CSM Support`) in BIOS.

**Q: Why is there no separate `Re-Size BAR` option under "大于 4G 地址解码" (`Above 4G Decoding`) in the BIOS menu?**  
A: This is **by design**, not an omission! The stock menu structure of this board reserves no standalone ReBAR control. This firmware binds native ReBAR directly to **`大于 4G 地址解码`** (enabled by default, noted in the right-pane help text): leaving it Enabled automatically enables ReBAR; to disable ReBAR, simply set `大于 4G 地址解码` to `禁用` (`Disabled`).

**Q: How to troubleshoot if GPU-Z still shows `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` to Load Optimized Defaults and `F4` to Save after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) is Enabled and `CSM` is Disabled in BIOS (no `ReBarState.exe` needed on this build);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock base BIOS?**  
A:
* **Restore pre-flash backup** (recommended): In an Administrator terminal inside a short ASCII-only directory, run `fptw64.exe -f BACKUP_BIOS_PRE_JSV10.BIN -bios`.
* **Restore stock 16MB base image**: Copy [`bak/jingsha_x99_orig.bin`](bak/jingsha_x99_orig.bin) to the current directory and run `fptw64.exe -f jingsha_x99_orig.bin` as Administrator.
* **Restore Win11 stock microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** for one-click restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Mod Technical Details</summary>

Deeply customized from the JINGSHA `X99 V1.0` stock 2023 new-revision base image `jingsha_x99_orig.bin` (`$FID = KLX99018`, SMBIOS `X99-D3 / 1.0`, 2023-04-21) (all FV/FFS checksums, LZMA stream round-trips, zero-missing-glyph SimSun 16px bitmap font, 4-store defaults sync, `audit-ffs`, and byte-for-byte stock IFD/ME verification completed):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS)**
   * The lower 8MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of both `JSV10ZH.ROM` and `JSV10ZH_DEF.ROM` is byte-for-byte identical to [`bak/jingsha_x99_orig.bin`](bak/jingsha_x99_orig.bin);
   * `AMITSE.efi` top/bottom banners updated to `SnowMod-X99BIOS` (preserving `%04x` / `%x.%02x.%04x` format specifiers with recalculated PE CheckSum), preserving the stock boot Splash Logo (`7BB28B99`);
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) updates Type 0 (`SnowMod-JSV1010-V2` / `12/11/2026`), Type 1, Type 2 Version (`V1.0 / SnowMod-V2`), and the first Type 11 OEM string at `ReadyToBoot`, **strictly preserving Type 2 stock board manufacturer and product name**.
2. **Chinese–English Reference & Annotation Menu + SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` modules while keeping the `x-UEFI-AMI` language pack byte-for-byte intact; the first line of the right-pane help retains `[Original English Name]` with `[本固件]` practical notes;
   * Built a **914-glyph** (103 narrow + 811 wide glyphs) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, 0 glossary blacklist hits, and 100% format-specifier match**.
3. **`A134C001` v5 Dynamic Turbo Unlock + Independent IA/CLR/SA Undervolt + `PpmInitialize` 3-Site Patch**
   * Injected the `A134C001` v5 driver + `Js8d3MpAll` (`425CA10D`, `7,794 B`, supporting single-socket skip and dual-socket Socket 1 sync) tailored to this board's `IntelSetup` (total size **`0x17CB`** bytes: `OverClocking Feature = 0x161E`, `PL1/PL2 = 0x13B5/0x13BC`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset/Prefix = 0x1644/0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset/Prefix = 0x167F/0x1681`, `Uncore (SA) = 0x1684/0x1686`, `CLR Min Ratio = 0x17A7`), supporting dynamic turbo unlock, IFR PL1/PL2 readback, and independent IA / CLR / SA `[-]` negative offsets (`5–110 mV`, `5 mV` steps)—all passing `audit_dxe_driver.py audit-ffs`;
   * Applied the 3-site safety patch to **`PpmInitialize (3FFCAE95)`** with recalculated PE OptionalHeader `CheckSum` to prevent `ExitPmAuth` from locking power limits and PCU CSRs.
4. **Hidden OC & Memory Timings Menu Unlock (`$SPF` `+15` Exact Shift)**
   * Removed `SUPPRESS_IF` restrictions under Xeon E5 for `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`;
   * Inserted a 15-byte `EFI_IFR_REF` (`0x0081 Memory Timings & Voltage Override`) entry inside `Memory Configuration (0x0004)` and shifted all `Platform` IFR offsets (`>= 0x221A6`) inside `$SPF (FE612B72)` by exactly `+15` bytes.
   * **`SnowMod-JSV1010-V2` Fix Note**: Synced `Platform` FormSet package length at `$SPF + 0x78318` (`206924 → 206939`, `+15`), fixed `A134C001` little-endian `DEPEX`, normalized PAD GUIDs, and aligned `FV_MAIN` `17088572` to 16 bytes.
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible, `MPDT` Preserved)**
   * Removed 3 `0x000306F2` microcode entries (`0x3A`/`0xF05`/`0x49`) and compacted upward, preserving `0x0406F0`/`0x0306F1`/`0x0306F4`/`0x0306F3` and **E5 v4 `0x0406F1 rev 0x0B000021`**, while keeping the trailing `MPDT` and all non-microcode `FIT` entries intact.
6. **Native `PciBus` Resizable BAR Engine (Path B: Linked to `大于 4G 地址解码` / `Above 4G Decoding`)**
   * The stock `PciBus (3C1DE39F)` lacks the PCIe ExtCap `0x15` branch; integrated the sibling `KLX99017` (`Jingsha-X99-8D3`, `Setup=0x70`, `Above 4G = Setup[0x39]`) and verified policy read offsets via `capstone` disassembly;
   * Enables `Above 4G` and disables `CSM` out of the box after clearing CMOS, enabling native ReBAR in OS without running `ReBarState.exe`.
7. **Full 4-Store Defaults Sync + `_DEF` Stock-Defaults Variant**
   * Synchronized NVRAM `StdDefaults`, `9221315B`, `FE612B72 ($SPF)` (including `ndef > 0` trailing `DefaultId=0/1` entries), and `Setup/Platform IFR` (including explicit `EFI_IFR_DEFAULT 0x5B` for `CSM/Storage/Video`): `Above 4G Decoding = Enabled` (`0x0039=1`, linked to native ReBAR), `CSM Support = Disabled` (`0x0063=0`), `Storage/Video/Other PCI OpROM = UEFI` (`0x0069/0x006A/0x006B=1`), `ACPI Sleep State = Suspend Disabled` (`0x002A=0`), `OverClocking Feature = Enabled` (`0x161E=1`), `Overclocking Lock = Disable` (inverted logic `RAW=1`, `0x13DC=1`), `CPU C State = Enable` (`0x0069=1`), `Package C State limit = C2` (`0x006C=1`), `CPU C3/C6 = Disable` (`0x006D/0x006E=0`), `PCH DMI ASPM = Disabled` (`0x01B5=0`), `PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`), `MemTest = Disable` (`0x11EF=0`), `Command Timing = Auto` (`0x1245=0`), `Bi-directional PROCHOT# = Bidirectional` (`0x13A7=2`), `IA/CLR/SA Offset Prefix = [-]`;
   * **`JSV10ZH_DEF_8M.bin` / `JSV10ZH_DEF.ROM`**: Retains all modded features and localized font, restoring only the 4-store defaults above back to stock defaults.

</details>

<details>
<summary>📦 Click to expand: Directory File List & MD5 / SHA-256 Checksums</summary>

```text
Jingsha-X99-V1.0/
├─ JSV10ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME)
├─ JSV10ZH_DEF_8M.bin                   # Stock-default 8MB BIOS region (keeps stock defaults, legacy GPU compatible)
├─ JSV10ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ JSV10ZH_DEF.ROM                      # Stock-default 16MB full image (keeps stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_JSV10_BIOS_ONLY.bat    # Windows primary: elevate + backup + flash 8MB BIOS region only + read-back verify
├─ FLASH_WINDOWS_JSV10_FULL.bat         # Windows fallback: elevate + backup + full 16MB flash
├─ X_JSV10.bat / X_JSV10_NOBACKUP.bat   # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ bak/
   └─ jingsha_x99_orig.bin                 # Stock 16MB base image ($FID = KLX99018)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`JSV10ZH_8M.bin`** | `8,388,608` | Modded 8MB pure BIOS region (`0x800000–0xFFFFFF`, primary for Windows `-bios`) | `3e6785ac1776380c57a6b0089282411e` | `4dd1c42c45bbd8ebaff7e0d2fa6fa2f920cf9930ecd5dec5e3fa2e160ced6480` |
| **`JSV10ZH_DEF_8M.bin`** | `8,388,608` | Stock-default 8MB pure BIOS region (stock defaults kept, legacy/non-GOP GPU compatible) | `94cdf4d05da955ddd4be414231bb92ef` | `f47edf4f7c303e0329dcf530d513b73224240c8046763cddb0dc02b2de85039a` |
| **`JSV10ZH.ROM`** | `16,777,216` | Modded 16MB full image (lower 8MB IFD/ME byte-for-byte identical to stock) | `da7cd43c4707a12714ed82c648cc9cf8` | `ce19a6daa42929053b4c6a93773963eb033a2e9c5669bf8694939736cc34a4f5` |
| **`JSV10ZH_DEF.ROM`** | `16,777,216` | Stock-default 16MB full image (lower 8MB stock IFD/ME, stock defaults kept, legacy GPU compatible) | `f8b71857be6b18be9ce382b1fe84d9e0` | `92891772768b2e2992bc9fd4a4c5bfadfd1b9fbb7d3c767981a7404fda00d6f4` |
| [`bak/jingsha_x99_orig.bin`](bak/jingsha_x99_orig.bin) | `16,777,216` | Stock 16MB base image (`KLX99018`, 2023-04-21) | `317f4f488b2a55b13beba918e4932970` | `75e969fe379af247292e9537aff5d4d007619b9061222f3344d5ee1f60690a1b` |

</details>
