# SOYO SY-X99E-D3 (Modded BIOS)

> **Supported Motherboard**: SOYO SY-X99E-D3 (Single-socket LGA2011-3, 16 MB SPI Flash, `$FID = X9P31003`)
> **Verification Status**: ⚠️ Not yet hardware-tested
> **Quick Entry**: [📦 Download One-Click Flash Kit (Soyo-X99E-D3-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/Soyo-X99E-D3-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the SOYO SY-X99E-D3 stock 16 MB firmware [`bak/x9p31003-soyo.bin`](bak/x9p31003-soyo.bin). **No manual external EFI turbo driver setup required**—after flashing, you can directly adjust Core/Cache/SA three-rail undervolting and all-core turbo right inside the full Chinese BIOS UI, with stock native ReBAR enabled out of the box.

## ✨ What Do You Get After Flashing?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting (v5)**: Built-in `A134C001` v5 turbo engine supporting independent **Core (IA) / Ring-Cache (CLR) / System Agent (SA)** negative offsets (`5–110 mV`) and relaxed power limits; completely preserves E5 v4 microcode so v4 CPUs also boot directly.
- 🌐 **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; built-in 907-glyph `SimSun 16px` bitmap font with 0 missing glyphs and 0 terminology blacklist hits across all strings, preserving the stock `SOYO / X99E-D3` model identity and SnowMod branding.
- 🚀 **Stock Native ReBAR Out of the Box**: Retains the stock native `PciBus` ReBAR engine and enables it by default, taking effect automatically after clearing CMOS—**no need to run `ReBarState.exe`**.
- 🔓 **Hidden Overclocking Menus Unlocked**: Unlocks hidden restrictions on `超频设置` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), `XE 倍频限制` (`XE Ratio Limit`), `SOCKET RAPL Config`, and `CPU C State` (stock already exposes memory timings and voltage tuning).
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Win11 Microcode Safe Bypass**: Disables CSM by default, optimizes C2 state and PCIe L1/ASPM stability, and disables S3 sleep to prevent settings loss on wake; includes `WIN11_MCUPDATE_TOGGLE.bat` for one-click safe bypass of Win11 24H2/25H2 system microcode.

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Untested Notice & Model Verification**: This firmware is **⚠️ not yet hardware-tested** (all FV/FFS checksums, 224 LZMA streams, bitmap font checks, byte-identical stock IFD/ME verification, `audit-ffs`, and `capstone` disassembly audits are complete; real-hardware feedback is pending). Flashing carries risk—confirm your board is **SOYO SY-X99E-D3 (Single-socket LGA2011-3, 16 MB SPI Flash)** and ensure stable power before flashing.
> 2. **Choose `[1]` or `[2]` When Flashing?**: The script prompts you to select a version:
>    - **`[1]` Sweet-Spot Defaults Edition (`X99ED3ZH_8M.bin` / `X99ED3ZH.ROM`, recommended for modern GPUs)**: Disables CSM, enables Above 4G and native ReBAR by default, and applies turbo/C-State/ASPM tuning.
>    - **`[2]` Stock-Defaults Edition (`X99ED3ZH_DEF_8M.bin` / `X99ED3ZH_DEF.ROM`, legacy GPU compatibility)**: Keeps all modded features and Chinese–English reference-and-annotation menus while restoring default settings to stock (CSM enabled, Above 4G/ReBAR disabled)—**specifically prepared for legacy or non-GOP GPUs that black-screen when CSM is disabled**.
> 3. **Prefer Flashing Only the 8 MB BIOS Region**: After extracting, place the folder in a **short ASCII-only path** (e.g., `C:\X99ED3\`), and preferentially right-click **`FLASH_WINDOWS_X99ED3_BIOS_ONLY.bat`** → Run as administrator to flash only the 8 MB BIOS region—leaving stock IFD and ME untouched, with lowest risk, byte verification, and read-back comparison.

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click BIOS Flash

1. Extract the kit to a **short ASCII-only path** (e.g., `C:\X99ED3\`, avoiding non-ASCII paths that cause FPT errors).
2. Right-click **`FLASH_WINDOWS_X99ED3_BIOS_ONLY.bat`** → **Run as administrator**.
3. Choose **`1`** (Sweet-Spot edition, recommended for modern GPUs) or **`2`** (Stock-Defaults edition, prevents black screen on legacy GPUs) according to your GPU, confirm the motherboard model and enter **`Y`**; the script first backs up the current 8 MB BIOS region to `BACKUP_BIOS_PRE_X99ED3.BIN`, then flashes the firmware (press **`Y`** when FPT asks to continue) and automatically verifies read-back. (For a full 16 MB flash, use `FLASH_WINDOWS_X99ED3_FULL.bat`; for a DOS boot drive, use `X_X99ED3.bat`.)
4. Reboot as prompted once verification passes.

### Step 2: Clear CMOS & Beginner Undervolting Guide

1. After rebooting, **clear CMOS once** (or enter BIOS, press **`F3`** to load optimized defaults, then **`F4`** to save and reboot) so all default tuning parameters take full effect.
2. Default voltage offsets start safely at `0 mV`, with the turbo master switch, C2 Vdroop protection, and native ReBAR (Sweet-Spot edition) already enabled by default.
3. To undervolt the CPU for lower temps or customize multipliers, open BIOS: **`Intel 平台设置 → 超频设置`** (`Intel Platform Setup → OverClocking Feature`):

| Setting (`Intel 平台设置 → 超频设置`) | Recommended Value (Beginner) | Plain-English Description |
|---|---|---|
| `超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for turbo unlock & undervolting; disable to temporarily turn both off |
| `核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` auto-unlocks max all-core turbo; cap manually to control temps and noise |
| `核心电压偏移` / `偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `40` ~ `50` / **`[-]`** | Start Core stress testing at `-40 ~ -50 mV` and fine-tune (`5..110 mV`) |
| `环形总线电压偏移` / `偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` / **`[-]`** | Start CLR testing at `-35 mV`; avoid undervolting cache too low to prevent WHEA errors |
| `Uncore (SA) 电压偏移` / `偏移符号` (`Uncore (SA) Voltage Offset` / `Offset Prefix`) | `0` or `20` ~ `30` / **`[-]`** | Independent SA (Uncore/System Agent) undervolt; keep conservative or `0` with large/quad-channel RAM |
| `封装 C 状态限制` / `C3 / C6 报告` (`Package C State limit` / `C3 / C6 report`) | `C2 状态` (`C2 state`) / `禁用` / `禁用` (default) | Prevents freezes/reboots during sudden light-to-heavy load switches under heavy undervolting |

> [!WARNING]
> **When adjusting voltage offsets, `偏移符号` (`Offset Prefix`) MUST be `[-]` (negative)!** This firmware presets all three domains' default prefix to `[-]`; do not change it to `[+]`, and always stress-test stability after lowering voltage.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Safe Bypass

1. In Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → Run as administrator and press **`Y`** to enable the Microsoft-signed microcode bypass (prevents Win11 24H2/25H2 from auto-loading microcode and breaking turbo unlock; **never manually delete `System32\mcupdate_GenuineIntel.dll`**).
2. This build uses the stock native `PciBus` ReBAR engine—**no need to run `ReBarState.exe`**.
3. **Reboot**, then open HWiNFO / CPU-Z / GPU-Z to confirm all-core turbo, 3-rail undervolting, and ReBAR are all active.

## ❓ FAQ & Rollback

**Q: Black screen on boot, stuck at POST, or no monitor signal after flashing?**
- Commonly seen with legacy or non-GOP GPUs that produce no display output after CSM is disabled. First try powering off and clearing CMOS by removing the battery; if still black, temporarily swap in a GOP-capable GPU or use a programmer to flash **`[2]` Stock-Defaults Edition (`X99ED3ZH_DEF_8M.bin` / `X99ED3ZH_DEF.ROM`)**, which enables CSM by default.

**Q: GPU-Z shows ReBAR as Disabled in Windows?**
- This build uses native ReBAR and does not need `ReBarState.exe`. If you flashed `[2]` Stock-Defaults Edition (`_DEF`), enter BIOS to enable `Above 4G Decoding` and `Re-Size BAR Support` and disable `CSM`; if you flashed `[1]` Sweet-Spot Edition and it still shows Disabled, clear CMOS once or enter BIOS and press `F3` to load optimized defaults then `F4` to save.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**
1. **Method 1 (Most recommended, restore pre-flash backup)**: In an ASCII-only directory, run in an Administrator terminal (restoring the 8 MB backup automatically created by the flash script):
   `fptw64.exe -f BACKUP_BIOS_PRE_X99ED3.BIN -bios`
2. **Method 2 (Flash back stock 16 MB base image)**: Copy [`bak/x9p31003-soyo.bin`](bak/x9p31003-soyo.bin) to the current ASCII-only directory and run in an Administrator terminal:
   `fptw64.exe -f x9p31003-soyo.bin`
3. **Restore stock Win11 microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** for a one-click lossless restore.

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Technical Details</summary>

Deeply customized from the SOYO **SY-X99E-D3** stock 16 MB firmware [`bak/x9p31003-soyo.bin`](bak/x9p31003-soyo.bin) (`$FID = X9P31003`, 2025-03-26, SMBIOS Type 2 retains stock `SOYO / X99E-D3`). All FV/FFS checksums, 224 LZMA streams, zero-missing-glyph SimSun 16px bitmap font, 4-store default synchronization, byte-identical stock IFD/ME verification, `audit-ffs`, and `capstone` disassembly audits have been completed.

1. **Stock Base & Branding (IFD / ME / SMBIOS / Logo)**
   - The first 8 MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `X99ED3ZH.ROM` and `X99ED3ZH_DEF.ROM` is byte-for-byte identical to [`bak/x9p31003-soyo.bin`](bak/x9p31003-soyo.bin) (`[:0x800000]` SHA-256 = `e2e3b4e54b2e6434eb5b5c8c0bbe11ba93d971c7d1643cff3c465d2f3144be05`);
   - `AMITSE.efi` header/footer bars updated to `SnowMod-X99BIOS` (PE CheckSum recalculated, `%04x` / `%x.%02x.%04x` preserved); boot Logo (`7BB28B99`) replaced with a `1920×1080 8bpp` linear grayscale SnowMod Logo;
   - `SnowModBrandDxe` (`5A90D301`, `4,184 B`) updates Type 0 (`SnowMod-X99BIOS (AMI)` / `SnowMod-X99ED3-V10` / `12/07/2026`), Type 1 (`SY-X99E-D3 (SnowMod-X99BIOS)`), Type 2 Version (`V1.0 / SnowMod-X99ED3-V10`), and the first Type 11 OEM string at `ReadyToBoot`, **completely preserving stock Type 2 vendor and model (`SOYO / X99E-D3`)**.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   - Concise Chinese in the left pane, `[Original English]` retained on the first line of the right-hand help pane; `Setup` (`674` left-pane / `150` help), `Platform` (`4043` left-pane / `833` help), and `AMITSE` (`161` entries) fully localized;
   - Built from scratch a **907-glyph** (103 half-width + 804 wide glyphs) `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified by `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank bitmaps, 0 terminology blacklist hits, and 100% format specifier match**.
3. **`A134C001` v5 Full Dynamic Turbo + 3-Rail Undervolting + PCU CSR RAPL Sync + `PpmInitialize` Decoupling**
   - Injected single-socket `A134C001` v5 driver (`11,264 B` PE, diagnostic variable `SoyoA134Dig`, `DEPEX = 665E3FF6... AND 0067835F...`) targeting this board's `IntelSetup` (total length **`0x17CB`**: `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset/Prefix = 0x1644/0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset/Prefix = 0x167F/0x1681`, `CLR Min Ratio = 0x17A7`, `Uncore(SA) Voltage Offset/Prefix = 0x1684/0x1686`, `PL1 = 0x13B5`, `PL2 = 0x13BC`);
   - Supports independent `[-]` undervolting (`5–110 mV`, `5 mV` steps, `+` positive offsets blocked) for IA (`0x80000011`), CLR (`0x80000211`), and SA (probes `0x80000310` before writing `0x80000311`), polling `MSR 0x150[63] RUN_BUSY` before and after writes;
   - `MSR 0x610` uses `IFR user-priority + 205W/230W fallback + 300W/350W clamp` (dynamic `0x606[3:0]` conversion + RMW preserving `Tau/Clamp`, `bit 63` Lock never set, guaranteeing `PL2 >= PL1`), with synchronous RMW writes to PCU CSR **`0x0A0040E8 / 0x0A0040EC`** (`bit 31` Lock never set);
   - Applied the 3-site patch to `PpmInitialize (3FFCAE95)` (`0x1F93`/`0x2FF7`/`0x32BE`), bypassing `MSR 0xCE[29]` overwrites and `ExitPmAuth` locking (chips with `MSR 0xCE[29]==0` such as retail Xeon E5 v3 remain bounded by `pcode` silicon fuse limits, `[pending hardware verification]`).
4. **Hidden Overclocking Menu Unlocks (Stock Already Exposed Memory Timings)**
   - Removed hide restrictions on `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, `XE Ratio Limit (0x0381)`, `SOCKET RAPL Config (0x03C0)`, and `CPU C State`;
   - Stock `Memory Timings & Voltage Override (0x0081)` is already exposed, so no 15-byte `EFI_IFR_REF` was inserted.
5. **Precision Microcode Cleanup (Compatible with E5 v3 Turbo & E5 v4, Preserving `MPDT`)**
   - Removed `0x000306F2 rev 0x3D`, keeping `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B000038`**, with `MPDT` fully preserved and `FIT` updated accordingly (keeping `C_V=0`).
6. **Stock Native `PciBus` Resizable BAR Enabled Out of the Box (Path A)**
   - Stock `PciBus (3C1DE39F)` natively supports PCIe ExtCap `0x15`, reading `Setup[0x47]` (`Above 4G Decoding`) and `Setup[0x48]` (`Re-Size BAR Support`) respectively; both are enabled and `CSM` is disabled by default, requiring no `ReBarState.exe` after clearing CMOS.
7. **Full 4-Store Default Synchronization**
   - `FV[0] StdDefaults` + `9221315B` + `$SPF (FE612B72, including ndef>0 trailing DefaultId=0/1)` + `Setup/Platform IFR` (including explicit `EFI_IFR_DEFAULT 0x5B` for `CSM/Storage/Video`) synchronized to sweet-spot settings: `Above 4G = Enabled`, `Re-Size BAR = Enabled`, `CSM = Disabled`, `Storage/Video/Other PCI OpROM = UEFI`, `ACPI Sleep State = Suspend Disabled`, `OverClocking Feature = Enabled`, `Overclocking Lock = Disabled` (inverted `raw=1`), `Package C State limit = C2`, `CPU C3/C6 = Disabled`, `PCH DMI ASPM = Disabled`, `PCIe L1 Substates (RP1..8) = Disabled`, `MemTest = Disabled`, `Command Timing = Auto`, `Bi-directional PROCHOT# = Enabled`, `IA/CLR/SA Offset Prefix = [-]`;
   - **Stock-Defaults Edition (`X99ED3ZH_DEF_8M.bin` / `X99ED3ZH_DEF.ROM`)**: Keeps all modded features intact while restoring all 4 default stores to stock factory defaults (CSM enabled, Above 4G/ReBAR disabled, etc.).

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Soyo-X99E-D3/
├─ X99ED3ZH_8M.bin                       # 8MB BIOS region image (preferred, preserves stock IFD/ME)
├─ X99ED3ZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (legacy GPU compatibility)
├─ X99ED3ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ X99ED3ZH_DEF.ROM                      # Stock-defaults 16MB full image (legacy GPU compatibility)
├─ FLASH_WINDOWS_X99ED3_BIOS_ONLY.bat    # Windows preferred: elevation + backup + 8MB BIOS-only flash + read-back verify
├─ FLASH_WINDOWS_X99ED3_FULL.bat         # Windows fallback: elevation + backup + full 16MB flash
├─ X_X99ED3.bat / X_X99ED3_NOBACKUP.bat  # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat             # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                             # Chinese documentation
└─ bak/
   └─ x9p31003-soyo.bin                  # Stock 16MB base image ($FID = X9P31003)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`X99ED3ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `6512f45e9427f086e3f5b5639798fe33` | `d1cf999411163d46e0ea98c620b014d80504563b54c016a3fe396b200f52cdb6` |
| **`X99ED3ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (keeps stock defaults, legacy/non-GOP GPU compatible) | `13de80a6e4b362295b0372a4f1c7a74c` | `4e7994a21f69400b5766f2da434bcd16efc067cedda82045cd11f93674b0c893` |
| **`X99ED3ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `c4b0e092bd2c60a45187bac74b2221b0` | `5cf8e36f6f6b9b7046ea892e92969a5231b3ff05f8bd76c969135842f28da9eb` |
| **`X99ED3ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, keeps stock defaults, legacy GPU compatible) | `3e2e8113fb4640cf4125039eedf99610` | `e2e3b4e54b2e6434eb5b5c8c0bbe11ba93d971c7d1643cff3c465d2f3144be05` |
| [`bak/x9p31003-soyo.bin`](bak/x9p31003-soyo.bin) | `16,777,216` | Stock 16MB base image (`X9P31003`) | `4a66901b28c128bcf01f101aa4f6b512` | `0c761eecdaf4fa87e0d4ab1466806aed67810b07bc911cc0f922e2d8804a8aac` |

</details>
