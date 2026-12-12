# KINGBOX X99Ultra-D3 (Modded BIOS)

> **Supported Motherboard**: KINGBOX X99Ultra-D3 (including `KINGBOX X99Ultra-V2.0-D3`, `$FID = X9UD3001`, SMBIOS `KINGBOX / X99Ultra-D3`, 8 MB BIOS-only Region)
> **Verification Status**: ⚠️ Not yet hardware-tested
> **Quick Entry**: [📦 Download One-Click Flash Kit (Kingbox-X99-Ultra-D3-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D3/Kingbox-X99-Ultra-D3-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the KINGBOX X99Ultra-D3 stock 8 MB BIOS-only Region image [`bak/X9UD3001_8M.rom`](bak/X9UD3001_8M.rom) (FFS-by-FFS comparison confirmed that the 2026-04-24 `KINGBOX X99Ultra-V2.0-D3` 8 MB dump shares 100% identical code across all 310 modules with `X9UD3001`, differing only in SMBIOS date, so this firmware is directly compatible). **No external EFI driver setup required**—after flashing, you can directly tune Core/Cache/SA three-rail undervolting and all-core turbo unlock inside the full Chinese UI, with native ReBAR enabled out of the box.

## ✨ What Do You Get After Flashing?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting (v5)**: Built-in `A134C001` v5 turbo engine supporting independent **Core (IA) / Ring-Cache (CLR) / System Agent (SA)** negative offsets (`5–110 mV`) and relaxed power limits; retains E5 v4 microcode so v4 CPUs also boot normally.
- 🌐 **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; rebuilt 913-glyph `SimSun 16px` bitmap font with zero garbled text, zero missing glyphs, zero mistranslations, plus the SnowMod graphic logo and 3-layer branding.
- 🚀 **Stock Native ReBAR Out of the Box**: Retains the stock native `PciBus` ReBAR engine and enables it by default, taking effect automatically after clearing CMOS—**no need to run `ReBarState.exe`**.
- 🔓 **Hidden Overclocking Menu Unlocks (Including Anti-Gray-Out)**: Removes both hide and gray-out restrictions on `超频设置` (`OverClocking Feature`), and exposes `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), `XE 倍频限制` (`XE Ratio Limit`), and other advanced menus.
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Safe 8 MB Region-Only Flash**: Disables CSM by default and optimizes C2 state and PCIe ASPM/L1 stability; since the stock base is an 8 MB BIOS-only Region, this kit flashes only the 8 MB BIOS region, leaving your motherboard's existing IFD and ME completely untouched.

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Untested Notice & Model Verification**: This firmware is **⚠️ not yet hardware-tested** (all checksums, LZMA streams, bitmap font checks, `audit-ffs`, and `capstone` disassembly audits are complete; real-hardware feedback is pending). Flashing carries risk—confirm your board is **KINGBOX X99Ultra-D3 / X99Ultra-V2.0-D3 (`$FID = X9UD3001`)** and ensure a stable power supply before flashing.
> 2. **Choose `[1]` or `[2]` When Flashing?**: The script prompts you to select a variant:
>    - **`[1]` Sweet-Spot Defaults Edition (`KBD3ZH_8M.bin`, recommended for modern GPUs)**: Disables CSM, enables Above 4G and native ReBAR by default, and applies turbo/C-State/ASPM tuning.
>    - **`[2]` Stock-Defaults Edition (`KBD3ZH_DEF_8M.bin`, legacy GPU compatibility)**: Keeps all modded features and Chinese–English reference-and-annotation menus, while restoring default settings to stock (CSM enabled, Above 4G/ReBAR disabled)—**specifically prepared for legacy or non-GOP GPUs that black-screen when CSM is disabled**.
> 3. **8 MB BIOS Region Images Only (Never Touches IFD/ME)**: Since this board's stock base is an 8 MB BIOS-only Region (excluding IFD/ME/GbE), this kit **provides only 8 MB images (`KBD3ZH_8M.bin` / `KBD3ZH_DEF_8M.bin`) and `-bios` flash scripts**. Extract to a short ASCII-only path, then right-click **`FLASH_WINDOWS_KBD3_BIOS_ONLY.bat`** → Run as administrator (automatically verifies `8388608` bytes, backs up the existing region, and performs read-back verification after flashing).

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click BIOS Flash

1. Extract the kit to a **short ASCII-only path** (e.g., `C:\KBD3\`, avoiding non-ASCII paths that cause FPT errors).
2. Right-click **`FLASH_WINDOWS_KBD3_BIOS_ONLY.bat`** → **Run as administrator**.
3. Choose **`1`** (Sweet-Spot edition, recommended for modern GPUs) or **`2`** (Stock-Defaults edition, prevents black screen on legacy GPUs) according to your graphics card, verify the motherboard model and enter **`Y`**; the script first backs up the current 8 MB BIOS region to `BACKUP_BIOS_PRE_KBD3.BIN` and checks byte size, then begins flashing (press **`Y`** when FPT prompts to continue) and automatically verifies read-back. (`X_KBD3_BIOS_ONLY.bat` is available for DOS boot drives.)
4. Reboot as prompted once verification passes.

### Step 2: Clear CMOS & Beginner Undervolting Guide

1. After rebooting, **clear CMOS once** (or enter BIOS, press **`F3`** to load optimized defaults, then **`F4`** to save and reboot) so all 4 default stores take effect.
2. Default voltage offsets start safely at `0 mV`, with the turbo master switch, C2 Vdroop protection, and native ReBAR (Sweet-Spot edition) already active.
3. To undervolt for lower temps or set manual ratio caps, open BIOS: **`Intel 平台设置 → 超频设置`** (`Intel Platform Setup → OverClocking Feature`):

| Setting (`Intel 平台设置 → 超频设置`) | Recommended Value (Beginner) | Plain-English Description |
|---|---|---|
| `超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for turbo unlock & undervolting; disable to temporarily turn both off |
| `核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` auto-unlocks max all-core turbo; lower manually if full-load temps are too high |
| `核心电压偏移` / `偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `40` ~ `60` / **`[-]`** | Start Core stress testing at `-40 mV` and step down gradually (`5–110 mV`) |
| `环形总线电压偏移` / `偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `30` ~ `45` / **`[-]`** | Keep cache undervolt conservative to avoid WHEA BSODs (`5–110 mV`) |
| `Uncore (SA) 电压偏移` / `偏移符号` (`Uncore (SA) Voltage Offset` / `Offset Prefix`) | `0` or `20` ~ `30` / **`[-]`** | Independent SA (Uncore/System Agent) undervolt; keep conservative or `0` with large/quad-channel RAM |
| `封装 C 状态限制` / `C3 / C6 报告` (`Package C State limit` / `C3 / C6 report`) | `C2 状态` (`C2 state`) / `禁用` / `禁用` (default) | Prevents freezes/reboots during sudden light-to-heavy load switches under deep undervolting |

> [!WARNING]
> **When adjusting voltage offsets, `偏移符号` (`Offset Prefix`) MUST be `[-]` (negative)!** This firmware presets the default prefix to `[-]`; do not change it to `[+]`, and always stress-test stability after lowering voltage.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Safe Bypass

1. In Windows, double-click (or right-click → Run as administrator) **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`Y`** to enable the Microsoft-signed microcode bypass (prevents Win11 24H2/25H2 from auto-updating microcode and breaking turbo unlock; **never manually delete `System32\mcupdate_GenuineIntel.dll`**).
2. This build uses the stock native `PciBus` ReBAR engine—**no need to run `ReBarState.exe`**.
3. **Reboot**, then open HWiNFO / CPU-Z / GPU-Z to verify all-core turbo, 3-rail undervolting, and ReBAR status.

## ❓ FAQ & Rollback

**Q: Black screen on boot (fans spin, no monitor signal) after flashing?**
- Legacy or non-GOP GPUs cannot display when CSM is disabled. First try powering off and clearing CMOS by removing the battery; if still black, temporarily swap in a display-capable GOP GPU or use a programmer to flash **`[2]` Stock-Defaults Edition (`KBD3ZH_DEF_8M.bin`)** (CSM enabled by default), or enter BIOS and manually set `CSM` back to `Enabled`.

**Q: GPU-Z shows ReBAR as Disabled in Windows?**
- This build uses native ReBAR and does not require `ReBarState.exe`. If you chose `[2]` Stock-Defaults Edition (`_DEF`), enter BIOS to enable `Above 4G Decoding` and `Re-Size BAR Support` and disable `CSM`; if you chose `[1]` and it still shows Disabled, clear CMOS once or press `F3` in BIOS to load optimized defaults and `F4` to save.

**Q: How do I roll back to my pre-flash backup or the stock base image?**
1. **Method 1 (Restore pre-flash backup)**: In an ASCII-only directory, run in an Administrator terminal:
   `fptw64.exe -f BACKUP_BIOS_PRE_KBD3.BIN -bios`
2. **Method 2 (Flash back stock 8 MB base image)**: Use [`bak/X9UD3001_8M.rom`](bak/X9UD3001_8M.rom) (copy it to the current directory or specify its path), **making sure to include `-bios`**:
   `fptw64.exe -f X9UD3001_8M.rom -bios`
3. **Restore stock Win11 microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** for a one-click lossless restore.

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Technical Details</summary>

Deeply customized from the KINGBOX **X99Ultra-D3** stock 8 MB BIOS-only Region image [`bak/X9UD3001_8M.rom`](bak/X9UD3001_8M.rom) (`$FID = X9UD3001`, excluding IFD/ME/GbE). All FV/FFS checksums, 233 LZMA streams, zero-missing-glyph SimSun 16px bitmap font, 4-store default synchronization, `audit-ffs`, and `capstone` disassembly audits have been completed.

1. **Stock Base Preservation & SnowMod 3-Layer Branding**
   - Fully preserves stock static SMBIOS (`DAF4BF89`), SIO monitoring (`GenericSio` / `SioDxeInit` / `NCT5532DPeiInit`), and native `PciBus`;
   - `AMITSE.efi` header/footer bars updated to `SnowMod-X99BIOS` (PE CheckSum recalculated, `%04x` / `%x.%02x.%04x` preserved); boot Logo (`7BB28B99`) supersampled and re-rendered from `brand_logo.bmp` to match the stock **`1920×1080 24bpp BI_RGB`** pure-black-background SnowMod graphic logo;
   - `SnowModBrandDxe` (`5A90D301`) updates Type 0 (`SnowMod-X99BIOS (AMI)` / `SnowMod-X99D3-V10` / `12/05/2026`), Type 1 (`X99Ultra-D3 (SnowMod-X99BIOS)`), Type 2 Version (`V1.0 / SnowMod-V10`), and the first Type 11 OEM string at `ReadyToBoot`, **preserving stock Type 2 vendor and model (`KINGBOX / X99Ultra-D3`)**.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   - Fully localized `Setup` (`678` left-pane / `155` help), `Platform` (`4310` left-pane / `868` help), and `AMITSE` (`160` entries);
   - Built from scratch a **913-glyph** (103 half-width + 810 wide glyphs) `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified by `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank bitmaps, 0 terminology blacklist hits, and 100% format specifier match**.
3. **`A134C001` v5 Full Dynamic Turbo + 3-Rail Undervolting + PCU CSR RAPL Sync + `PpmInitialize` Decoupling**
   - Injected single-socket `A134C001` v5 driver (standard dual-GUID DEPEX: `665E3FF6... AND 0067835F...`) targeting this board's `IntelSetup` (total length **`0x17EC`**: `OverClocking Feature = 0x163F`, `Core Max OC Ratio = 0x1661`, `Core Voltage Offset/Prefix = 0x1665/0x1667`, `CLR Max OC Ratio = 0x169C`, `CLR Voltage Offset/Prefix = 0x16A0/0x16A2`, `CLR Min Ratio = 0x17C8`, `Uncore(SA) Voltage Offset/Prefix = 0x16A5/0x16A7`, `PL1 = 0x13D6`, `PL2 = 0x13DD`);
   - Supports independent `[-]` undervolting (`5–110 mV`) for IA / CLR / SA (probes `0x80000310` before writing `0x80000311`), with `RUN_BUSY` polling; RMW updates to `MSR 0x610` and PCU CSR `0x0A0040E8/EC` (205W/230W fallback + 300W/350W clamp, Lock bit never set) + 3-site `PpmInitialize` patch (retail E5 v3 CPUs remain bounded by `pcode` fuse limits, `[pending hardware verification]`).
4. **Hidden Overclocking Menu Unlocks (With Anti-Gray-Out) & Stock Native ReBAR**
   - Simultaneously removed outer `SuppressIf (0x13FD==0)` and inner `GrayOutIf (0x13FC==1)` on `OverClocking Feature (0x03F0)`, and unlocked `Page Policy`, `Memory Training`, and `XE Ratio Limit`; `Form 0x0081` is already exposed in stock, so `$SPF (FE612B72)` only synchronizes 19 default items without pointer shifting;
   - Stock `PciBus (3C1DE39F)` already includes native ExtCap `0x15` ReBAR (`@0xD736` reading `Setup[0x48]/[0x49]`); `PciBus` is left untouched, with `Above 4G` + `Re-Size BAR Support` enabled and `CSM` disabled by default.
5. **Precision Microcode Cleanup & 4-Store Default Synchronization**
   - Removed `0x000306F2 rev 0x3D`, keeping `0x0306F1`, `0x0406F0`, **E5 v4 `0x0406F1 rev 0x0B000038`**, `MPDT`, and `FIT` (keeping `C_V=0`);
   - Synchronized `FV[0]` + `FV[1]` `StdDefaults` + `9221315B` + `$SPF` + `Setup/Platform IFR`: notably corrected **inverted-logic `Overclocking Lock (0x13FD)` from stock `0` to `1 (Disabled)`**, and aligned all remaining sweet-spot values (C2, C3/C6 disabled, ASPM/L1 disabled, `Above 4G/ReBAR` enabled, CSM disabled, all 4-rail Prefix=`[-]`);
   - **Stock-Defaults Edition (`KBD3ZH_DEF_8M.bin`)**: Keeps all modded features intact while restoring all 4 default stores to stock factory defaults (CSM enabled, Above 4G/ReBAR disabled, etc.).

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Kingbox-X99-Ultra-D3/
├─ KBD3ZH_8M.bin                        # Modded 8MB BIOS-only region (Windows/DOS -bios flash)
├─ KBD3ZH_DEF_8M.bin                    # Stock-defaults 8MB BIOS region (keeps stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_KBD3_BIOS_ONLY.bat     # Windows preferred: elevation + backup + 8MB verify + -bios flash + read-back verify
├─ X_KBD3_BIOS_ONLY.bat                 # DOS: backup + fpt -f KBD3ZH_8M.bin -bios
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ bak/
   └─ X9UD3001_8M.rom                   # Stock 8MB BIOS Region base image ($FID = X9UD3001)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`KBD3ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only Region (`fptw64 -bios` flash) | `c5b205469613aabbfaee6fa73a637db3` | `b2fe9399b5e263078dde762351f980caa31734806f640601b4f22beddaddedc0` |
| **`KBD3ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (keeps stock defaults, legacy/non-GOP GPU compatible) | `f268ed0594e5af5b8aa0305cbfbd6c1e` | `1b57d4a194fbd10a1d2af5ea07b8cf7bb4583502a94bc0f8240230e960f47f6e` |
| [`bak/X9UD3001_8M.rom`](bak/X9UD3001_8M.rom) | `8,388,608` | Stock 8MB BIOS Region base image (`X9UD3001`) | `16b067c34990fb37c9f388746562ebfe` | `f50cbd2f949932242b8eda6783fc5c119efd8d1482b2a0f6521558a1203cd9f0` |

</details>
