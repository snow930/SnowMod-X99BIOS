# JGINYUE X99M-H D3 (Custom BIOS)

> **Supported Motherboard**: JGINYUE X99M-H D3 (LGA2011-3 DDR3, 16MB SPI chip, `$FID = X99H8816`) ｜ **Verification Status**: ⚠️ Untested on real hardware  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/X99M-H-D3-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the stock restore base image `X99MHD3HY.rom` inside the official JGINYUE `X99M-H D3` package (2023-08-28) (`$FID = X99H8816`, SMBIOS `JGINYUE / X99M-H D3`, 2023-07-21), fully preserving the stock IFD/ME, hardware drivers, and original motherboard model strings. Designed to be **tool-free and ready out of the box**: once flashed, you can directly tune IA/CLR/SA 3-rail undervolting and all-core turbo unlock in the BIOS Chinese–English reference & annotation menu, with native Resizable BAR support included.

---

## ✨ What This Mod Brings

* **Player-Focused Chinese–English Reference & Annotation Menu**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right pane for reference, and `[本固件]` practical effect notes added to key options; embeds a `SimSun 16px` bitmap font with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolt**: No external EFI driver needed—built-in `A134C001` v5 engine (paired with the 3-site `PpmInitialize` safety patch preventing power limit and ratio lockouts). Tune Core (IA), Cache/Ring (CLR), and Uncore (SA) negative voltage offsets (`5–110 mV`, `5 mV` steps) and power limits/ratios directly in BIOS, starting safely at `0 mV` by default; E5 v4 CPUs also work drop-in.
* **Built-In Native ReBAR (Single-Toggle Linked, Tool-Free)**: Integrates a native ReBAR `PciBus` relocated via `capstone` disassembly (`+0x16` exact shift across all 33 `Setup[0x6C]` policy reads, bound to `Above 4G = Setup[0x34]`), linked to **`大于 4G 地址解码` (`Above 4G Decoding`)**, active out of the box after clearing CMOS—**no need to run `ReBarState.exe`** (having no standalone ReBAR option in the BIOS menu is by design).
* **Hidden Menus Unlocked + Out-of-the-Box Stability Tuning**: Unlocks `超频设置` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), `XE 倍频限制` (`XE Ratio Limit`), (and `内存时序与电压手动调节` / `Memory Timings & Voltage Override`); tunes C-States by default (Package C2 limit, C3/C6 disabled), disables PCIe ASPM/L1 power saving, and disables MemTest for fast boot, reducing undervolt idle freezes and GPU drop-outs.
* **Win11 Anti-BSOD Microcode Toggle Included**: Bundled with a Microsoft-signed microcode bypass script, fully compatible with Windows 11 24H2 / 25H2.

---

## ⚠️ Must-Read Before Flashing (3 Red Lines)

> [!CAUTION]
> 1. **Verify Board Model & Untested Notice**: This firmware is **⚠️ untested on real hardware** (all FV/FFS checksums, LZMA round-trips, bitmap font checks, 4-store defaults sync, byte-for-byte stock IFD/ME verification, and `audit-ffs` DXE audits have passed, awaiting real-hardware feedback). Always keep a backup and have an SPI programmer ready before your first flash.
> 2. **Pick the Right Variant Before Flashing (Script Prompts You to Choose 1 of 2)**:
>    * Choose **`[1]` Sweet-Spot Default (`甜点默认版`)** (`MHD3ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, pick this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock Default (`原版默认版`)** (`MHD3ZH_DEF_8M.bin`): **For legacy GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! All modded features are included, except stock CSM Enabled defaults are preserved to **guarantee a safe POST without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g. `C:\MHD3\`), and prefer running **`FLASH_WINDOWS_MHD3_BIOS_ONLY.bat`** to flash only the upper 8MB without touching the stock IFD/ME—lowest risk and includes automatic read-back verification.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the folder to a **short ASCII-only path** (e.g. `C:\MHD3\`).
2. Right-click **`FLASH_WINDOWS_MHD3_BIOS_ONLY.bat`** → **Run as Administrator**.
3. Follow the prompt to enter **`1`** (Sweet-Spot Default) or **`2`** (Stock Default), verify the board info and enter **`Y`**; the script first backs up your current BIOS as `BACKUP_BIOS_PRE_MHD3.BIN` (verifying `8,388,608` bytes), then writes the firmware (press **`Y`** when FPT prompts) and performs automatic read-back verification.
   * To flash the full 16MB chip, use `FLASH_WINDOWS_MHD3_FULL.bat`; under DOS, boot into FreeDOS and run `X_MHD3.bat`.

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
A: The Sweet-Spot Default variant disables CSM (pure UEFI) by default. If you use an older/mining GPU without UEFI GOP support, re-flash **`[2]` Stock Default (`MHD3ZH_DEF_8M.bin`)**, or temporarily boot with a GOP-capable GPU to enable `CSM 兼容支持` (`CSM Support`) in BIOS.

**Q: Why is there no separate `Re-Size BAR` option under "大于 4G 地址解码" (`Above 4G Decoding`) in the BIOS menu?**  
A: This is **by design**, not an omission! The stock menu structure of this board reserves no standalone ReBAR control. This firmware binds native ReBAR directly to **`大于 4G 地址解码`** (enabled by default, noted in the right-pane help text): leaving it Enabled automatically enables ReBAR; to disable ReBAR, simply set `大于 4G 地址解码` to `禁用` (`Disabled`).

**Q: How to troubleshoot if GPU-Z still shows `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` to Load Optimized Defaults and `F4` to Save after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) is Enabled and `CSM` is Disabled in BIOS (no `ReBarState.exe` needed on this build);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock base BIOS?**  
A:
* **Restore pre-flash backup** (recommended): In an Administrator terminal inside a short ASCII-only directory, run `fptw64.exe -f BACKUP_BIOS_PRE_MHD3.BIN -bios`.
* **Restore stock 16MB base image**: Copy [`bak/X99MHD3HY.rom`](bak/X99MHD3HY.rom) to the current directory and run `fptw64.exe -f X99MHD3HY.rom` as Administrator.
* **Restore Win11 stock microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** for one-click restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Mod Technical Details</summary>

Deeply customized from the stock restore base image `X99MHD3HY.rom` inside the official JGINYUE `X99M-H D3` package (2023-08-28) (`$FID = X99H8816`, SMBIOS `JGINYUE / X99M-H D3`, 2023-07-21) (all FV/FFS checksums, LZMA stream round-trips, zero-missing-glyph SimSun 16px bitmap font, 4-store defaults sync, `audit-ffs`, and byte-for-byte stock IFD/ME verification completed):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS)**
   * The lower 8MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of both `MHD3ZH.ROM` and `MHD3ZH_DEF.ROM` is byte-for-byte identical to [`bak/X99MHD3HY.rom`](bak/X99MHD3HY.rom);
   * `AMITSE.efi` top/bottom banners updated to `SnowMod-X99BIOS` (preserving `%04x` / `%x.%02x.%04x` format specifiers with recalculated PE CheckSum), preserving the stock boot Splash Logo (`7BB28B99`);
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) updates Type 0 (`SnowMod-MHD3-10` / `12/08/2026`), Type 1, Type 2 Version (`V1.0 / SnowMod-V10`), and the first Type 11 OEM string at `ReadyToBoot`, **strictly preserving Type 2 stock board manufacturer and product name**.
2. **Chinese–English Reference & Annotation Menu + SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` modules while keeping the `x-UEFI-AMI` language pack byte-for-byte intact; the first line of the right-pane help retains `[Original English Name]` with `[本固件]` practical notes;
   * Built a **903-glyph** (103 narrow + 800 wide glyphs) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, 0 glossary blacklist hits, and 100% format-specifier match**.
3. **`A134C001` v5 Dynamic Turbo Unlock + Independent IA/CLR/SA Undervolt + `PpmInitialize` 3-Site Patch**
   * Injected the `A134C001` v5 driver tailored to this board's `IntelSetup` (total size **`0x17A4`** bytes: `OverClocking Feature = 0x15F8`, `PL1/PL2 = 0x138F/0x1396`, `Core Max OC Ratio = 0x161A`, `Core Voltage Offset/Prefix = 0x161E/0x1620`, `CLR Max OC Ratio = 0x1655`, `CLR Voltage Offset/Prefix = 0x1659/0x165B`, `Uncore (SA) = 0x165E/0x1660`, `CLR Min Ratio = 0x1780`), supporting dynamic turbo unlock, IFR PL1/PL2 readback, and independent IA / CLR / SA `[-]` negative offsets (`5–110 mV`, `5 mV` steps)—all passing `audit_dxe_driver.py audit-ffs`;
   * Applied the 3-site safety patch to **`PpmInitialize (3FFCAE95)`** with recalculated PE OptionalHeader `CheckSum` to prevent `ExitPmAuth` from locking power limits and PCU CSRs.
4. **Hidden OC Menus Unlocked (Memory Timings Exposed by Stock)**
   * Removed `SUPPRESS_IF` restrictions under Xeon E5 for `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`;
   * `Memory Timings & Voltage Override (0x0081)` is already natively exposed in this board's stock firmware, so **no 15-byte `EFI_IFR_REF` was inserted**, and `$SPF (FE612B72)` only synchronizes defaults with no pointer shifting required.
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible, `MPDT` Preserved)**
   * Removed only Haswell-EP `0x000306F2 rev 0x3D`, compacted upward preserving `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B00002E`**, while keeping the trailing `MPDT` and all non-microcode `FIT` entries intact.
6. **Native `PciBus` Resizable BAR Engine (Path B: Linked to `大于 4G 地址解码` / `Above 4G Decoding`)**
   * The stock `PciBus (3C1DE39F)` lacks the PCIe ExtCap `0x15` branch; integrated a native ReBAR `PciBus` relocated via `capstone` disassembly (`+0x16` exact shift across all 33 `Setup[0x6C]` policy reads, bound to `Above 4G = Setup[0x34]`) with policy read offsets verified via `capstone` disassembly;
   * Enables `Above 4G` and disables `CSM` out of the box after clearing CMOS, enabling native ReBAR in OS without running `ReBarState.exe`.
7. **Full 4-Store Defaults Sync + `_DEF` Stock-Defaults Variant**
   * Synchronized NVRAM `StdDefaults`, `9221315B`, `FE612B72 ($SPF)` (including `ndef > 0` trailing `DefaultId=0/1` entries), and `Setup/Platform IFR` (including explicit `EFI_IFR_DEFAULT 0x5B` for `CSM/Storage/Video`): `Above 4G Decoding = Enabled` (`0x0034=1`, linked to native ReBAR), `CSM Support = Disabled` (`0x005F=0`), `Storage/Video/Other PCI OpROM = UEFI` (`0x0065/0x0066/0x0067=1`), `ACPI Sleep State = Suspend Disabled` (`0x000A=0`), `OverClocking Feature = Enabled` (`0x15F8=1`), `Overclocking Lock = Disable` (inverted logic `RAW=1`, `0x13B6=1`), `CPU C State = Enable` (`0x0069=1`), `Package C State limit = C2` (`0x006C=1`), `CPU C3/C6 = Disable` (`0x006D/0x006E=0`), `PCH DMI ASPM = Disabled` (`0x01B5=0`), `PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`), `MemTest = Disable` (`0x11EF=0`), `Command Timing = Auto` (`0x1245=0`), `Bi-directional PROCHOT# = Bidirectional` (`0x1381=2`), `IA/CLR/SA Offset Prefix = [-]`;
   * **`MHD3ZH_DEF_8M.bin` / `MHD3ZH_DEF.ROM`**: Retains all modded features and localized font, restoring only the 4-store defaults above back to stock defaults.

</details>

<details>
<summary>📦 Click to expand: Directory File List & MD5 / SHA-256 Checksums</summary>

```text
Jingyue-X99M-H-D3/
├─ MHD3ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME)
├─ MHD3ZH_DEF_8M.bin                   # Stock-default 8MB BIOS region (keeps stock defaults, legacy GPU compatible)
├─ MHD3ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ MHD3ZH_DEF.ROM                      # Stock-default 16MB full image (keeps stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_MHD3_BIOS_ONLY.bat    # Windows primary: elevate + backup + flash 8MB BIOS region only + read-back verify
├─ FLASH_WINDOWS_MHD3_FULL.bat         # Windows fallback: elevate + backup + full 16MB flash
├─ X_MHD3.bat / X_MHD3_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # Chinese documentation
└─ bak/
   └─ X99MHD3HY.rom                 # Stock 16MB base image ($FID = X99H8816)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`MHD3ZH_8M.bin`** | `8,388,608` | Modded 8MB pure BIOS region (`0x800000–0xFFFFFF`, primary for Windows `-bios`) | `e14475c629766ac751741de86512c9c4` | `bcb889c57c92411da7a8b2ae05da43a8544f338eafaad5c33c730b3f00f95cbe` |
| **`MHD3ZH_DEF_8M.bin`** | `8,388,608` | Stock-default 8MB pure BIOS region (stock defaults kept, legacy/non-GOP GPU compatible) | `cec3666d242408c6c22cdd3c0e4f6332` | `b09cc00d08995d494efbe38b402397c6dea3b16cb328cefa842ee413efa9c83a` |
| **`MHD3ZH.ROM`** | `16,777,216` | Modded 16MB full image (lower 8MB IFD/ME byte-for-byte identical to stock) | `9be7ee9000d025b2b99d99fec0118aa9` | `d8605b96ea1226d0cd37778a9c48bb38995b475c4d24af2fb48a022af901e66f` |
| **`MHD3ZH_DEF.ROM`** | `16,777,216` | Stock-default 16MB full image (lower 8MB stock IFD/ME, stock defaults kept, legacy GPU compatible) | `8f4f79adf964e83f9ef21a0f2cbb7255` | `f8eaf52b32c42eeca096df1d4c41b2c55b4981332fb2f09c6d70fdb74a1fe2ac` |
| [`bak/X99MHD3HY.rom`](bak/X99MHD3HY.rom) | `16,777,216` | Stock 16MB base image (`X99H8816`, 2023-07-21) | `5f3bfb7187d40b02d8e5f153ff6031e2` | `e3cab48b1fdff2f75e9dedca973032c8064abbbf1b89a5b0bd150dd7dd2c4a29` |

</details>
