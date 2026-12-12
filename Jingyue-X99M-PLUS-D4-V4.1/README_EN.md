# JGINYUE X99M-PLUS D4 V4.1 (Custom BIOS)

> **Supported Motherboard**: JGINYUE X99M-PLUS D4 V4.1 (Single-Socket LGA2011-3 DDR4, 16MB SPI chip, `$FID = X9MP2009`) ｜ **Verification Status**: ⚠️ Untested on real hardware  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/X99M-PLUS-D4-V4.1-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the non-turbo-unlocked stock base image `JGINYUE_X99M.bin` inside the official JGINYUE `X99M PLUS D4 (V4.1)` package [`7d8c4a8dedd8d77737d4b052ae1eef.rar`](https://www.jginyue.com.cn/index/Article/show/cat_id/48/id/70) (`$FID = X9MP2009`, SMBIOS `JGINYUE / X99M / 06/15/2022`), fully preserving the stock IFD/ME, hardware drivers, and original motherboard model strings. Designed to be **tool-free and ready out of the box**: once flashed, you can directly tune independent IA/CLR/SA 3-rail undervolting and all-core turbo unlock in the BIOS Chinese–English reference & annotation menu, with native Resizable BAR support included.

---

## ✨ What This Mod Brings

* **Player-Focused Chinese–English Reference & Annotation Menu**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right pane for reference, and `[本固件]` practical effect notes added to key options; embeds a `SimSun 16px` bitmap font with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolt**: No external EFI driver needed—built-in `A134C001` v5 engine (paired with the 3-site `PpmInitialize` safety patch preventing power limit and ratio lockouts). Tune Core (IA), Cache/Ring (CLR), and Uncore/System Agent (SA) negative voltage offsets (`5–110 mV`) and power limits/ratios directly in BIOS, starting safely at `0 mV` by default; E5 v4 CPUs also work drop-in.
* **Built-In Native ReBAR (Single-Toggle Linked, Tool-Free)**: Transplants the sibling `X9MP2009` native ReBAR `PciBus` and links it to **`大于 4G 地址解码` (`Above 4G Decoding`)**, active out of the box after clearing CMOS—**no need to run `ReBarState.exe`** (having no standalone ReBAR option in the BIOS menu is by design).
* **Hidden Menus Unlocked + Out-of-the-Box Stability Tuning**: Unlocks `超频设置` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), `XE 倍频限制` (`XE Ratio Limit`), (and `内存时序与电压手动调节` / `Memory Timings & Voltage Override`); tunes C-States by default (Package C2 limit, C3/C6 disabled), disables PCIe ASPM/L1 power saving, and disables MemTest for fast boot, reducing undervolt idle freezes and GPU drop-outs.
* **Win11 Anti-BSOD Microcode Toggle Included**: Bundled with a Microsoft-signed microcode bypass script, fully compatible with Windows 11 24H2 / 25H2.

---

## ⚠️ Must-Read Before Flashing (3 Red Lines)

> [!CAUTION]
> 1. **Verify Board Model & Untested Notice**: This firmware is **strictly for JGINYUE X99M-PLUS D4 V4.1 (`$FID = X9MP2009`)**; for the later **V5.X (`$FID = X9MP2014`)**, please use [`Jingyue-X99M-PLUS-D4-V5.X/`](../Jingyue-X99M-PLUS-D4-V5.X/README.md)—never cross-flash! This firmware is **⚠️ untested on real hardware** (all FV/FFS checksums, LZMA round-trips, bitmap font checks, 4-store defaults sync, byte-for-byte stock IFD/ME verification, and DXE audits have passed, awaiting real-hardware feedback). Always keep a backup and have an SPI programmer ready before your first flash.
> 2. **Pick the Right Variant Before Flashing (Script Prompts You to Choose 1 of 2)**:
>    * Choose **`[1]` Sweet-Spot Default (`甜点默认版`)** (`MD4V41ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, pick this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock Default (`原版默认版`)** (`MD4V41ZH_DEF_8M.bin`): **For legacy GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! All modded features are included, except stock CSM Enabled defaults are preserved to **guarantee a safe POST without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g. `C:\MD4V41\`), and prefer running **`FLASH_WINDOWS_MD4V41_BIOS_ONLY.bat`** to flash only the upper 8MB without touching the stock IFD/ME—lowest risk and includes automatic read-back verification.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the folder to a **short ASCII-only path** (e.g. `C:\MD4V41\`).
2. Right-click **`FLASH_WINDOWS_MD4V41_BIOS_ONLY.bat`** → **Run as Administrator**.
3. Follow the prompt to enter **`1`** (Sweet-Spot Default) or **`2`** (Stock Default), verify the board info and enter **`Y`**; the script first backs up your current BIOS as `BACKUP_BIOS_PRE_MD4V41.BIN` (verifying `8,388,608` bytes), then writes the firmware (press **`Y`** when FPT prompts) and performs automatic read-back verification.
   * To flash the full 16MB chip, use `FLASH_WINDOWS_MD4V41_FULL.bat`; under DOS, boot into FreeDOS and run `X_MD4V41.bat`.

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
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Probes `0x80000310` before applying; safely skipped if locked on retail stepping (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2 state / Disabled / Disabled`, default) | Prevents voltage droop freezes during light-to-heavy load transitions under heavy undervolting |

> [!WARNING]
> **Must-Read Before Undervolting: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (negative, pre-set in this firmware)!** Never change it to `[+]` (the engine safely skips positive offsets); valid undervolt range for `A134C001` v5 is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Bypass & Verify

1. After booting into Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → Run as Administrator, and press **`Y`** to enable the Microsoft-signed microcode bypass (**NEVER delete `System32\mcupdate_GenuineIntel.dll` directly**, or Windows 11 24H2/25H2 will enter an Automatic Repair BSOD loop).
2. This build includes native `PciBus` ReBAR—**no need to run `ReBarState.exe`**. After rebooting, check CPU-Z / HWiNFO / GPU-Z to confirm all-core turbo unlock, undervolt, and `Resizable BAR = Enabled`.

---

## ❓ FAQ & Rollback

**Q: What if the screen stays black after flashing or an older GPU shows no display?**  
A: The Sweet-Spot Default variant disables CSM (pure UEFI) by default. If you use an older/mining GPU without UEFI GOP support, re-flash **`[2]` Stock Default (`MD4V41ZH_DEF_8M.bin`)**, or temporarily boot with a GOP-capable GPU to enable `CSM 兼容支持` (`CSM Support`) in BIOS.

**Q: Why is there no separate `Re-Size BAR` option under "大于 4G 地址解码" (`Above 4G Decoding`) in the BIOS menu?**  
A: This is **by design**, not an omission! The stock `JGINYUE_X99M.bin` (`X9MP2009`) menu structure reserves no standalone ReBAR control, so under `高级 → PCI 子系统设置` (`Advanced → PCI Subsystem Settings`), `大于 4G 地址解码` is immediately followed by `SR-IOV 虚拟化支持` (`SR-IOV Support`). This firmware binds native ReBAR directly to **`大于 4G 地址解码`** (enabled by default, noted in the right-pane help text): leaving it Enabled automatically enables ReBAR; to disable ReBAR, simply set `大于 4G 地址解码` to `禁用` (`Disabled`).

**Q: How to troubleshoot if GPU-Z still shows `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` to Load Optimized Defaults and `F4` to Save after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) is Enabled and `CSM` is Disabled in BIOS (no `ReBarState.exe` needed on this build);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock base BIOS?**  
A:
* **Restore pre-flash backup** (recommended): In an Administrator terminal inside a short ASCII-only directory, run `fptw64.exe -f BACKUP_BIOS_PRE_MD4V41.BIN -bios`.
* **Restore stock 16MB base image**: Copy [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) to the current directory and run `fptw64.exe -f JGINYUE_X99M.bin` as Administrator.
* **Restore Win11 stock microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** for one-click restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Mod Technical Details</summary>

Deeply customized from the non-turbo-unlocked stock base image `JGINYUE_X99M.bin` inside the official JGINYUE `X99M PLUS D4 (V4.1)` package [`7d8c4a8dedd8d77737d4b052ae1eef.rar`](https://www.jginyue.com.cn/index/Article/show/cat_id/48/id/70) (`$FID = X9MP2009`, SMBIOS `JGINYUE / X99M / 06/15/2022`) (all FV/FFS checksums, LZMA stream round-trips, zero-missing-glyph SimSun 16px bitmap font, 4-store defaults sync, `audit-ffs`, and byte-for-byte stock IFD/ME verification completed):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS)**
   * The lower 8MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of both `MD4V41ZH.ROM` and `MD4V41ZH_DEF.ROM` is byte-for-byte identical to [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin);
   * `AMITSE.efi` top/bottom banners updated to `SnowMod-X99BIOS` (preserving `%04x` / `%x.%02x.%04x` format specifiers with recalculated PE CheckSum), preserving the stock boot Splash Logo (`7BB28B99`);
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) updates Type 0 (`SnowMod-MD4V41-V11` / `12/11/2026`), Type 1, Type 2 Version (`V4.1 / SnowMod-V11`), and the first Type 11 OEM string at `ReadyToBoot`, **strictly preserving Type 2 stock board manufacturer and product name**.
2. **Chinese–English Reference & Annotation Menu + SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` modules while keeping the `x-UEFI-AMI` language pack byte-for-byte intact; the first line of the right-pane help retains `[Original English Name]` with `[本固件]` practical notes;
   * Built a **910-glyph** (103 narrow + 807 wide glyphs) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, 0 glossary blacklist hits, and 100% format-specifier match**.
3. **`A134C001` v5 Dynamic Turbo Unlock + Independent IA/CLR/SA Undervolt + `PpmInitialize` 3-Site Patch**
   * Injected the `A134C001` v5 driver (`11,264 B` PE) tailored to this board's `IntelSetup` (total size **`0x17CB`** bytes: `OverClocking Feature = 0x161E`, `PL1/PL2 = 0x13B5/0x13BC`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset/Prefix = 0x1644/0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset/Prefix = 0x167F/0x1681`, `Uncore (SA) = 0x1684/0x1686`, `CLR Min Ratio = 0x17A7`), supporting dynamic turbo unlock, IFR PL1/PL2 readback + PCU CSR `0x0A0040E8/EC` sync, and independent IA / CLR / SA `[-]` negative offsets (`5–110 mV`, `5 mV` steps);
   * Applied the 3-site safety patch to **`PpmInitialize (3FFCAE95)`** with recalculated PE OptionalHeader `CheckSum` to prevent `ExitPmAuth` from locking power limits and PCU CSRs.
4. **Hidden OC & Memory Timings Menu Unlock (`$SPF` `+15` Exact Shift)**
   * Removed `SUPPRESS_IF` restrictions under Xeon E5 for `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`;
   * Inserted a 15-byte `EFI_IFR_REF` (`0x0081 Memory Timings & Voltage Override`) entry inside `Memory Configuration (0x0004)` and shifted all **`2,110`** `Platform` IFR offsets (`>= 0x22214`) inside `$SPF (FE612B72)` by exactly `+15` bytes.
   * **`SnowMod-MD4V41-V11` Fix Note**: Synced `Platform` FormSet package length at `$SPF + 0x7AB98` (`207019 → 207034`, `+15`), fixed `A134C001` little-endian `DEPEX`, normalized PAD GUIDs, and aligned `FV_MAIN` `17088572` to 16 bytes.
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible, `MPDT` Preserved)**
   * Removed only Haswell-EP `0x000306F2 rev 0x3D` from `FV[2]` `17088572`, compacted upward preserving `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B000038`**, while keeping the trailing `MPDT` and all non-microcode `FIT` entries intact (preserving the stock convention `FIT[0].C_V = 0`).
6. **Transplanted Sibling Native `PciBus` Resizable BAR Engine (Path B: Linked to `大于 4G 地址解码` / `Above 4G Decoding`)**
   * The stock `PciBus (3C1DE39F)` lacks the PCIe ExtCap `0x15` branch; transplanted the verified relocated native ReBAR `PciBus` from the sibling `X9MP2009` (`Jingyue-X99M-PLUS-D3-V4.1`) (`GetPolicy` relocated for `Setup` size `0x7D`, binding the ReBAR policy byte directly to `Setup[0x47] Above 4G Decoding`);
   * Enables `Above 4G` and disables `CSM` out of the box after clearing CMOS, enabling native ReBAR in OS without running `ReBarState.exe`.
7. **Full 4-Store Defaults Sync + `_DEF` Stock-Defaults Variant**
   * Synchronized `FV[0] StdDefaults`, `9221315B`, `FE612B72 ($SPF)` (including `ndef > 0` trailing `DefaultId=0/1` entries), and `Setup/Platform IFR` (including explicit `EFI_IFR_DEFAULT 0x5B` for `CSM/Storage/Video`): `Above 4G Decoding = Enabled` (`0x0047=1`, linked to native ReBAR), `CSM Support = Disabled` (`0x0073=0`), `Storage/Video/Other PCI OpROM = UEFI` (`0x0079/0x007A/0x007B=1`), `ACPI Sleep State = Suspend Disabled` (`0x002A=0`), `OverClocking Feature = Enabled` (`0x161E=1`), `Overclocking Lock = Disable` (inverted logic `RAW=1`, `0x13DC=1`), `CPU C State = Enable` (`0x0069=1`), `Package C State limit = C2` (`0x006C=1`), `CPU C3/C6 = Disable` (`0x006D/0x006E=0`), `PCH DMI ASPM = Disabled` (`0x01B5=0`), `PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`), `MemTest = Disable` (`0x11EF=0`), `Command Timing = Auto` (`0x1245=0`), `Bi-directional PROCHOT# = Bidirectional` (`0x13A7=2`), `IA/CLR/SA Offset Prefix = [-]`;
   * **`MD4V41ZH_DEF_8M.bin` / `MD4V41ZH_DEF.ROM`**: Retains all modded features and localized font, restoring only the 4-store defaults above back to stock defaults.

</details>

<details>
<summary>📦 Click to expand: Directory File List & MD5 / SHA-256 Checksums</summary>

```text
Jingyue-X99M-PLUS-D4-V4.1/
├─ MD4V41ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME)
├─ MD4V41ZH_DEF_8M.bin                   # Stock-default 8MB BIOS region (keeps stock defaults, legacy GPU compatible)
├─ MD4V41ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ MD4V41ZH_DEF.ROM                      # Stock-default 16MB full image (keeps stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_MD4V41_BIOS_ONLY.bat    # Windows primary: elevate + backup + flash 8MB BIOS region only + read-back verify
├─ FLASH_WINDOWS_MD4V41_FULL.bat         # Windows fallback: elevate + backup + full 16MB flash
├─ X_MD4V41.bat / X_MD4V41_NOBACKUP.bat   # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ bak/
   └─ JGINYUE_X99M.bin                 # Stock 16MB base image ($FID = X9MP2009)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`MD4V41ZH_8M.bin`** | `8,388,608` | Modded 8MB pure BIOS region (`0x800000–0xFFFFFF`, primary for Windows `-bios`) | `01c7abf4c43aec9019913796c7408140` | `fce077ba0d80d09c1641e469878431d195c82d1e725a3c9b2cec649b50b2b73e` |
| **`MD4V41ZH_DEF_8M.bin`** | `8,388,608` | Stock-default 8MB pure BIOS region (stock defaults kept, legacy/non-GOP GPU compatible) | `1f19f55af0186d9b9d9d7bde3dd1ca13` | `2a3324abdb75f8e80a173c866dd5ebd7052b1a28ab1792e63f5a0d37e9b344d6` |
| **`MD4V41ZH.ROM`** | `16,777,216` | Modded 16MB full image (lower 8MB IFD/ME byte-for-byte identical to stock) | `9ca1d781255688f9e1821053806c1a5b` | `c121f41d76e955841b41d6bbf55fbb8c503dbe506b6ec2a92096fe606f63e76f` |
| **`MD4V41ZH_DEF.ROM`** | `16,777,216` | Stock-default 16MB full image (lower 8MB stock IFD/ME, stock defaults kept, legacy GPU compatible) | `26b6f36015b778c8f01b632b619c28f6` | `41aa50e989bd7dded56d19e548c44469aae4fceeb1d44cbf90a6787efbcb6df9` |
| [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) | `16,777,216` | Stock 16MB base image (`X9MP2009`, 2022-06-15) | `1f7e630b4ffb5c9d8c18561857261495` | `30c2072cd3be9c2aa9fd2fad1d81d6f3c8c6f6620e157731a52d4d5ce08950f9` |

</details>
