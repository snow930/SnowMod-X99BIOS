# JGINYUE X99M-PLUS D4 V5.X (Custom BIOS)

> **Supported Motherboard**: JGINYUE X99M-PLUS D4 V5.X (`$FID = X9MP2014`, 2024-06-14 package, Single-Socket LGA2011-3 DDR4, 16 MB SPI Flash)
>
> **Verification Status**: `⚠️ Untested on real hardware` (all FV/FFS checksums, HII/IFR structures, zero-missing-glyph bitmap font, and 4-store defaults sync fully verified, awaiting real-hardware power-on feedback)
>
> **Quick Entry**: [📦 Download One-Click Flash Kit (`X99M-PLUS-D4-flash-kit.zip`)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip) ｜ [中文说明](README.md)

A dynamic all-core turbo unlock BIOS deeply customized from the official JGINYUE **2024-06-14 X99M PLUS D4 V5.X stock base image** [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin), featuring an out-of-the-box Chinese–English reference & annotation UI. Frees you from the fixed `-30 mV` non-tunable limitation of the official turbo package—tune 3-rail Core, Cache, and SA negative voltage offsets, ratios, and power limits directly inside the Chinese BIOS menu, with native Resizable BAR included.

---

## ✨ What This Mod Brings

- **Dynamic All-Core Turbo Unlock + Independent 3-Rail IA / CLR / SA Undervolt**: Replaces the official fixed `-30 mV` static driver `Ser8989_DXETurboHack` with the `A134C001` v5 dynamic engine (keeping stock `PpmInitialize` untouched), allowing independent negative voltage offsets (`5–110 mV`, starting safely at `0 mV`) for **IA (CPU Core)**, **CLR (Ring/Cache)**, and **SA (Uncore/System Agent)** right inside the menu while synchronizing IFR PL1/PL2 and PCU CSR power limits; automatically skips ratio unlocking while retaining undervolting support when an E5 v4 CPU is installed.
- **Player-Focused Chinese–English Reference & Annotation Menu**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right pane, and `[本固件]` practical effect notes on key items; preserves the `F3 / F4` hotkey scheme and embeds a `SimSun 16px` bitmap font (0 missing glyphs across the entire firmware).
- **Native Resizable BAR Out of the Box (Tool-Free)**: The stock `PciBus` natively includes a Resizable BAR engine. This build enables `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) and disables `CSM 兼容支持` (`CSM Support`) by default—active directly after clearing CMOS, **no need to run `ReBarState.exe`**.
- **Hidden Menus Unlocked + Stability Defaults Tuned**: Unlocks hidden `超频设置` (`OverClocking Feature`), `页面策略 / 内存训练` (`Page Policy / Memory Training`), and `XE 倍频限制` (`XE Ratio Limit`) menus; enables Package `C2` state and disables `C3/C6`, S3 sleep, and redundant PCIe ASPM/L1 power saving by default to reduce light-load idle freezes and voltage-droop risks under heavy undervolting.
- **Stock Low-Level Base Preserved + Win11 Anti-BSOD Script**: Lower 8 MB (IFD/ME) is byte-for-byte identical to the official release, preserving SmartFan control, the NVMe/TPM stack, and stock drivers; includes `WIN11_MCUPDATE_TOGGLE.bat` for safe one-click OS microcode update bypass.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **This release is currently `⚠️ Untested on real hardware`**: Double-check that your board is **JGINYUE X99M-PLUS D4 V5.X** (Single-Socket LGA2011-3, DDR4, 16 MB SPI Flash) before flashing; never cross-flash across models, and keep a stock backup or SPI programmer ready.
> 2. **Interactive Prompt Choice `[1]` Sweet-Spot Default vs `[2]` Stock Default (`_DEF`)**: The flash script asks you to pick a variant—**for modern UEFI-capable GPUs, choose `[1]` (Sweet-Spot Default)**, which disables CSM and enables Above 4G/ReBAR plus turbo efficiency tuning by default; if you use a **legacy GPU / non-GOP display card that shows no output with CSM disabled**, choose **`[2]` (Stock Default `X99MZH_DEF_8M.bin` / `X99MZH_DEF.ROM`)**, which preserves all modded features (SimSun 16px bitmap font, turbo/undervolt tuning, unlocked menus) while restoring stock default switches (CSM Enabled, Above 4G/ReBAR Disabled).
> 3. **Prefer the 8 MB BIOS-Only Flash Script ([`FLASH_WINDOWS_X99M_BIOS_ONLY.bat`](FLASH_WINDOWS_X99M_BIOS_ONLY.bat))**: Writes only the upper 8 MB BIOS region without touching the stock lower 8 MB IFD/ME—lowest risk, with automatic backup and read-back verification; place the folder in a **short ASCII-only path** (e.g. `C:\X99M\`) and run as Administrator, and never cut power during flashing.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Flash the Firmware
- **Windows Primary (8 MB BIOS Region Only)**: Place the folder in a short ASCII-only path (e.g. `C:\X99M\`), right-click [`FLASH_WINDOWS_X99M_BIOS_ONLY.bat`](FLASH_WINDOWS_X99M_BIOS_ONLY.bat) → **Run as Administrator**. Choose `[1]` Sweet-Spot Default (or `[2]` Stock Default for legacy GPUs); the script backs up `BACKUP_BIOS_PRE_X99M.BIN`, flashes `X99MZH_8M.bin`, and runs read-back comparison verification—press `Y` when FPT prompts.
- **Windows Full-Chip Flash (16 MB Fallback)**: To write the full 16 MB image, run [`FLASH_WINDOWS_X99M_FULL.bat`](FLASH_WINDOWS_X99M_FULL.bat) to flash `X99MZH.ROM`.
- **DOS Method**: Copy to the root of a FreeDOS USB drive, boot into DOS, run [`X_X99M.bat`](X_X99M.bat), and press `Y`.

### Step 2: Clear CMOS & Tune Undervolting / Ratios as Needed
1. After flashing, power off, unplug AC, and clear CMOS, or enter BIOS, press **`F3`** to Load Optimized Defaults, and press **`F4`** to Save & Exit;
2. By default, `超频功能总开关` (`OverClocking Feature`), `大于 4G 地址解码` (`Above 4G Decoding`), `Resizable BAR 支持` (`Re-Size BAR Support`), `CSM Disabled`, `Package C2 limit / C3 Disabled / C6 Disabled`, and `PCH DMI ASPM Disabled / PCIe L1 Disabled` are all active, **starting safely at `0 mV` undervolt**;
3. Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup → OverClocking Feature`) to adjust undervolting and ratios as needed:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Description |
| :--- | :--- | :--- |
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo unlock & voltage tuning; set to `禁用` (`Disabled`) to bypass for troubleshooting |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (Auto full turbo) or `36` | `0` automatically unlocks max all-core turbo; enter a manual cap to lower sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Prefix`) | `50` ~ `65` / `[-]` | Start stress stability testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` or `29` (default `0` = Auto ceiling) | Stepping down 1–2 bins noticeably improves cache & IMC stability under heavy large-RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Prefix`) | `35` ~ `45` / `[-]` | Avoid undervolting cache too deeply to prevent WHEA errors (`5 mV` steps, range `5–110 mV`) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Probes `0x80000310` before applying; safely skipped if locked on retail stepping (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 / C6 报告` (`Package C State limit / CPU C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2 state / Disabled / Disabled`, default) | Prevents voltage-droop freezes during load transitions under deep negative offsets |

> [!WARNING]
> **Must-Read Before Undervolting: `偏移符号` (Prefix) MUST be set to `[-]` (negative undervolt)!** Entering `[+]` is ineffective—always verify the prefix is `[-]` when tuning Core or CLR voltage offsets.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Windows 11 Microcode Bypass & Verify ReBAR
- Boot into Windows, right-click [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) → Run as Administrator, and press `Y` to enable the Microsoft-signed microcode bypass (run again to check status or press `R` for lossless restore; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**).
- This build uses official native `PciBus` Resizable BAR—**no need to run `ReBarState.exe`**. After rebooting, confirm all-core turbo unlock, independent IA/CLR/SA undervolt, and Resizable BAR are all active in HWiNFO / CPU-Z / GPU-Z.

---

## ❓ FAQ & Rollback

- **Q: Black screen / unable to enter OS after flashing, or older GPU shows no display?**
  - If you use a non-GOP legacy GPU and flashed `[1]` Sweet-Spot Default, disabling CSM by default may prevent display output. Clear CMOS first and use a modern GPU to enable `CSM 兼容支持` (`CSM Support`) in BIOS, or re-run the flash script and choose **`[2]` Stock Default (`X99MZH_DEF_8M.bin`)**.
  - If excessive undervolting prevents POST, simply **clear CMOS** to restore the default `0 mV` offset.

- **Q: GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Enter BIOS and confirm both `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are `启用` (`Enabled`), and `CSM 兼容支持` (`CSM Support`) is `禁用` (`Disabled`).
  - Also ensure Windows boots in pure UEFI mode on a GPT partition, and that your GPU supports ReBAR with updated drivers.

- **Q: How do I roll back to my pre-flash backup or the official stock base BIOS?**
  - **Restore pre-flash backup**: Use the `BACKUP_BIOS_PRE_X99M.BIN` auto-generated before flashing and run `fptw64.exe -f BACKUP_BIOS_PRE_X99M.BIN -bios` in an Administrator command prompt.
  - **Restore official stock base image**: Copy [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) to the current directory and run `fptw64.exe -f JGINYUE_X99M.bin` (or flash this 16 MB stock base image with an SPI programmer).
  - **Restore Win11 stock microcode**: Run [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) again and press `R` for one-click restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Mod Technical Details</summary>

1. **Stock Base + Full Preservation of Hardware Config & DMI/IFD/ME**
   - Source: <https://jginyue.com.cn/index/Article/show/cat_id/48/id/76>, stock base `JGINYUE_X99M.bin` inside the package, `$FID = X9MP2014`, SMBIOS `JGINYUE / X99M-PLUS D4 / V5.3 / MB-202401172024`, integrated with `JX_BIOS.bin`'s `0x306F2` microcode cleanup and FIT update, deeply customized following the [X99-TF V3R Mod](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) architecture.
   - The lower 8 MB (`0x00000000–0x007FFFFF`, Flash Descriptor / IFD + Intel ME) of `X99MZH.ROM` is byte-for-byte identical to the official `JGINYUE_X99M.bin`;
   - The upper 8 MB BIOS region preserves stock `DAF4BF89` SMBIOS static data (`JGINYUE / X99M-PLUS D4 / V5.3 / MB-202401172024`), `Logo.bmp`, NCT5532D SmartFan control, NVMe configuration stack, TPM 1.2/2.0 protocol stack, and all stock UEFI drivers, bundled with the original `fparts.txt` (`9,290` bytes) from JGINYUE's official package.
2. **Chinese–English Reference & Annotation Menu + Same-Origin 16px Bitmap Font**
   - Fully localized from stock English `AMITSE` (169 strings, preserving the `F3 / F4` hotkey system), `Setup` (993 strings), and `Platform` (5,722 strings), pinning `[Original English Name]` on the first line of the right-pane help and adding `[本固件]` practical notes on OC, undervolting, C-State, Above 4G, ReBAR, CSM, and PCIe ASPM/L1 options;
   - Embedded the same-origin `SimSun 16px` 1bpp bitmap font (`103` narrow + `811` wide, `914` glyphs total) while keeping stock `AMITSE` executable code untouched, verified to cover all `908` deduplicated characters across all 3 modules with **0 missing glyphs across the entire firmware**.
3. **`A134C001` v5 Dynamic Menu-Linked Turbo Unlock & 3-Rail IA/CLR/SA Undervolt Engine (Replacing Stock Fixed -30 mV Static Driver)**
   - Removed the fixed non-tunable `Ser8989_DXETurboHack` (`E7DF4CFA`) from the official turbo package and replaced it with the `A134C001` v5 dynamic engine (GUID `A134C001-0001-4C34-9A00-000000000001`, keeping stock `PpmInitialize` untouched) matched precisely to the X99M-PLUS D4 `IntelSetup` struct (`DataSize = 0x17CB`, `OverClocking Feature = 0x161E`, `PL1/PL2 = 0x13B5/0x13BC`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644/0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F/0x1681`, `SA Voltage Offset = 0x1684/0x1686`, `CLR Min Ratio = 0x17A7`);
   - **Master Gate**: Bound to `超频功能总开关` (`OverClocking Feature`, `0x161E`, enabled by default); setting it to `禁用` (`Disabled`) skips all voltage and turbo modifications in one click;
   - **3-Rail Independent Undervolt (IA / CLR / SA)**: Dynamically reads Core, Ring, and SA offset settings and independently writes `MSR 0x150` Plane 0 / Plane 2 / Plane 3 (Domain 3 probed via `0x80000310` before writing `0x80000311`; handles only `[-]` negative offsets `5–110 mV`, `5 mV` steps, starting safely at `0 mV`);
   - **SDM Standard Hardware Self-Check**: Strictly follows `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)`, executing Haswell-EP all-core turbo unlock only when `CPUID == 0x306F2` and `MSR 0x8B == 0`; when swapped to an E5 v4 or microcode-loaded CPU, automatically skips ratio unlocking while retaining dynamic undervolting;
   - **All-Core & Ring Ratio Coupling + IFR PL1/PL2 & PCU CSR Power-Limit Sync (`MSR 0x610` + `0x0A0040E8/EC`)**: Automatically detects the silicon fused max single-core turbo ratio and max Ring ratio, supporting dynamic `Core Max OC Ratio` / `CLR Max OC Ratio` / `CLR Min Ratio` control; reads IFR PL1/PL2 (`0`/disabled falls back to `205W / 230W`, clamped at `300W / 350W`) and writes both `MSR 0x610` and PCU CSR `0x0A0040E8/EC`, finally setting `MSR 0x194` bit 20 (`OC_LOCK`).
4. **Hidden OC & Memory Menus Unlocked (`Platform` IFR)**
   - Removed `SUPPRESS_IF` hidden restrictions under Xeon E5 non-K CPUs for **`超频设置` (`OverClocking Feature`, Form `0x03F0`)**, ensuring Xeon CPUs can directly enter Core/Ring ratio and voltage tuning menus;
   - Also removed hidden restrictions on **`页面策略 / 内存训练` (`Page Policy / Memory Training`)** and **`XE 倍频限制` (`XE Ratio Limit`)**.
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible)**
   - Synchronized the microcode and FIT table (`0xFFD90000`) cleanup scheme from official `JX_BIOS.bin`: **removed only `0x000306F2` rev `0x0000003D`** (Haswell-EP production microcode) from the `FV_BB` microcode region (`17088572`), fully preserving `0x000306F1` (`0x80000013`), `0x000406F0` (`0x00000014`), and **`0x000406F1` rev `0x0B000038` (Broadwell-EP E5 v4 production microcode)**.
6. **Official Native Resizable BAR (No `ReBarDxe` or `ReBarState.exe`)**
   - Disassembly verified that stock `PciBus` (`3C1DE39F`) natively includes the PCIe Extended Capability `0x15` Resizable BAR engine (linked to `Setup[0x0047] Above 4G Decoding` and `Setup[0x0048] Re-Size BAR Support`);
   - `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are set to **`启用` (`Enabled`)** and `CSM 兼容支持` (`CSM Support`) to **`禁用` (`Disabled`)** by default—active out of the box after clearing CMOS, **no need to run `ReBarState.exe`**.
7. **Full 4-Location Out-of-the-Box Defaults Sync + PCIe Stability Tuning** (`FV_NVRAM (StdDefaults)`, `9221315B`, `FE612B72 ($SPF)`, and `Setup`/`Platform` IFR)
   - `OverClocking Feature = Enabled` (`0x161E = 1`), `Overclocking Lock = Disable` (`0x13DC = 1`)
   - `CPU C State = Enable` (`0x0069 = 1`), `Package C State limit = C2 state` (`0x006C = 1`), `CPU C3 report = Disable` (`0x006D = 0`), `CPU C6 report = Disable` (`0x006E = 0`)
   - `Above 4G Decoding = Enabled` (`0x0047 = 1`), `Re-Size BAR Support = Enabled` (`0x0048 = 1`), `CSM Support = Disabled` (`0x0074 = 0`)
   - `PCH DMI ASPM = Disabled` (`0x01B5 = 0`), `PCIe Root Port 1~8 L1 Substates = Disabled` (`0x0281–0x0288 = 0`)
   - `ACPI Sleep State (S3) = Disabled` (`0x002A = 0`), `MemTest = Disabled` (`0x11EF = 0`), `Command Timing = Auto` (`0x1245 = 0`)
8. **Windows 11 24H2 / 25H2 Microsoft-Signed Microcode Safe Bypass (`WIN11_MCUPDATE_TOGGLE.bat`)**
   - Uses Microsoft's native WHQL-signed `mcupdate_AuthenticAMD.dll` in-place to replace `mcupdate_GenuineIntel.dll` (with automatic dual backups and `TrustedInstaller` permission restoration), avoiding boot-repair loops caused by direct deletion or renaming.

</details>

<details>
<summary>📦 Click to expand: Directory File List & MD5 / SHA-256 Checksums</summary>

```text
Jingyue-X99M-PLUS-D4-V5.X/
├─ X99MZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME)
├─ X99MZH_DEF_8M.bin                   # Stock-default 8MB BIOS region (keeps stock defaults, legacy GPU compatible)
├─ X99MZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ X99MZH_DEF.ROM                      # Stock-default 16MB full image (keeps stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_X99M_BIOS_ONLY.bat    # Windows primary: elevate + backup + flash 8MB BIOS region only + read-back verify
├─ FLASH_WINDOWS_X99M_FULL.bat         # Windows fallback: elevate + backup + full 16MB flash
├─ X_X99M.bat / X_X99M_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # Chinese documentation
└─ bak/
   └─ JGINYUE_X99M.bin                 # Official JGINYUE stock X99M-PLUS D4 (2024-06-14 package) base backup (16MB)
```

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`X99MZH_8M.bin`** | 8,388,608 | `27b8af04aa5bdfb564ff3ce9417b4232` | `e01ca9e77597030e79981a86a4c74bf6a228b4d99a3fff2d21dd41ccd196a3aa` |
| **`X99MZH_DEF_8M.bin`** | 8,388,608 | `ad2a0beec5ffd40cf83f1ff7609310df` | `f54764a5a3c406844bc6ca95d8f739c4c6664581e326820a4c956f7b161d3ea7` |
| **`X99MZH.ROM`** | 16,777,216 | `eaebe098c80909e811d31c9f9dcecf10` | `9adfa7786d212dd838c39720b407c867fb7cb7c67f06307260a78b9c1a5d91f4` |
| **`X99MZH_DEF.ROM`** | 16,777,216 | `60babe69b6f33dd2ae54a666cfa8d957` | `82737ffe47717cbd138c84c6fbfc076742f8e8706d04c1ce692845ce381ac49b` |
| [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) | 16,777,216 | `79916934981eef6597807529f1531c5b` | `300f320a0422da118a3a4b888b9a0166465c3feab700b9b8c16a02ad31ec3526` |

</details>
