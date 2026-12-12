# KOENAO ZX-X99D3 V2.0 (`X99D3201` Modded BIOS)

> **Supported Motherboard**: KOENAO `ZX-X99D3 V2.0` (`$FID = X99D3201`, 2025-10-13 factory version, C612 chipset / Quad-channel DDR3 / SIO `NCT6796D`, 16 MB SPI Flash)
> **Verification Status**: ⚠️ Not yet hardware-tested (full firmware structure, checksums, font, `$SPF`/NVAR 4-store defaults, and instruction-level static audits passed; real-hardware power-on feedback pending)
> **Quick Entry**: [📦 Download One-Click Flash Kit (Koenao-ZX-X99D3-V2.0-X99D3201-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/Koenao-ZX-X99D3-V2.0-X99D3201-flash-kit.zip) · [📄 Stock 16MB Base Backup](bak/ZX99D3.rom) · [🔗 Requested in Issue #10](https://github.com/snow930/SnowMod-X99BIOS/issues/10) ｜ [中文说明](README.md)

Deeply customized from the KOENAO `ZX-X99D3 V2.0` stock 16 MB hardware dump [`bak/ZX99D3.rom`](bak/ZX99D3.rom) (`$FID = X99D3201`, 2025-10-13) provided by a user in [Issue #10](https://github.com/snow930/SnowMod-X99BIOS/issues/10). **No manual external EFI driver setup required**—after flashing, you can directly tune Core/Cache/SA three-rail undervolting and all-core turbo right inside the full Chinese UI, with native ReBAR enabled out of the box.

> [!NOTE]
> This repository also provides a build based on the **2026-09-17 public release (`$FID = JX9D3205`)** in [`Koenao-ZX-X99D3-V2.0`](../Koenao-ZX-X99D3-V2.0/README.md). If your board's factory BIOS is **2025-10-13 (`X99D3201`)**, we recommend flashing the **`XD3201ZH`** firmware series in this directory, tailored directly to your original machine base.

---

## ✨ What Do You Get After Flashing?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting (v5)**: Built-in `A134C001` v5 turbo engine with the 3-site `PpmInitialize` anti-overwrite patch, supporting independent **Core (IA) / Ring-Cache (CLR) / System Agent (SA)** `[-]` negative offsets (`5–110 mV`), and syncing IFR PL1/PL2 and PCU CSR power limits; also preserves E5 v4 `0x0406F1 rev 0x0B000036` microcode.
- 🌐 **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; built-in `904`-glyph `SimSun 16px` bitmap font from scratch with 0 missing glyphs and 0 blacklisted terminology hits, plus custom `SnowMod-X99BIOS` header/footer bars and SMBIOS branding.
- 🚀 **Stock Native ReBAR Out of the Box**: Retains the stock native `PciBus` ReBAR engine (`Setup[0x36]` / `Setup[0x37]`) and enables it by default, taking effect automatically after clearing CMOS—**no need to run `ReBarState.exe`**.
- 🔓 **Hidden Overclocking & Memory Menus Unlocked**: Removes hide restrictions on `超频设置` (`0x03F0`), `页面策略` (`0x007D`), `内存训练` (`0x007E`), and `XE 倍频限制` (`0x0381`), and inserts the **`内存时序与电压手动调节` (`0x0081` / `Memory Timings & Voltage Override`)** entry inside `内存设置` (`0x0004` / `Memory Configuration`) with all 2,111 `$SPF` pointers synchronized.
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Dual Variant Choice**: The Sweet-Spot edition disables CSM by default, unifies OpROMs to UEFI, sets Package C State to `C2`, and disables `C3/C6` and `PCH DMI ASPM`; also includes the **`XD3201ZH_DEF`** Stock-Defaults companion edition, compatible with **non-GOP mining cards such as CMP 40HX / legacy GPUs**.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Untested Notice & Model Verification**: This firmware is **⚠️ not yet hardware-tested** (all checksums, LZMA streams, bitmap font checks, 4-store default synchronization, and `audit-ffs` static audits are complete; real-hardware feedback is pending). Before flashing, verify your board model is **KOENAO `ZX-X99D3 V2.0` (`$FID = X99D3201` / `NCT6796D`)**.
> 2. **Choose `[1]` or `[2]` When Flashing?**:
>    - **`[1]` Sweet-Spot Defaults Edition (`XD3201ZH_8M.bin` / `XD3201ZH.ROM`, recommended for modern UEFI GPUs)**: Disables CSM, enables Above 4G and native ReBAR by default, and applies turbo/C-State/ASPM tuning.
>    - **`[2]` Stock-Defaults Edition (`XD3201ZH_DEF_8M.bin` / `XD3201ZH_DEF.ROM`, legacy GPU / mining-card mixed-slot compatibility)**: Keeps all modded features and Chinese–English reference menus while restoring all 4 default stores to stock factory defaults (CSM enabled, Above 4G/ReBAR disabled)—**specifically prepared for legacy GPUs / non-GOP GPUs / CMP mining cards in the primary slot that black-screen when CSM is disabled**.
>    - 💡 **Dual-GPU Mixed-Slot Tip** (e.g., `R5 240 + CMP 40HX`): When using the Sweet-Spot edition with CSM disabled, install the UEFI GOP-capable display GPU in the first primary PCIe x16 slot and the 40HX in a secondary slot; since the 40HX VBIOS itself does not support ReBAR, GPU-Z reporting ReBAR as unsupported on it is normal, and Code 43 on unlocked 40HX drivers is a GPU-side driver patch limitation.
> 3. **Prefer Flashing Only the 8 MB BIOS Region**: Extract to a short ASCII-only path, then right-click **`FLASH_WINDOWS_XD3201_BIOS_ONLY.bat`** → Run as administrator (automatically verifies `8388608` bytes, backs up the existing region, and performs read-back verification after flashing without touching IFD/ME).

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click BIOS Flash
- **Windows Recommended (8 MB BIOS Region Only)**: Extract to a short ASCII-only path (e.g., `C:\XD3201\`), right-click **`FLASH_WINDOWS_XD3201_BIOS_ONLY.bat`** → **Run as administrator**, select `1` or `2` when prompted, and confirm with `Y`.
- **Full 16 MB / DOS Flashing**: For a full 16 MB flash in Windows, use `FLASH_WINDOWS_XD3201_FULL.bat`; from a DOS boot drive, use `X_XD3201.bat` (or `X_XD3201_NOBACKUP.bat` if already backed up).

### Step 2: Clear CMOS & Beginner Undervolting Guide
1. After flashing and rebooting, **power off and clear CMOS** (or enter BIOS, press **`F3`** to load optimized defaults + **`F4`** to save and reboot).
2. Default undervolts start safely at `0 mV`; to undervolt for lower temps, open **`Intel 平台设置 → 超频设置`** (`Intel Platform Setup → OverClocking Feature`):

| Setting (`Intel 平台设置 → 超频设置`) | Recommended Value (Beginner) | Plain-English Description |
|---|---|---|
| `超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for turbo unlock & undervolting |
| `核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` auto-unlocks max all-core turbo |
| `核心电压偏移` / `偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `40` ~ `60` / **`[-]`** | Supports `5–110 mV` negative offset; start stress testing at `-40 mV` |
| `环形总线电压偏移` / `偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `30` ~ `45` / **`[-]`** | Keep cache undervolt conservative to avoid WHEA errors (`5–110 mV`) |
| `Uncore (SA) 电压偏移` / `偏移符号` (`Uncore (SA) Voltage Offset` / `Offset Prefix`) | `0` or `20` ~ `30` / **`[-]`** | Independent System Agent undervolt; keep conservative or `0` for quad-channel DDR3 |

> [!WARNING]
> **When adjusting voltage offsets, `偏移符号` (`Offset Prefix`) MUST be `[-]` (negative)!** Entering `[+]` will not take effect.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Safe Bypass
- Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`Y`** to enable the Microsoft-signed microcode bypass (press `R` anytime to restore; **never directly delete `System32\mcupdate_GenuineIntel.dll`**).

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Technical Details</summary>

1. **Stock Hardware Base & SnowMod Branding**
   - The first 8 MB IFD/ME (`0x000000..0x7FFFFF`) is byte-for-byte identical to stock [`bak/ZX99D3.rom`](bak/ZX99D3.rom); completely preserves `NCT6796DPeiInit`, `GenericSio`, `SioDxeInit`, onboard LAN/audio drivers, and static SMBIOS (`DAF4BF89`).
   - `AMITSE.efi` (`B1DA0ADF`) header/footer bars in PE and `.rsrc` updated to `SnowMod-X99BIOS` (PE CheckSum recalculated); injected `SnowModBrandDxe` (`5A90D301`, `SnowMod-XD3201-V11`) to update SMBIOS Type 0/1/2 Str 3/11 (preserving Type 2 Str 1/2).
2. **`A134C001` v5 + 3-Site `PpmInitialize` Anti-Overwrite**
   - Injected `A134C001` v5 (`VariableWrite AND CpuCsrAccess` DEPEX) targeting this board's `IntelSetup` (total length `0x17CA`: `OverClocking Feature=0x161E`, `Core Max OC=0x1640`, `Core Offset/Prefix=0x1644/0x1646`, `CLR Max OC=0x167B`, `CLR Offset/Prefix=0x167F/0x1681`, `CLR Min=0x17A6`, `SA Offset/Prefix=0x1684/0x1686`, `PL1=0x13B5/0x13B7`, `PL2=0x13BB/0x13BC`).
   - `PpmInitialize` (`3FFCAE95`) precisely matched and patched at 3 sites against `1.0x/1.2x` power-limit overwrites and `ExitPmAuth` `0x0A0040EC[31]` locking.
3. **Native ReBAR + IFR Unlocks & `$SPF` Offset Shifting + 4-Store Defaults**
   - Stock `PciBus` (`3C1DE39F`) already includes native ReBAR (reading `Setup[0x36]/[0x37]`) and is left untouched.
   - Unlocked `0x03F0`, `0x007D`, `0x007E`, and `0x0381`, inserted a 15-byte `EFI_IFR_REF` in `Form 0x0004` to expose **`0x0081` (Memory Timings & Voltage Override)**, and shifted 2,111 Platform IFR pointers and the length table (`0x7D23C..0x7D264`) in `$SPF` (`FE612B72`) by `+15` bytes.
   - Synchronized `FV[0]` + `FV[1]` `StdDefaults` (primary/backup dual NVRAM mirrors) plus `FV[1]` active `Setup`/`IntelSetup` list tail nodes (ensuring settings take effect on first boot after flashing even without clearing CMOS) + `9221315B` (skipping the 6-byte shadow `Setup`) + `$SPF` (including explicit `ReBAR` `ndef=2` and `CSM/Storage/Video` `ndef=1` table entries) + `Setup/Platform` IFR (including explicit `0x5B` `EFI_IFR_DEFAULT`, inverted `Overclocking Lock = 1`, and `OpROM = UEFI`).
4. **Precision Microcode Cleanup**
   - Removed `0x000306F2 rev 0x43`, keeping `0x0406F0`, `0x0406F1 rev 0x0B000036` (E5 v4), `0x0306F0`, `0x0306F1`, and `MPDT` (`0xEDF7F0`), and cleared `FIT[5]`.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Koenao-ZX-X99D3-V2.0-X99D3201/
├─ XD3201ZH_8M.bin                      # Sweet-Spot 8MB BIOS-only region (preferred for Windows -bios)
├─ XD3201ZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS-only region (legacy GPU / mining card compatible)
├─ XD3201ZH.ROM                         # Sweet-Spot 16MB full image
├─ XD3201ZH_DEF.ROM                     # Stock-defaults 16MB full image
├─ FLASH_WINDOWS_XD3201_BIOS_ONLY.bat   # Windows preferred: elevation + backup + 8MB verify + -bios flash + read-back verify
├─ FLASH_WINDOWS_XD3201_FULL.bat        # Windows fallback: full 16MB flash
├─ X_XD3201.bat / X_XD3201_NOBACKUP.bat # DOS flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat            # Win11 microcode bypass toggle
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md
└─ bak/
   └─ ZX99D3.rom                        # Stock 16MB backup base image ($FID = X99D3201, 2025-10-13)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`XD3201ZH.ROM`** | `16,777,216` | Sweet-Spot 16MB full image | `3b3a7019d04a8b3ab378a36405b5d5b6` | `78fe7fcd15fccce0eaddd05e349dc2108f088b06c9d34f4dbf4aefdeb1af4a23` |
| **`XD3201ZH_8M.bin`** | `8,388,608` | Sweet-Spot 8MB BIOS-only Region | `ff51b464fdc75f6975614be6f8af4304` | `4e13ec016134be7593bb5c1ccc87d6f12becf24cc0bd52154971e346cd76f0ce` |
| **`XD3201ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (legacy GPU compatible) | `1cb5b21ff3361ca935a65a0b4593409f` | `adefe28571e79f9970780c29f4c575f5dbbcdce6fc418fa51dc409eb945c3e95` |
| **`XD3201ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (legacy GPU compatible) | `3326ba91edcfaad46c6bb45bcc254395` | `b857da55148b4d218e40722df806cf383ddf709e25b390305cc683dd6b851bf8` |
| [`bak/ZX99D3.rom`](bak/ZX99D3.rom) | `16,777,216` | Stock 16MB backup base image (`X99D3201`) | `3dc2fa7ca9cfd6b0e32feab217650893` | `d4f53b634dd4f627cd298f3c7f5d5e537d713907e671323496d054eae4218d85` |

</details>
