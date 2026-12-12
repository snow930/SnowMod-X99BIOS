# Angxun X99-XD3 (Custom BIOS)

> **Supported Board**: Angxun X99-XD3 V2.11 (16 MB SPI Flash) ｜ **Verification Status**: ✅ Community-tested  
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the already-localized **X99-XD3** BIOS base [`bak/X9XD3003_ZH_16M.bin`](bak/X9XD3003_ZH_16M.bin) (`V2.11 / MB-202605072026`) following the [X99-TF V3R Mod](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) architecture. Completely preserves the base localization, bitmap font, boot LOGO, and factory IFD/ME, while adding PowerCut power-limit spoofing, full-dynamic turbo unlock, independent IA/CLR undervolting, and native ReBAR.

---

## ✨ What Does This Flash Bring?

- **Player-Focused Chinese–English Reference & Annotation UI**: Concise professional Chinese in the left pane; the right pane pins `[Original English Name]` on the top line, with practical `[本固件]` ("This Firmware") notes on key items. Preserves the base Chinese UI and built-in 16px bitmap font with 0 missing glyphs across the firmware.
- **E5 v3 All-Core Turbo Unlock + PowerCut Power-Limit Spoofing + Independent IA/CLR Undervolting**: Built-in `A134C001` full-dynamic engine with triple-gated `PowerCut` power-limit unlock (more stable under 18-core FPU full load), allowing independent Core (IA) and Ring/Cache (CLR) negative voltage offsets (`20–110 mV`); automatically skips multiplier unlock and PowerCut on E5 v4 CPUs while keeping dynamic voltage tuning.
- **Official Native Resizable BAR**: Base `PciBus` already supports ReBAR natively; the firmware enables `Above 4G` and `Resizable BAR` while disabling `CSM` by default. No `ReBarState.exe` needed, and it survives CMOS clears.
- **Out-of-the-Box Stability Tuning**: Master OC switch enabled and voltage offsets set to `0 mV` by default for zero-risk startup; Package C-State restored to factory-matching `C0/C1` with `C3/C6` disabled to prevent low-load droop freezes; hidden OC and memory menus unlocked. Includes a Stock-Defaults edition image for legacy GPUs without GOP.
- **Win11 24H2/25H2 Microcode Safe Bypass**: Bundled with `WIN11_MCUPDATE_TOGGLE.bat`, using a Microsoft WHQL-signed placeholder replacement to avoid Automatic Repair boot loops caused by deleting system files directly.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Hardware Specs**: Confirm your board is **Angxun X99-XD3 (16 MB SPI Flash)** before flashing. Never blind-flash across different board revisions.
> 3. **Prefer Flashing Only the 8 MB BIOS Region**: Preferentially run **`FLASH_WINDOWS_XD3_BIOS_ONLY.bat`** (automatically backs up the original BIOS to `BACKUP_BIOS_PRE_XD3.BIN`), leaving factory IFD/ME and NIC MAC untouched for lower risk and easy rollback.

---

## 🚀 3-Step Flashing & Setup

### Step 1: One-Click Flash (Windows)

1. Place the extracted `Angxun-X99-XD3` folder in a **short ASCII-only path** (e.g., `D:\XD3\`).
2. Right-click **`FLASH_WINDOWS_XD3_BIOS_ONLY.bat`** → **Run as administrator** (the script automatically backs up `BACKUP_BIOS_PRE_XD3.BIN`).
3. Enter **`1`** (Sweet-Spot edition `XD3ZH_8M.bin`) or **`2`** (Stock-Defaults edition `XD3ZH_DEF_8M.bin`) when prompted, press **`Y`** when FPT asks for confirmation, and wait for completion.

> **Alternative Methods**: To flash the full 16 MB image, run **`FLASH_WINDOWS_XD3_FULL.bat`** to flash `XD3ZH.ROM`; in DOS, copy the files to the root of a FreeDOS USB drive, run **`X_XD3.bat`**, and press `Y`.

### Step 2: Clear CMOS & Tune Undervolt as Needed

1. After flashing, power off, disconnect AC power, and clear CMOS once — or reboot into BIOS, **Load Optimized Defaults**, and save & reboot.
2. At this point, `超频功能总开关` (`OverClocking Feature`), `大于 4G 地址解码` (`Above 4G Decoding`), `Resizable BAR 支持` (`Re-Size BAR Support`), `CSM` disabled, and `Package C0/C1 limit / C3 disabled / C6 disabled` are already active, starting safely at `0 mV` default voltage offset.
3. Enter **`Intel 平台设置 → 超频设置` (`Intel Platform Setup → OverClocking Feature`)** to adjust undervolting and multipliers as needed:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended | Description |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo and undervolting; set to `禁用` (`Disabled`) to bypass all modifications |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto max) or `36` | `0` automatically unlocks max all-core turbo; set a manual cap to reduce sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress testing from `-50 mV` (`20–110 mV` range, `5 mV` steps) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` or `29` (default `0` = auto ceiling) | Stepping down 1–2 bins significantly improves cache and IMC stability under heavy high-capacity RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / **`[-]`** | Avoid undervolting cache too deeply with high-capacity RAM to prevent WHEA errors (`20–110 mV` range, `5 mV` steps) |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C0/C1 状态` / `禁用` / `禁用` (`C0/C1 state` / `Disable` / `Disable`, default) | Factory-matching low-latency Package C-State; paired with C3/C6 disabled to prevent voltage-droop freezes during rapid light/heavy load transitions under heavy undervolting |

> [!WARNING]
> **When adjusting voltages, `偏移符号` (`Offset Prefix`) MUST be set to `[-]`!** This firmware only applies negative offsets; selecting `[+]` is ignored (no overvoltage is applied).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Toggle (E5 v3 Turbo Unlock Only)

> If you are using an **E5 v4 processor**, you do not need the microcode bypass script and can skip directly to verifying in Windows.

1. In Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → **Run as administrator**, and press **`Y`** to enable the Microsoft-signed microcode bypass (**NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**).
2. Reboot and open **HWiNFO / CPU-Z / GPU-Z** to verify all-core turbo, IA/CLR negative offsets, and Resizable BAR are active (no need to run `ReBarState.exe`).

---

## ❓ FAQ & Rollback

- **Q: Black screen, cannot boot into Windows, or stuck booting back into BIOS after flashing?**
  - Power off, disconnect power, and clear CMOS once.
  - If an older GPU / mining card / non-GOP GPU gives a black screen with CSM disabled, re-flash and select **`[2]` Stock-Defaults Edition** (`XD3ZH_DEF_8M.bin`), which keeps CSM enabled by default for safe display output.
  - If it loops back into BIOS instead of booting Windows, your OS drive is likely **MBR-partitioned** while the Sweet-Spot edition disables CSM by default: temporarily re-enable CSM in BIOS, or losslessly convert the OS drive to GPT.
- **Q: GPU-Z still shows Resizable BAR as `Disabled` in Windows?**
  - Confirm your GPU and driver support ReBAR (e.g., RTX 30/40, RX 6000/7000, Intel Arc, etc.) and that Windows boots in pure UEFI mode (`CSM` disabled, GPT OS drive).
  - Verify `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are both `启用` (`Enabled`) in BIOS. This build uses native ReBAR — do not run `ReBarState.exe`.
  - **Special Note for NVIDIA Turing GPUs (GTX 16xx / RTX 20xx / CMP 30HX / CMP 40HX)**: Turing stock VBIOS does not expose PCIe Extended Capability `0x15` (Resizable BAR), so even with `Above 4G` and `Re-Size BAR Support` enabled and `CSM` disabled on the board side, GPU-Z will still report `Resizable BAR enabled in BIOS: No` and `BAR1: 64 MB`. These GPUs require injecting [`terminatorul/NvStrapsReBar`](https://github.com/terminatorul/NvStrapsReBar):
    1. Open `XD3ZH_8M.bin` in **UEFITool 0.28.0 (non-NE)**, locate the `FV_MAIN` volume containing `PciBus` (GUID `3C1DE39F-D207-408A-AACC-731CFB7F1DD7`, approx. `1.71 MB` free space reserved at the end), right-click the last module in that volume (`SnowModBrandDxe`) → `Insert after...` to insert **`NvStrapsReBar.ffs`** (~13.3 KB), and save as a new image (e.g., `XD3ZH_8M_NvStraps.bin`).
    2. Open an Administrator Command Prompt to back up and flash only the 8 MB BIOS region: `fptw64.exe -d BACKUP_BIOS_PRE_NVSTRAPS.BIN -bios`, then `fptw64.exe -f XD3ZH_8M_NvStraps.bin -bios`.
    3. In Windows, run `NvStrapsReBar.exe` as Administrator (enter `E` → `S` → `Q` in sequence; if ineffective after reboot, try `P` to set the PCI-side BAR size manually), and import the Turing ReBAR profile in [NVIDIA Profile Inspector](https://github.com/Orbmu2k/nvidiaProfileInspector) (`rBAR - Feature = 1`, `rBAR - Options = 1`, `rBAR - Size Limit = 0`; CMP 30HX users can also run `Setup_ReBar_CMP30HX.bat` from [`ngthaihoc/CMP30HXmodtoGEN2`](https://github.com/ngthaihoc/CMP30HXmodtoGEN2) to automate this and profile persistence).
    4. After rebooting, check **`BAR1`** expansion in GPU-Z `Advanced → PCIe Resizable BAR` or `nvidia-smi -q -d memory` (e.g., `8192 MiB` is typical for a 6 GB card; `BAR0` staying at `16 MB` is normal).
    5. **Notes**: Changing any BIOS setting automatically invalidates `NvStrapsReBar` and requires re-enabling it in Windows; disable `NvStrapsReBar` before swapping or adding GPUs; if an incompatible BAR size prevents POST, clear CMOS (or roll the BIOS date back by one year) to disable it and recover automatically.
- **Q: How do I roll back to my pre-flash backup or the original localized base image?**
  - **Restore pre-flash backup (recommended)**: Open an Administrator Command Prompt in the kit directory and flash the auto-generated backup: `fptw64.exe -f BACKUP_BIOS_PRE_XD3.BIN -bios`.
  - **Restore original localized base image**: Copy [`bak/X9XD3003_ZH_16M.bin`](bak/X9XD3003_ZH_16M.bin) to the kit root directory and run `fptw64.exe -f X9XD3003_ZH_16M.bin`.
  - **Restore stock Win11 Intel microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** again and press **`R`** for one-click lossless restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Details</summary>

Deeply customized from the already-localized **X99-XD3** BIOS base `X9XD3003_ZH_16M.bin` (`$FID = X9XD3003`, SMBIOS `INTEL / X99-XD3 / V2.11 / MB-202605072026`) following the [X99-TF V3R Mod](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) architecture, completely preserving the base localized UI, bitmap font, boot LOGO, factory IFD/ME, and SMBIOS/DMI info.

1. **Factory Base + Full Localization & DMI/IFD/ME Preservation**:
   - The first 8 MB (Flash Descriptor / IFD + Intel ME) of `XD3ZH.ROM` is byte-for-byte identical to the base `X9XD3003_ZH_16M.bin`;
   - The upper 8 MB BIOS region completely preserves the base `AMITSE` (with built-in `103` narrow + `814` wide 16px bitmap font), `DAF4BF89` static SMBIOS data (`INTEL / X99-XD3 / V2.11 / MB-202605072026`), `Logo.bmp`, and all stock UEFI drivers;
   - Added `[本固件]` practical behavior notes to right-pane help entries in `Setup` (3 items) and `Platform` (13 items), verified with 100% character coverage against the built-in `AMITSE` font (**0 missing glyphs across the firmware**).
2. **`A134C001` Full-Dynamic Menu-Linked Turbo Unlock & IA/CLR Independent Undervolt Engine**:
   - Precisely relocated for the X99-XD3 `IntelSetup` struct (`DataSize = 0x17EC`, `OverClocking Feature = 0x163F`, `Core Max OC Ratio = 0x1661`, `Core Voltage Offset = 0x1665/0x1667`, `CLR Max OC Ratio = 0x169C`, `CLR Voltage Offset = 0x16A0/0x16A2`, `CLR Min Ratio = 0x17C8`), injected into `FV_MAIN` (GUID `A134C001-0001-4C34-9A00-000000000001`);
   - **Master Gate**: Bound to `超频功能总开关` (`OverClocking Feature`, `0x163F`, enabled by default); setting it to `禁用` (`Disabled`) bypasses all voltage and turbo modifications;
   - **IA / CLR Independent Undervolt**: Dynamically reads Core and Ring offset settings and writes `MSR 0x150` Plane 0 / Plane 2 independently (accepts only negative offsets `20–110 mV`, `5 mV` steps, `0 mV` default for zero risk);
   - **SDM Standard Hardware Check**: Strictly executes `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` and unlocks Haswell-EP all-core turbo only when `CPUID == 0x306F2` and `MSR 0x8B == 0`; automatically skips multiplier unlock on microcode-loaded CPUs such as E5 v4 while preserving dynamic voltage tuning;
   - **PowerCut Power-Limit Spoofing (`MSR 0x150` OC Mailbox, `EDX = 0x80000013 / EAX = 0x8000073F`)**: Under triple gating (`IntelSetup[0x163F] OverClocking Feature == 1` AND `CPUID(1).EAX == 0x000306F2` AND `(MSR 0x8B >> 32) == 0`), polls `MSR 0x150[63] RUN_BUSY` to zero, issues the Haswell-EP PowerCut unlock command, and reads back to verify `DL == 0`; executed strictly **before** setting `MSR 0x194[20] OC_LOCK` (`0x403180` stub → `0x403149` lock site), preventing mechanical power-limit throttling under 18-core FPU loads; skipped cleanly on `E5 v4` / microcode-loaded CPUs / disabled master switch;
   - **All-Core & Ring Multiplier Linking + Smart Power-Limit Relaxation (`MSR 0x610`)**: Automatically detects fused max single-core turbo and max Ring ratio, supporting dynamic `Core Max OC Ratio` / `CLR Max OC Ratio` / `CLR Min Ratio`; when `MSR 0x610[63] Lock == 0`, performs `Read-Modify-Write` to update only `PL1[14:0]/EN1[15]` and `PL2[46:32]/EN2[47]`, smoothly relaxing default TDP when unlocked to `PL1 = 220W / PL2 = 250W` (`1/8 W` encoding `0x6E0 / 0x7D0`, `PL2 >= PL1`), preserving higher manual limits, `Tau/Clamp` bits, and `PROCHOT`, and **never setting `bit 63 Lock`**.
3. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible)**:
   - Removes **only `0x000306F2` rev `0x0000003D`** (Haswell-EP production microcode) from the `FV_BB` microcode region (`17088572`) and FIT table (`0xFFD90000`), preserving `0x000306F1` (`0x80000013`), `0x000406F0` (`0x00000014`), and **`0x000406F1` rev `0x0B000038` (Broadwell-EP E5 v4 production)**.
4. **Official Native Resizable BAR (No `ReBarDxe` or `ReBarState.exe`)**:
   - Disassembly confirms base `PciBus` (`3C1DE39F`) natively contains the PCIe Extended Capability `0x15` Resizable BAR engine (linked to `Setup[0x0048] Above 4G Decoding` and `Setup[0x0049] Resizable BAR 支持`);
   - `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) default to **`启用` (`Enabled`)** and `CSM 兼容支持` (`CSM Support`) defaults to **`禁用` (`Disabled`)**, active out of the box after clearing CMOS without running `ReBarState.exe`.
5. **4-Store Out-of-the-Box Default Synchronization** (`FV_NVRAM (StdDefaults)`, `9221315B`, `FE612B72 ($SPF)`, and `Setup`/`Platform` IFR):
   - `OverClocking Feature = Enabled` (`0x163F = 1`), `Overclocking Lock = Disable` (`0x13FD = 1`)
   - `CPU C State = Enable` (`0x0069 = 1`), `Package C State limit = C0/C1 state` (`0x006C = 0`, restored to factory default to avoid deep C-state voltage-droop freezes while undervolting), `CPU C3 report = Disable` (`0x006D = 0`), `CPU C6 report = Disable` (`0x006E = 0`)
   - `Above 4G Decoding = Enabled` (`0x0048 = 1`), `Re-Size BAR Support = Enabled` (`0x0049 = 1`), `CSM Support = Disabled` (`0x0075 = 0`)
   - `ACPI Sleep State (S3) = Disabled` (`0x002A = 0`)
6. **Stock-Defaults Edition (`XD3ZH_DEF_8M.bin` / `XD3ZH_DEF.ROM`)**:
   - Preserves all modded features (Chinese–English reference & annotation UI + SimSun 16px font, `A134C001`/multi-rail undervolt, microcode cleanup, native ReBAR, hidden menu unlocks, and branding) while **restoring all 4 default stores to factory defaults** (CSM enabled, Above 4G/ReBAR disabled, etc.) for out-of-the-box compatibility with **legacy / non-GOP GPUs that fail to display when CSM is off**.
7. **Hidden Overclocking & Memory Menu Unlocks (`Platform` IFR)**:
   - Removes the `SUPPRESS_IF` restriction for non-K Xeon E5 CPUs on **`超频功能总开关` (`OverClocking Feature`, Form `0x03F0`)** (`OverclockingSupport == 0 → 0xFF`), ensuring Xeon CPUs can access core/ring multiplier and voltage menus directly under `Intel 平台设置`;
   - Also removes hidden restrictions on **`页面策略 / 内存训练` (`Page Policy / Memory Training`, Form `0x007D`)** and **`XE 倍频限制` (`XE Ratio Limit`, Form `0x0381`)**.
8. **Windows 11 24H2 / 25H2 Microsoft-Signed Microcode Safe Bypass (`WIN11_MCUPDATE_TOGGLE.bat`)**:
   - Replaces `mcupdate_GenuineIntel.dll` in-place with Microsoft's native WHQL-signed `mcupdate_AuthenticAMD.dll` (with automatic dual backup and `TrustedInstaller` ACL restoration), avoiding Automatic Repair loops caused by deleting or renaming the file directly.
9. **Binary Revision Notes (Rev `2026-12-04`, only 5 FFS modified; remaining 307 FFS byte-identical)**:
   - In-place incremental patch to `A134C001` PE32: added an 83 B `PowerCut` gated stub in the trailing free space of `.text@0x403000` (`0x403180`, `VirtualSize 0x177 → 0x1E0 ≤ SizeOfRawData 0x200`), patched 5 B at `0x403144` to `jmp 0x403180` (moving the original `mov ecx, 0x194` to the end of the stub), and recalculated PE CheckSum (`0x69A6 → 0xFA50`); `MSR 0x610` fallback thresholds remain unchanged at `205W/230W` (`0x6E0/0x7D0`);
   - Restored `IntelSetup[0x006C] Package C State limit` across all 4 default stores back to `C0/C1 state (0)`: `FV_NVRAM StdDefaults` tail node (`0x800304`), `9221315B` template, `FE612B72 ($SPF)` default record (`+0x18/+0x19`), and `Platform (ABBCE13D)` IFR `EFI_IFR_ONE_OF_OPTION` (`C0/C1` option `flags 0x00 → 0x30`, `C2` option `flags 0x30 → 0x00`, identical to stock `bak`);
   - Recompressed only changed bytes in the 3 LZMA containers (`9221315B` / `$SPF` / `Platform IFR`) while retaining the original 13 B LZMA headers (`props`/`dict`/`usize` unchanged), with zero FFS size or `FV_MAIN` layout shift; `AMITSE`, bitmap font, all localized strings, and `SMBIOS (DAF4BF89)` remain byte-identical (`missing_glyphs == 0`).

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Angxun-X99-XD3/
├─ XD3ZH_8M.bin                      # 8MB BIOS region image (recommended, preserves factory IFD/ME)
├─ XD3ZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS region (stock defaults, legacy GPU compatible)
├─ XD3ZH.ROM                         # 16MB full image (factory IFD/ME + modded BIOS region)
├─ XD3ZH_DEF.ROM                     # Stock-defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_XD3_BIOS_ONLY.bat   # Windows preferred: auto-elevate + backup + 8MB BIOS-only flash
├─ FLASH_WINDOWS_XD3_FULL.bat        # Windows fallback: auto-elevate + backup + full 16MB flash
├─ X_XD3.bat / X_XD3_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat         # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                         # Chinese documentation
└─ bak/
   └─ X9XD3003_ZH_16M.bin            # Original localized base image backup (16MB)
```

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`XD3ZH_8M.bin`** | 8,388,608 | `cdad1cd4d6a9d2014c4fdaafb1ce86df` | `6c03b1556f18dab773e49a90cde554528ee31cc8b0c0c0a79e6ac0b61c6e84b9` |
| **`XD3ZH_DEF_8M.bin`** | 8,388,608 | `d4dff5d34b97dd3076d33a05c5674c7b` | `45d989009e8ded8171bc29ded13da6d0ab844e03543a3ceef865863787bb9062` |
| **`XD3ZH.ROM`** | 16,777,216 | `4f56db8d2c127fb83ca35a074f8440c1` | `f142e3d41c783b5abb18ace9468785064baf93719356a9622129361927caddac` |
| **`XD3ZH_DEF.ROM`** | 16,777,216 | `ee0bf957e7ae3de0915ac9af504fe558` | `8bd616a71a03ff62ce5d5a0269fcc42924873d7e37b02269f1a8fe9ac1336934` |
| [`bak/X9XD3003_ZH_16M.bin`](bak/X9XD3003_ZH_16M.bin) | 16,777,216 | `3eae0638019b24f40311fcc36a4629c3` | `db1ed70886abff3ef781e964ddb2d4af69406cedefc78393a744fccbfbf3a0d5` |

</details>
