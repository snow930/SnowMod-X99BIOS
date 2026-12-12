# Angxun ANGXUN X99-A3 V1.2 (Custom BIOS)

> **Supported Board**: Angxun ANGXUN `X99-A3 V1.2` (`$FID = X99A3004`, 2024-03-14, SMBIOS `INTEL / X99-A3 / V1.2`, SIO `NCT5532D`, 16 MB SPI Flash)  
> **Verification Status**: ⚠️ Not yet hardware-tested (completed full firmware structure, checksum, bitmap font, `$SPF`/NVAR 4-store defaults, and instruction-level static audits; pending real-hardware power-on feedback)  
> **Quick Entry**: [📦 Download One-Click Flash Kit (Angxun-X99-A3-V1.2-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/Angxun-X99-A3-V1.2-flash-kit.zip) · [📄 Stock 16MB Base Backup](bak/X99A3004.bin) ｜ [中文说明](README.md)

Deeply customized from the Angxun `X99-A3 V1.2` stock 16 MB base image [`bak/X99A3004.bin`](bak/X99A3004.bin). **No manual external EFI driver needed** — once flashed, you can directly tune Core/Cache/SA 3-rail undervolting and all-core turbo unlock inside the localized UI, with native ReBAR enabled out of the box.

---

## ✨ What Does This Flash Bring?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting (v5)**: Built-in `A134C001` v5 turbo engine with the 3-site `PpmInitialize` anti-overwrite patch, supporting independent **Core (IA) / Cache (CLR) / System Agent (SA)** `[-]` negative voltage offsets (`5–110 mV`) and synchronizing IFR PL1/PL2 with PCU CSR power limits; also preserves E5 v4 `0x0406F1 rev 0x0B000038` microcode.
- 🌐 **Player-Focused Chinese–English Reference & Annotation UI**: Concise professional Chinese in the left pane; the right pane pins `[Original English Name]` on the top line, with practical `[本固件]` ("This Firmware") notes on key items. Built a `920`-glyph `SimSun 16px` bitmap font from scratch with 0 missing glyphs and 0 terminology blacklist hits, customized with SnowMod branding and a `568×151 4bpp` graphic logo.
- 🚀 **Factory Native ReBAR Out-of-the-Box**: Preserves the factory native `PciBus` ReBAR engine (`Setup[0x47]` / `Setup[0x48]`) enabled by default, taking effect automatically after clearing CMOS — **no need to run `ReBarState.exe`**.
- 🔓 **Hidden Overclocking & Memory Menus Unlocked (Including Anti-Grayout)**: Unlocks the outer `SuppressIf` and inner `GrayOutIf (0x13D5==1)` gating on `超频设置` (`OverClocking Feature`, `0x03F0`), and unlocks `页面策略` (`Page Policy`, `0x007D`), `内存训练` (`Memory Training`, `0x007E`), and `XE 倍频限制` (`XE Ratio Limit`, `0x0381`) (the `0x0081` timing/voltage menu is already open in stock under `Form 0x0004`).
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Dual Edition Choice**: Sweet-Spot edition disables CSM by default, unifies OpROMs to UEFI, sets Package C-State limit to `C2`, and disables `C6` / `PCH DMI ASPM` / `PCIe RP1~8 L1 Substates`; also provides **`A3V12ZH_DEF`** Stock-Defaults companion edition for non-GOP legacy GPUs.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Untested Notice & Model Verification**: This firmware is **⚠️ not yet hardware-tested** (all checksums, LZMA streams, bitmap font, `audit-ffs`, and `capstone` disassembly audits have passed; hardware feedback pending). Confirm your board is **Angxun `X99-A3 V1.2` (`$FID = X99A3004` / `NCT5532D`)** before flashing.
> 2. **Choose `[1]` or `[2]` When Flashing**:
>    - **`[1]` Sweet-Spot Default Edition (`A3V12ZH_8M.bin` / `A3V12ZH.ROM`, recommended for modern GPUs)**: Disables CSM by default, enables Above 4G and native ReBAR, and applies turbo/C-State/ASPM/L1 tuning.
>    - **`[2]` Stock-Defaults Edition (`A3V12ZH_DEF_8M.bin` / `A3V12ZH_DEF.ROM`, legacy GPU compatible)**: Keeps all modded features and Chinese–English menus while restoring all 4 default stores to factory defaults (CSM enabled, Above 4G/ReBAR disabled), **specifically for legacy / non-GOP GPUs that black-screen when CSM is disabled**.
> 3. **Prefer Flashing Only the 8 MB BIOS Region**: Extract to a short ASCII-only path, then right-click **`FLASH_WINDOWS_A3V12_BIOS_ONLY.bat`** → **Run as administrator** (automatically verifies `8388608` bytes, backs up the original BIOS, and performs read-back verification after flashing without touching IFD/ME).

---

## 🚀 3-Step Flashing & Setup

### Step 1: One-Click BIOS Flash
- **Windows Recommended (8 MB BIOS Region Only)**: Extract to a short ASCII-only path (e.g., `C:\A3V12\`), right-click **`FLASH_WINDOWS_A3V12_BIOS_ONLY.bat`** → **Run as administrator**, select `1` or `2` when prompted, and confirm with `Y`.
- **Full 16 MB / DOS Flashing**: Use `FLASH_WINDOWS_A3V12_FULL.bat` for full 16 MB Windows flashing; for a DOS bootable drive, use `X_A3V12.bat` (or `X_A3V12_NOBACKUP.bat` if already backed up).

### Step 2: Clear CMOS & Beginner Undervolt Guide
1. After flashing and rebooting, **disconnect power and clear CMOS** (or enter BIOS, press **`F3`** to load Optimized Defaults + **`F4`** to save and reboot).
2. Voltage offsets start safely at `0 mV` by default. To undervolt and reduce temps, enter **`Intel 平台设置 → 超频设置` (`Intel Platform Setup → OverClocking Feature`)**:

| Setting (`Intel 平台设置 → 超频设置`) | Beginner Recommended | Plain-English Note |
|---|---|---|
| `超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, enabled by default) | Master switch for turbo unlock and voltage tuning |
| `核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo |
| `核心电压偏移` / `偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `40` ~ `60` / **`[-]`** | Supports `5–110 mV` negative offset; start stress testing at `-40 mV` |
| `环形总线电压偏移` / `偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `30` ~ `45` / **`[-]`** | Keep cache undervolt conservative to avoid WHEA errors (`5–110 mV`) |
| `Uncore (SA) 电压偏移` / `偏移符号` (`Uncore Voltage Offset` / `Offset Prefix`) | `0` or `20` ~ `30` / **`[-]`** | Independent SA undervolt; stay conservative or leave `0` for large-capacity / quad-channel RAM |

> [!WARNING]
> **When tuning voltages, `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (negative)!** Entering `[+]` will not take effect.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Safe Bypass
- Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`Y`** to enable the Microsoft-signed microcode bypass (press `R` anytime to restore; **NEVER delete `System32\mcupdate_GenuineIntel.dll` directly**).

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Details</summary>

1. **Factory Hardware Base & Three-Layer SnowMod Branding**
   - First 8 MB IFD/ME (`0x000000..0x7FFFFF`) is byte-for-byte identical to stock [`bak/X99A3004.bin`](bak/X99A3004.bin); preserves `NCT5532DPeiInit`, `GenericSio`, `SioDxeInit`, onboard NIC/audio drivers, and static SMBIOS (`DAF4BF89`).
   - `AMITSE.efi` (`B1DA0ADF`) top/bottom banners in PE and `.rsrc` updated to `SnowMod-X99BIOS` (PE `CheckSum` recalculated); boot Logo (`7BB28B99`) re-rendered as a factory-matching `568×151 4bpp` pure-black-background grayscale BMP; injected `SnowModBrandDxe` (`5A90D301`, `SnowMod-X99A3V12-V10`) to update SMBIOS Type 0/1/2 Str 3/11 (preserving Type 2 Str 1/2).
2. **`A134C001` v5 + 3-Site `PpmInitialize` Anti-Overwrite**
   - Injected `A134C001` v5 (`VariableWrite AND CpuCsrAccess` DEPEX) matching this board's `IntelSetup` layout (total size `0x17CB`: `OverClocking Feature=0x161E`, `Core Max OC=0x1640`, `Core Offset/Prefix=0x1644/0x1646`, `CLR Max OC=0x167B`, `CLR Offset/Prefix=0x167F/0x1681`, `CLR Min=0x17A7`, `SA Offset/Prefix=0x1684/0x1686`, `PL1=0x13B5/0x13B7`, `PL2=0x13BB/0x13BC`).
   - `PpmInitialize` (`3FFCAE95`) precisely locates and patches the 3 sites of `1.0x/1.2x` power-limit overwrites and `ExitPmAuth` `0x0A0040EC[31]` lockup.
3. **Native ReBAR + IFR Unlocks & 4-Store Defaults**
   - Stock `PciBus` (`3C1DE39F`) already includes native ReBAR (ExtCap `0x15 @ 0xD73E`, reading `Setup[0x47]/[0x48]`) and is left untouched.
   - Simultaneously unlocked `0x03F0` (including `GrayOutIf 0x13D5==1`), `0x007D`, `0x007E`, and `0x0381` (`0x0081` is already open in stock).
   - Synchronized `FV[0] StdDefaults` + `9221315B` (precisely skipping the 6-byte secondary `Setup`) + `$SPF` (including `ReBAR` `ndef=2`, `CSM/Storage/Video` `ndef=1` explicit entries, and `PCIe RP1~8 L1 Substates`) + `Setup/Platform` IFR (including inverted `Overclocking Lock = 1` and `OpROM = UEFI`).
4. **Precision Microcode Cleanup**
   - Removed `0x000306F2 rev 0x3D`, keeping `0x0306F1`, `0x0406F0`, `0x0406F1 rev 0x0B000038` (E5 v4), and `MPDT`; updated `FIT[2..3]` and cleared `FIT[4]`.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Angxun-X99-A3-V1.2/
├─ A3V12ZH_8M.bin                       # Sweet-Spot 8MB BIOS-only region (Windows -bios preferred)
├─ A3V12ZH_DEF_8M.bin                   # Stock-Defaults 8MB BIOS-only region (legacy GPU compatible)
├─ A3V12ZH.ROM                          # Sweet-Spot 16MB full image
├─ A3V12ZH_DEF.ROM                      # Stock-Defaults 16MB full image
├─ FLASH_WINDOWS_A3V12_BIOS_ONLY.bat    # Windows preferred: elevate + backup + 8MB verify + -bios flash + read-back check
├─ FLASH_WINDOWS_A3V12_FULL.bat         # Windows fallback: full 16MB flash
├─ X_A3V12.bat / X_A3V12_NOBACKUP.bat   # DOS flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat            # Win11 microcode bypass toggle
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md
└─ bak/
   └─ X99A3004.bin                      # Stock 16MB base dump ($FID = X99A3004)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`A3V12ZH.ROM`** | `16,777,216` | Sweet-Spot 16MB full image | `67ac006d5a6c3d5348a35ba548032bf5` | `43f0a0e101685ce6af90ae9b052a53f1c28daa56065864d405ff267941fc9798` |
| **`A3V12ZH_8M.bin`** | `8,388,608` | Sweet-Spot 8MB BIOS Region only | `b1356e145e3346cc930ddbdacd3664d7` | `eabd07acb79918c1a1f01aea0078be6b278879ba9b22f8b9350fbd1e1e202162` |
| **`A3V12ZH_DEF.ROM`** | `16,777,216` | Stock-Defaults 16MB full image (legacy GPU compatible) | `e5b8df4a2fefb0cd271a9566188ce484` | `bdc7ba8beb403816889be8f00b8a62e3ad76aa9b3a9a85f6cbe03b990896dbbf` |
| **`A3V12ZH_DEF_8M.bin`** | `8,388,608` | Stock-Defaults 8MB BIOS-only region (legacy GPU compatible) | `14eecf2789fd5dae4a61523ef5ded50f` | `d2178ee7d73168362d8dd56eb1eadee6489c8188a7ba5bf8a51b36bb6f474f76` |
| [`bak/X99A3004.bin`](bak/X99A3004.bin) | `16,777,216` | Stock 16MB base dump (`X99A3004`) | `b905e3141015e644b5e69a55966e4e72` | `135693ec1a413adb0b81ef979b67857c40ee8e94eae8e09ff793dcf8541641e0` |

</details>
