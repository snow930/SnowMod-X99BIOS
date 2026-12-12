# JGINYUE X99M GAMING D4 (Custom BIOS)

> **Supported Motherboard**: JGINYUE X99M GAMING D4 (LGA2011-3 DDR4, 16MB SPI chip, `$FID = X9MPA002`) ｜ **Verification Status**: ⚠️ Untested on real hardware  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/X99M-GAMING-D4-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the official JGINYUE `X99M GAMING D4` package `JGINYUE_X99M.bin` (`$FID = X9MPA002`, SMBIOS `JGINYUE / X99M GAMING D4 / V1.0 / MB-202410092024`, 2024-10-09), fully preserving the stock IFD/ME, hardware drivers, and original motherboard model strings. Designed to be **tool-free and ready out of the box**: once flashed, you can directly tune IA/CLR/SA 3-rail undervolting and all-core turbo unlock in the BIOS Chinese–English reference & annotation menu, with native Resizable BAR support included.

---

## ✨ What This Mod Brings

* **Player-Focused Chinese–English Reference & Annotation Menu**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right pane for reference, and `[本固件]` practical effect notes added to key options; embeds a `SimSun 16px` bitmap font with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolt**: No external EFI driver needed—built-in `A134C001` v5 engine (paired with the 3-site `PpmInitialize` safety patch preventing power limit and ratio lockouts). Tune Core (IA), Cache/Ring (CLR), and Uncore (SA) negative voltage offsets (`5–110 mV`, `5 mV` steps) and power limits/ratios directly in BIOS, starting safely at `0 mV` by default; E5 v4 CPUs also work drop-in.
* **Stock Native ReBAR Out of the Box (Tool-Free)**: Retains the stock native `PciBus` ReBAR engine, enabling `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) and disabling `CSM` by default—active directly after clearing CMOS, **no need to run `ReBarState.exe`**.
* **Hidden Menus Unlocked + Out-of-the-Box Stability Tuning**: Unlocks `超频设置` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), `XE 倍频限制` (`XE Ratio Limit`), (and `内存时序与电压手动调节` / `Memory Timings & Voltage Override`); tunes C-States by default (Package C2 limit, C3/C6 disabled), disables PCIe ASPM/L1 power saving, and disables MemTest for fast boot, reducing undervolt idle freezes and GPU drop-outs.
* **Win11 Anti-BSOD Microcode Toggle Included**: Bundled with a Microsoft-signed microcode bypass script, fully compatible with Windows 11 24H2 / 25H2.

---

## ⚠️ Must-Read Before Flashing (3 Red Lines)

> [!CAUTION]
> 1. **Verify Board Model & Untested Notice**: This firmware is **strictly for the DDR4 memory edition JGINYUE X99M GAMING D4 (`$FID = X9MPA002`)**; for the DDR3 edition, please use [`Jingyue-X99M-GAMING-D3-ARGB/`](../Jingyue-X99M-GAMING-D3-ARGB/README.md)—never cross-flash! This firmware is **⚠️ untested on real hardware** (all FV/FFS checksums, LZMA round-trips, bitmap font checks, 4-store defaults sync, byte-for-byte stock IFD/ME verification, and `audit-ffs` DXE audits have passed, awaiting real-hardware feedback). Always keep a backup and have an SPI programmer ready before your first flash.
> 2. **Pick the Right Variant Before Flashing (Script Prompts You to Choose 1 of 2)**:
>    * Choose **`[1]` Sweet-Spot Default (`甜点默认版`)** (`MGD4ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, pick this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock Default (`原版默认版`)** (`MGD4ZH_DEF_8M.bin`): **For legacy GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! All modded features are included, except stock CSM Enabled defaults are preserved to **guarantee a safe POST without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g. `C:\MGD4\`), and prefer running **`FLASH_WINDOWS_MGD4_BIOS_ONLY.bat`** to flash only the upper 8MB without touching the stock IFD/ME—lowest risk and includes automatic read-back verification.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the folder to a **short ASCII-only path** (e.g. `C:\MGD4\`).
2. Right-click **`FLASH_WINDOWS_MGD4_BIOS_ONLY.bat`** → **Run as Administrator**.
3. Follow the prompt to enter **`1`** (Sweet-Spot Default) or **`2`** (Stock Default), verify the board info and enter **`Y`**; the script first backs up your current BIOS as `BACKUP_BIOS_PRE_MGD4.BIN` (verifying `8,388,608` bytes), then writes the firmware (press **`Y`** when FPT prompts) and performs automatic read-back verification.
   * To flash the full 16MB chip, use `FLASH_WINDOWS_MGD4_FULL.bat`; under DOS, boot into FreeDOS and run `X_MGD4.bat`.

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
A: The Sweet-Spot Default variant disables CSM (pure UEFI) by default. If you use an older/mining GPU without UEFI GOP support, re-flash **`[2]` Stock Default (`MGD4ZH_DEF_8M.bin`)**, or temporarily boot with a GOP-capable GPU to enable `CSM 兼容支持` (`CSM Support`) in BIOS.

**Q: How to troubleshoot if GPU-Z still shows `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` to Load Optimized Defaults and `F4` to Save after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are Enabled and `CSM` is Disabled in BIOS (no `ReBarState.exe` needed on this build);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock base BIOS?**  
A:
* **Restore pre-flash backup** (recommended): In an Administrator terminal inside a short ASCII-only directory, run `fptw64.exe -f BACKUP_BIOS_PRE_MGD4.BIN -bios`.
* **Restore stock 16MB base image**: Copy [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) to the current directory and run `fptw64.exe -f JGINYUE_X99M.bin` as Administrator.
* **Restore Win11 stock microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** for one-click restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Mod Technical Details</summary>

Deeply customized from the official JGINYUE `X99M GAMING D4` package `JGINYUE_X99M.bin` (`$FID = X9MPA002`, SMBIOS `JGINYUE / X99M GAMING D4 / V1.0 / MB-202410092024`, 2024-10-09) (all FV/FFS checksums, LZMA stream round-trips, zero-missing-glyph SimSun 16px bitmap font, 4-store defaults sync, `audit-ffs`, and byte-for-byte stock IFD/ME verification completed):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS)**
   * The lower 8MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of both `MGD4ZH.ROM` and `MGD4ZH_DEF.ROM` is byte-for-byte identical to [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin);
   * `AMITSE.efi` top/bottom banners updated to `SnowMod-X99BIOS` (preserving `%04x` / `%x.%02x.%04x` format specifiers with recalculated PE CheckSum), preserving the stock boot Splash Logo (`7BB28B99`);
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) updates Type 0 (`SnowMod-MGD4-10` / `12/08/2026`), Type 1, Type 2 Version (`V1.0 / SnowMod-V10`), and the first Type 11 OEM string at `ReadyToBoot`, **strictly preserving Type 2 stock board manufacturer and product name**.
2. **Chinese–English Reference & Annotation Menu + SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` modules while keeping the `x-UEFI-AMI` language pack byte-for-byte intact; the first line of the right-pane help retains `[Original English Name]` with `[本固件]` practical notes;
   * Built a **911-glyph** (103 narrow + 808 wide glyphs) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, 0 glossary blacklist hits, and 100% format-specifier match**.
3. **`A134C001` v5 Dynamic Turbo Unlock + Independent IA/CLR/SA Undervolt + `PpmInitialize` 3-Site Patch**
   * Injected the `A134C001` v5 driver tailored to this board's `IntelSetup` (total size **`0x17EC`** bytes: `OverClocking Feature = 0x163F`, `PL1/PL2 = 0x13D6/0x13DD`, `Core Max OC Ratio = 0x1661`, `Core Voltage Offset/Prefix = 0x1665/0x1667`, `CLR Max OC Ratio = 0x169C`, `CLR Voltage Offset/Prefix = 0x16A0/0x16A2`, `Uncore (SA) = 0x16A5/0x16A7`, `CLR Min Ratio = 0x17C8`), supporting dynamic turbo unlock, IFR PL1/PL2 readback, and independent IA / CLR / SA `[-]` negative offsets (`5–110 mV`, `5 mV` steps)—all passing `audit_dxe_driver.py audit-ffs`;
   * Applied the 3-site safety patch to **`PpmInitialize (3FFCAE95)`** with recalculated PE OptionalHeader `CheckSum` to prevent `ExitPmAuth` from locking power limits and PCU CSRs.
4. **Hidden OC Menus Unlocked (Memory Timings Exposed by Stock)**
   * Removed `SUPPRESS_IF` restrictions under Xeon E5 for `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`;
   * `Memory Timings & Voltage Override (0x0081)` is already natively exposed in this board's stock firmware, so **no 15-byte `EFI_IFR_REF` was inserted**, and `$SPF (FE612B72)` only synchronizes defaults with no pointer shifting required.
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible, `MPDT` Preserved)**
   * Removed only Haswell-EP `0x000306F2 rev 0x3D`, compacted upward preserving `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B000038`**, while keeping the trailing `MPDT` and all non-microcode `FIT` entries intact.
6. **Stock Native `PciBus` Resizable BAR Enabled Out of the Box (Path A)**
   - The stock `PciBus (3C1DE39F)` natively includes the PCIe ExtCap `0x15` engine (`cmp word ptr [rsp + 0x34], 0x15`), reading `Above 4G Decoding` and `Re-Size BAR Support` separately;
   - All 4 default stores are synchronized to enable `Above 4G` + `Re-Size BAR` and disable `CSM` (including explicit `EFI_IFR_DEFAULT 0x5B` and `Storage/Video/Other PCI OpROM = UEFI`), requiring no `ReBarState.exe` after clearing CMOS.
7. **Full 4-Store Defaults Sync + `_DEF` Stock-Defaults Variant**
   * Synchronized NVRAM `StdDefaults`, `9221315B`, `FE612B72 ($SPF)` (including `ndef > 0` trailing `DefaultId=0/1` entries), and `Setup/Platform IFR` (including explicit `EFI_IFR_DEFAULT 0x5B` for `CSM/Storage/Video`): `Above 4G Decoding = Enabled` (`0x0048=1`), `Re-Size BAR Support = Enabled` (`0x0049=1`), `CSM Support = Disabled` (`0x0075=0`), `Storage/Video/Other PCI OpROM = UEFI` (`0x007B/0x007C/0x007D=1`), `ACPI Sleep State = Suspend Disabled` (`0x002A=0`), `OverClocking Feature = Enabled` (`0x163F=1`), `Overclocking Lock = Disable` (inverted logic `RAW=1`, `0x13FD=1`), `CPU C State = Enable` (`0x0069=1`), `Package C State limit = C2` (`0x006C=1`), `CPU C3/C6 = Disable` (`0x006D/0x006E=0`), `PCH DMI ASPM = Disabled` (`0x01B5=0`), `PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`), `MemTest = Disable` (`0x11EF=0`), `Command Timing = Auto` (`0x1245=0`), `Bi-directional PROCHOT# = Bidirectional` (`0x13C8=2`), `IA/CLR/SA Offset Prefix = [-]`;
   * **`MGD4ZH_DEF_8M.bin` / `MGD4ZH_DEF.ROM`**: Retains all modded features and localized font, restoring only the 4-store defaults above back to stock defaults.

</details>

<details>
<summary>📦 Click to expand: Directory File List & MD5 / SHA-256 Checksums</summary>

```text
Jingyue-X99M-GAMING-D4/
├─ MGD4ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME)
├─ MGD4ZH_DEF_8M.bin                   # Stock-default 8MB BIOS region (keeps stock defaults, legacy GPU compatible)
├─ MGD4ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ MGD4ZH_DEF.ROM                      # Stock-default 16MB full image (keeps stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_MGD4_BIOS_ONLY.bat    # Windows primary: elevate + backup + flash 8MB BIOS region only + read-back verify
├─ FLASH_WINDOWS_MGD4_FULL.bat         # Windows fallback: elevate + backup + full 16MB flash
├─ X_MGD4.bat / X_MGD4_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # Chinese documentation
└─ bak/
   └─ JGINYUE_X99M.bin                 # Stock 16MB base image ($FID = X9MPA002)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`MGD4ZH_8M.bin`** | `8,388,608` | Modded 8MB pure BIOS region (`0x800000–0xFFFFFF`, primary for Windows `-bios`) | `2abb58e40252a4a9ca100d2821e96cad` | `8f516183eee778760e587940a1a4fea5cb308332ab252007059c36453b79991c` |
| **`MGD4ZH_DEF_8M.bin`** | `8,388,608` | Stock-default 8MB pure BIOS region (stock defaults kept, legacy/non-GOP GPU compatible) | `4b94ff67b06db5373ff577cb18ed87e1` | `fbf91507a28d14cc34e73d6dc6df15a998310b3796e74e13573bff34773ca7bb` |
| **`MGD4ZH.ROM`** | `16,777,216` | Modded 16MB full image (lower 8MB IFD/ME byte-for-byte identical to stock) | `216d1293504aca9e54c9cf99a47e81c0` | `971a06602258cb98cd49bf51dda90a03c3797adeb8cb2e4a562ac589e3973578` |
| **`MGD4ZH_DEF.ROM`** | `16,777,216` | Stock-default 16MB full image (lower 8MB stock IFD/ME, stock defaults kept, legacy GPU compatible) | `55c12ebff1123d8dd07399a144fe87f9` | `c845c8c319f172fbd4875ff6616920b9de61d088702f721f0821398ac8ac3bc8` |
| [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) | `16,777,216` | Stock 16MB base image (`X9MPA002`, 2024-10-09) | `01ca6353b7c48c2321721a9677221589` | `c26ee0fc1ef5e3e2bd7a1d072e1ae9636fcbe6fd2f6705abb71d394c44b9d450` |

</details>
