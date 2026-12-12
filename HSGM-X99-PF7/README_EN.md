# HSGM X99-PF7 (Custom BIOS)

> **Supported Board**: HSGM (Huoshengeming) X99-PF7 (Single-Socket LGA2011-3, 16 MB SPI Flash, `$FID = G3X99911`)  
> **Verification Status**: ✅ Community-tested  
> **Quick Entry**: [📦 Download One-Click Flash Kit (X99-PF7-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the already-localized HSGM X99-PF7 firmware [`bak/火神革命X99_PF7_ZH_16M.rom`](bak/火神革命X99_PF7_ZH_16M.rom). **Eliminates the hassle of manually attaching external EFI turbo-unlock drivers** — once flashed, you can directly adjust Core/Cache undervolting and multiplier locks inside the localized BIOS UI, with both a **`ReBarDxe` edition** and a **tool-free Native ReBAR edition** available.

## ✨ What Does This Flash Bring?

- ⚡ **E5 v3 All-Core Turbo Unlock + Independent Core/Cache Undervolting**: Built-in `A134C001` full-dynamic turbo engine; no external EFI needed — tune Core (IA) and Ring/Cache (CLR) negative offsets and all-core multipliers directly in BIOS; also preserves E5 v4 microcode so v4 CPUs work as drop-in replacements.
- 🚀 **Dual ReBAR Editions (Including Tool-Free Native Edition)**: Offers both **`PF7ZH_NATIVE` Native Edition** (recommended, active out of the box after clearing CMOS with no extra tool required) and **`PF7ZH` ReBarDxe Edition** (run `ReBarState.exe` in Windows and enter `32` to enable).
- 🔓 **Hidden Overclocking & Memory Menus Unlocked**: Directly unlocks the previously hidden `超频设置` (`OverClocking Feature`), `页面策略 / 内存训练` (`Page Policy / Memory Training`), and `XE 倍频限制` (`XE Ratio Limit`) menus for intuitive voltage and multiplier tuning.
- 🌐 **Player-Focused Chinese–English Reference & Annotation UI**: Concise professional Chinese in the left pane; the right pane pins `[Original English Name]` on the top line, with practical `[本固件]` ("This Firmware") notes on key items. Completely preserves the stock Chinese UI, boot Logo, and `HSGM` board branding with 0 missing glyphs across all characters.
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Win11 Microcode Safe Bypass**: Enables the master turbo switch by default, disables S3 sleep, and optimizes the C2 state to prevent voltage-droop reboots; bundled with `WIN11_MCUPDATE_TOGGLE.bat` for one-click safe Win11 24H2/25H2 microcode bypass without risking unbootable OS repairs from deleting system files.

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model**: Flashing carries risk! Confirm your board is **HSGM (Huoshengeming) X99-PF7 (16 MB SPI Flash)** and do not blind-flash across models. While this release has been community-verified on real hardware, still ensure stable power (UPS) and keep your backup file safe.
> 2. **Know How to Choose Among the Firmware Editions**: The flash script presents `[1]`–`[4]` (plus optional `[5]`/`[6]`):
>    - **`[3]` Native ReBAR Sweet-Spot Default Edition (`PF7ZH_NATIVE_8M.bin`, top recommendation for modern GPUs)**: Disables CSM by default, enables Above 4G and native ReBAR, taking effect right after clearing CMOS **without running `ReBarState.exe`**.
>    - **`[1]` ReBarDxe Sweet-Spot Default Edition (`PF7ZH_8M.bin`)**: Uses the `ReBarDxe` approach with CSM disabled by default; requires running `ReBarState.exe` once in Windows and entering `32` to enable ReBAR.
>    - **`[2]` / `[4]` Stock-Defaults Editions (`*_DEF_*`, legacy GPU compatible)**: Keeps all modded features and localized menus while restoring defaults to stock factory values (CSM enabled, Above 4G/ReBAR disabled), **specifically for legacy / non-GOP GPUs that black-screen when CSM is disabled**.
> 3. **Prefer Flashing Only the 8 MB BIOS Region**: After extracting, place the folder in a **short ASCII-only path** (e.g., `C:\PF7\`) and preferentially run **`FLASH_WINDOWS_PF7_BIOS_ONLY.bat`** to flash only the 8 MB BIOS region — preserving your board's factory IFD/ME and NIC MAC address with lowest risk.

## 🚀 3-Step Flashing & Setup

### Step 1: One-Click BIOS Flash

1. Extract the downloaded kit to a short ASCII-only path (e.g., `C:\PF7\`, never on a non-ASCII Desktop or long path with spaces).
2. Right-click **`FLASH_WINDOWS_PF7_BIOS_ONLY.bat`** → **Run as administrator**.
3. Enter the number matching your GPU and preference (for modern UEFI GPUs, **`3`** Native ReBAR Sweet-Spot edition is recommended for tool-free operation after clearing CMOS; choose `4` or `2` for legacy GPUs to avoid a black screen). Confirm when prompted and the script automatically backs up your BIOS to `BACKUP_BIOS_PRE_PF7.BIN`; press **`Y`** when FPT asks to proceed.
4. Reboot when prompted after flashing finishes. (If a full 16 MB flash is genuinely needed, use `FLASH_WINDOWS_PF7_FULL.bat`, or `X_PF7.bat` on a DOS bootable drive.)

### Step 2: Clear CMOS & Beginner Undervolt Guide

1. After flashing and rebooting, **power off, unplug AC power, and clear CMOS once** (or enter BIOS, load Optimized Defaults, and save & reboot) so the new firmware defaults take full effect.
2. At this point, the master turbo switch, relaxed power limits (default `PL1 = 220W / PL2 = 250W`), C2 droop protection, and ReBAR (Sweet-Spot editions) are active, starting safely at `0 mV` default undervolt.
3. To undervolt for lower temps or set custom multipliers, enter BIOS: **`Intel 平台设置 → 超频设置` (`Intel Platform Setup → OverClocking Feature`)**:

| Setting (`Intel 平台设置 → 超频设置`) | Beginner Recommended | Plain-English Note |
|---|---|---|
| `超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, enabled by default) | Master gate for turbo unlock and voltage tuning; set to Disabled to turn everything off |
| `核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto max) or target ratio | `0` automatically unlocks max all-core turbo; enter `12–45` manually to cap temps/noise |
| `核心电压偏移` / `偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress testing from `-50 mV` in `5 mV` steps (supports `-20 ~ -110 mV`) |
| `环形总线最大倍频` (`CLR Max OC Ratio`) | `0` (auto `30x`) or `28 / 29` | Stepping down 1–2 bins noticeably improves stability with large quad-channel RAM kits |
| `环形总线电压偏移` / `偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | Do not undervolt cache too aggressively to avoid WHEA BSODs (supports `-20 ~ -110 mV`) |
| `封装 C 状态限制` / `CPU C6 报告` (`Package C State limit` / `CPU C6 report`) | `C2 状态` / `禁用` (`C2 state` / `Disable`, default) | Prevents black-screen reboots during idle or rapid load transitions under heavy undervolting |

> [!WARNING]
> **When undervolting, `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (negative)!** Choosing the wrong sign causes overvoltage or an ignored setting; test stability with stress tools (e.g., AIDA64 / Prime95 / R23) rather than dropping too low in one step.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Safe Bypass & Verify ReBAR

1. In Windows, double-click **`WIN11_MCUPDATE_TOGGLE.bat`** in the kit directory and press **`Y`** to enable the Microsoft-signed microcode bypass (solves Win11 24H2/25H2 automatically restoring microcode and breaking turbo unlock; **NEVER delete `mcupdate_GenuineIntel.dll` directly in `System32`**, or you risk an Automatic Repair loop).
2. **Enabling ReBAR (depends on your choice in Step 1)**:
   - If you flashed **`PF7ZH_NATIVE_8M.bin` / `PF7ZH_NATIVE.ROM`** (options `[3]`/`[4]`, Native `PciBus` edition): **Do not run `ReBarState.exe`** — it takes effect directly after clearing CMOS (`PF7ZH_NATIVE_DEF*` requires manually enabling Above 4G and disabling CSM in BIOS).
   - If you flashed **`PF7ZH_8M.bin` / `PF7ZH.ROM`** (options `[1]`/`[2]`, `ReBarDxe` edition): Right-click **`ReBarState.exe`** → **Run as administrator**, enter **`32`**, and press Enter.
3. **Reboot** and open HWiNFO / CPU-Z / GPU-Z to confirm all-core turbo, IA/CLR negative offsets, and Resizable BAR are all active.

## ❓ FAQ & Rollback

**Q: Fails to boot, hangs on POST, or black-screens so I cannot enter BIOS?**
- Most black screens occur because legacy GPUs do not support pure UEFI (no display output when CSM is disabled). First power off, remove the CMOS battery to clear CMOS; if still black, use a modern GOP-capable GPU or external programmer to flash **`[2]` / `[4]` Stock-Defaults Edition (`PF7ZH_DEF_8M.bin` / `PF7ZH_NATIVE_DEF_8M.bin`)**, which keeps CSM enabled by default for legacy GPU display out of the box.

**Q: GPU-Z still shows Resizable BAR as Disabled in Windows?**
- First verify `大于 4G 地址解码` (`Above 4G Decoding`) is enabled and `CSM 兼容支持` (`CSM Support`) is disabled in BIOS. If you flashed `PF7ZH_8M.bin` (option `[1]` `ReBarDxe` edition), clearing CMOS resets the state variable — run **`ReBarState.exe`** as Administrator again, enter **`32`**, and reboot (no need on the `PF7ZH_NATIVE_8M.bin` native edition).

**Q: How do I roll back to my pre-flash backup or the original base firmware?**
1. **Method 1 (recommended, restore pre-flash backup)**: In an Administrator terminal inside a short ASCII-only directory, restore the 8 MB backup automatically saved by the flash script:
   `fptw64.exe -f BACKUP_BIOS_PRE_PF7.BIN -bios`
2. **Method 2 (flash back the original localized base)**: Copy [`bak/火神革命X99_PF7_ZH_16M.rom`](bak/火神革命X99_PF7_ZH_16M.rom) to the current ASCII-only directory, rename it to `PF7_ORIG.rom`, and run:
   `fptw64.exe -f PF7_ORIG.rom`
3. **Restore stock Win11 microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** for one-click lossless restoration of the stock Intel microcode.

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Details</summary>

Deeply customized from the already-localized firmware `火神革命X99_PF7_ZH_16M.rom` (SMBIOS ID `HSGM`, AMI Aptio V `5.11`, `$FID = G3X99911`, build date `06/28/2021`) following the [X99-TF V3R Mod](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) architecture.

1. **Zero Changes to Factory Hardware Regions + Full Preservation of Base Chinese UI & Bitmap Font**:
   - The first 8 MB (`0x00000000–0x007FFFFF`, Flash Descriptor / IFD + Intel ME) of `PF7ZH.ROM` is byte-for-byte identical to the base `火神革命X99_PF7_ZH_16M.rom`;
   - Completely preserves base `DAF4BF89` SMBIOS (`HSGM`), boot Logo, and `AMITSE` 16px bitmap font (`905` glyphs), adding `[本固件]` effective-range notes to right-pane help on key OC/voltage/C-State/ReBAR items (verified **0 missing glyphs** across all characters);
   - Cleaned dirty NVRAM leftover from the original live dump (such as foreign-machine `MemoryConfig0..A` memory training data and `Boot0000..0004` boot entries), resetting `FV[0]` to clean factory `StdDefaults` and clearing `FV[1]` to avoid memory training conflicts when flashed onto other boards.
2. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible)**:
   - Removed only `0x306F2` (Haswell-EP production `rev 0x3D`) from the `FV_BB` microcode container (`17088572`) and FIT table (`0xFFD90000`), ensuring Haswell-EP boots with `MSR 0x8B = 0`;
   - Completely preserves `0x306F1` (`rev 0x80000013`), `0x406F0` (`rev 0x14`), **`0x406F1` (`rev 0x0B000038`, Broadwell-EP E5 v4 production)**, and the trailing `MPDT` table for drop-in E5 v4 CPU support.
3. **`A134C001` Full-Dynamic Menu-Linked Turbo Unlock & IA/CLR Independent Undervolt Engine**:
   - Item-by-item verification confirmed PF7's `IntelSetup` struct (`GUID = EC87D643-EBA4-4BB5-A1E5-3F3E36B20DA9`, `DataSize = 0x17CB`) and all 9 key field offsets match X99-TF V3.0 identically (`OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644/0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F/0x1681`, `CLR Min Ratio = 0x17A7`);
   - **Master Gate**: Bound to `超频功能总开关` (`OverClocking Feature`, enabled by default); setting it to `禁用` (`Disabled`) bypasses all voltage and turbo modifications;
   - **IA / CLR Independent Undervolt**: Dynamically reads Core/Ring offset settings and writes `MSR 0x150` Plane 0 / Plane 2 independently (supports `-20 ~ -110 mV`, `5 mV` steps, `0 mV` default for zero risk);
   - **SDM Standard Hardware Check**: Strictly executes `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` and unlocks all-core turbo only when `CPUID == 0x306F2` and `MSR 0x8B == 0`; automatically skips multiplier unlock on microcode-loaded CPUs such as E5 v4;
   - **All-Core Multiplier & Ring/Uncore Dynamic Linking**: `核心最大超频倍频` (`Core Max OC Ratio`) defaults to `0` to unlock to the fused max single-core turbo automatically, or accepts `12–45` for manual capping broadcast to `MSR 0x1AD / 0x1AE / 0x1AF`; `CLR Max/Min Ratio` dynamically writes `MSR 0x620`;
   - **Smart Power-Limit Relaxation (`MSR 0x610`)**: When unlocked, smoothly relaxes default TDP below the sweet-spot threshold up to `PL1 = 220W / PL2 = 250W`, while preserving higher user settings or active locks in `SOCKET RAPL Config`; finally sets `MSR 0x194` bit 20 (`OC_LOCK`).
4. **Hidden Overclocking & Memory Menu Unlocks (`Platform` IFR)**:
   - Removes the `SUPPRESS_IF` restriction for non-K Xeon E5 CPUs on **`超频设置` (`OverClocking Feature`, Form `0x03F0`)** so Xeon CPUs can access core/ring multiplier and voltage menus directly;
   - Also removes hidden restrictions on **`页面策略 / 内存训练` (`Page Policy / Memory Training`)** and **`XE 倍频限制` (`XE Ratio Limit`)**.
5. **Resizable BAR Support (Dual Editions Available)**:
   - **`PF7ZH.ROM` / `PF7ZH_8M.bin` (`ReBarDxe` + `ReBarState.exe` Edition)**: Preserves stock `PciBus` and injects `ReBarDxe` (`A8EE1777-A4F5-4345-9DA4-13742084D31E`); run the bundled `ReBarState.exe` in Windows and enter `32` to enable ReBAR;
   - **`PF7ZH_NATIVE.ROM` / `PF7ZH_NATIVE_8M.bin` (New: Native `PciBus` Edition)**: Removes `ReBarDxe`, transplants the same-lineage native ReBAR `PciBus` (`3C1DE39F`), and binds ReBAR to `大于 4G 地址解码` (`Above 4G Decoding`, `Setup[0x1E]`), enabled by default with `CSM` disabled — **active out of the box after clearing CMOS without running `ReBarState.exe`**.
6. **4-Store Out-of-the-Box Default Synchronization** (`FV[0]` factory NVRAM, `9221315B`, `FE612B72 ($SPF)`, and `Setup`/`Platform` IFR):
   - `超频功能总开关 (OverClocking Feature) = 启用` (`IntelSetup+0x161E = 1`, `0 mV` default undervolt for zero risk)
   - `超频锁定 (Overclocking Lock) = 禁用` (`IntelSetup+0x13DC = 1`)
   - `CPU C 状态 (CPU C State) = 启用` (`IntelSetup+0x0069 = 1`)
   - `封装 C 状态限制 (Package C State limit) = C2 状态` (`IntelSetup+0x006C = 1`)
   - `CPU C3 报告 / CPU C6 报告 = 禁用` (`IntelSetup+0x006D = 0`, `0x006E = 0`)
   - `大于 4G 地址解码 (Above 4G Decoding) = 启用` (`Setup+0x001E = 1`)
   - `CSM 兼容支持 (CSM Support) = 禁用` (`Setup+0x004A = 0`)
   - `ACPI 睡眠状态 (ACPI Sleep State / S3) = 禁用挂起` (`Setup+0x000A = 0`, prevents S3 wake from losing MSR state)
   - **Stock-Defaults Editions (`*_DEF_*`)**: Preserve all modded features while restoring all 4 default stores to factory defaults (CSM enabled, Above 4G/ReBAR disabled, etc.).
7. **Windows 11 24H2 / 25H2 Microsoft-Signed Microcode Safe Bypass (`WIN11_MCUPDATE_TOGGLE.bat`)**:
   - Replaces `mcupdate_GenuineIntel.dll` in-place with Microsoft's native WHQL-signed `mcupdate_AuthenticAMD.dll` (dual backup and `TrustedInstaller` ACL restoration), avoiding Automatic Repair loops caused by deleting or renaming the microcode DLL directly.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
HSGM-X99-PF7/
├─ PF7ZH_8M.bin                    # 8MB BIOS region image (ReBarDxe edition, requires ReBarState.exe)
├─ PF7ZH_DEF_8M.bin                # Stock-defaults 8MB BIOS region (stock defaults, legacy GPU compatible)
├─ PF7ZH.ROM                       # 16MB full image (ReBarDxe edition, factory IFD/ME + modded BIOS region)
├─ PF7ZH_DEF.ROM                   # Stock-defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ PF7ZH_NATIVE_8M.bin             # 8MB BIOS region image (New: transplanted native PciBus ReBAR bound to Above 4G, no ReBarState.exe)
├─ PF7ZH_NATIVE_DEF_8M.bin         # Stock-defaults 8MB BIOS region (stock defaults, legacy GPU compatible)
├─ PF7ZH_NATIVE.ROM                # 16MB full image (New: transplanted native PciBus ReBAR, factory IFD/ME + modded BIOS region)
├─ PF7ZH_NATIVE_DEF.ROM            # Stock-defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_PF7_BIOS_ONLY.bat # Windows preferred: auto-elevate + backup + 8MB BIOS-only flash
├─ FLASH_WINDOWS_PF7_FULL.bat      # Windows fallback: auto-elevate + backup + full 16MB flash
├─ X_PF7.bat / X_PF7_NOBACKUP.bat  # DOS: full 16MB flash scripts
├─ ReBarState.exe                  # ReBAR enable utility (only needed for PF7ZH edition, not PF7ZH_NATIVE)
├─ WIN11_MCUPDATE_TOGGLE.bat       # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                       # Chinese documentation
└─ bak/
   └─ 火神革命X99_PF7_ZH_16M.rom   # Original already-localized PF7 base backup
```

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`PF7ZH_8M.bin`** | 8,388,608 | `068bcc92e7901fb47ca22fb999a024cd` | `315d0d8c0d283f231bc1b756b0d00090455253aee3b1c9e59d3f7c0b6e57ec23` |
| **`PF7ZH_DEF_8M.bin`** | 8,388,608 | `76325a573d4b855abb62b2370507d2d9` | `3e13eef955da2b773d6b827ab4eed14545d3ef0c3db9b73aab1e50d0046dc7e2` |
| **`PF7ZH.ROM`** | 16,777,216 | `6a81c72ba92bddbb9967d9fd5128c7b2` | `7b903f92e2ad31695e5398be7330dc6b2e0e60406e159b005f4d971bf1724935` |
| **`PF7ZH_DEF.ROM`** | 16,777,216 | `e660e01fa9d79bef67f4cca64ba61491` | `dff13e2926fdc619d8c9dbbc337d22652f1ab0f7579e88b44734d61a3173a73f` |
| **`PF7ZH_NATIVE_8M.bin`** | 8,388,608 | `ca754ab34ac68a967bdd17ee238ef3a0` | `9975bf95f7e3b99304bca4601b0125a36511febb01c8b5e6f45988fa7d2c1581` |
| **`PF7ZH_NATIVE_DEF_8M.bin`** | 8,388,608 | `4972d8ef18faf5805c9f2d2fe9be0dbe` | `00d338f2ff34fc01b7a229549e9d57d864d07d06f1ccc8a67980879a2bdf51d2` |
| **`PF7ZH_NATIVE.ROM`** | 16,777,216 | `8baa90d151eed5e05dacf8b6ec19eac0` | `dfe83838cea3f8daae7959dc2fab66407a3b11d09c339c9f1d047e9ea7c39ed8` |
| **`PF7ZH_NATIVE_DEF.ROM`** | 16,777,216 | `e5805f70c08cb4f5f6e56555a8ec356f` | `c30e90360b4e986251d24dc6fbfd237b9ea4d84af71cf8dd7dff262e38807944` |
| [`bak/火神革命X99_PF7_ZH_16M.rom`](bak/火神革命X99_PF7_ZH_16M.rom) | 16,777,216 | `fbf57795d7b1e7a485ce62be4cd17007` | `632fbe04aaaee3c679e19e4b0da9de357d9815eabd9b415d9743d0c9853cf888` |

</details>
