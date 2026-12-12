# JGINYUE X99M-PLUS D3 V3.1/V4.0 (Custom BIOS)

> **Supported Motherboard**: JGINYUE X99M-PLUS D3 V3.1 / V4.0 (`$FID = X9MP2004`, 2022-02-23, Single-Socket LGA2011-3 DDR3, 16 MB SPI Flash)
>
> **Verification Status**: `⚠️ Untested on real hardware` (all FV/FFS checksums, LZMA round-trips, zero-missing-glyph SimSun 16px bitmap font, `$SPF` offset relocation, 4-store defaults sync, native `PciBus` relocation, byte-for-byte stock IFD/ME verification, and `capstone` disassembly audits passed, awaiting real-hardware power-on feedback)
>
> **Quick Entry**: [📦 Download One-Click Flash Kit (`X99M-PLUS-D3-V4.0-flash-kit.zip`)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99M-PLUS-D3-V4.0-flash-kit.zip) ｜ [中文说明](README.md)

A dynamic all-core turbo unlock BIOS deeply customized under the **SnowMod v5** architecture from the JGINYUE **X99M-PLUS D3 V3.1 / V4.0** stock image [`bak/X9D33104.bin`](bak/X9D33104.bin), featuring an out-of-the-box Chinese–English reference & annotation UI. Supports directly tuning **independent 3-rail IA / CLR / SA negative voltage offsets** in the Chinese menu, and transplants native Resizable BAR (single-toggle linked to `大于 4G 地址解码` / `Above 4G Decoding`, no OS tool needed).

---

## ✨ What This Mod Brings

- **Dynamic All-Core Turbo Unlock + Independent 3-Rail IA / CLR / SA Undervolt (SnowMod v5)**: Removes the legacy static fixed-undervolt driver `XFModE5-30Dxe` and replaces it with the `A134C001` v5 dynamic engine, allowing independent negative voltage offsets (`5–110 mV`, with SA auto-probing silicon support and safely skipping locked steppings) for **IA (CPU Core)**, **CLR (Ring/Cache)**, and **SA (Uncore/System Agent)** right in the menu, paired with PCU CSR RAPL sync to remove power-limit locks; automatically skips ratio unlocking while retaining undervolt tuning when an E5 v4 CPU is installed.
- **Player-Focused Chinese–English Reference & Annotation Menu**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right pane, and `[本固件]` practical effect notes on key items; embeds a `SimSun 16px` bitmap font (0 missing glyphs, 0 blank glyphs).
- **Transplanted Native Resizable BAR, Out-of-the-Box Single Toggle (No `ReBarState.exe`)**: Transplants the sibling `X9MP2014` native `PciBus` ReBAR engine linked to **`大于 4G 地址解码` (`Above 4G Decoding`)** (enabled by default with `CSM` disabled)—takes effect directly after clearing CMOS, **having no standalone ReBAR option in BIOS is by design**.
- **Hidden Menus Unlocked + Fixes Misaligned Stock `FIT` Table**: Unlocks hidden `超频功能总开关` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), and `XE 倍频限制` (`XE Ratio Limit`), and directly inserts **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`)**; fixes misaligned stock microcode `FIT` pointers, enables Package `C2` state by default, and disables `C3/C6` and redundant PCIe power saving to reduce light-load idle freezes under deep undervolting.
- **Stock Low-Level Base + Branding + Win11 Microcode Bypass**: Lower 8 MB (IFD/ME) is byte-for-byte identical to the stock base image, preserving onboard LAN/audio/SmartFan control and three-layer SnowMod branding; includes `WIN11_MCUPDATE_TOGGLE.bat` for one-click OS microcode update bypass.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Strictly Distinguish Hardware Revisions (V3.1/V4.0 vs V4.1/V4.2) & Untested Notice (`⚠️ Untested on real hardware`)**: This kit ONLY supports **JGINYUE X99M-PLUS D3 V3.1 / V4.0 (`$FID = X9MP2004`, `2022-02-23`, single NVRAM region)**; if your motherboard is the later **V4.1 / V4.2 (`$FID = X9MP2009`, `2024-07-03`)**, use [`Jingyue-X99M-PLUS-D3-V4.1/`](../Jingyue-X99M-PLUS-D3-V4.1/README.md) instead. This build awaits real-hardware power-on feedback; always keep a stock backup or SPI programmer ready before flashing.
> 2. **Interactive Prompt Choice `[1]` Sweet-Spot Default vs `[2]` Stock Default (`_DEF`)**: The flash script asks you to pick a variant—**for modern UEFI-capable GPUs, choose `[1]` (Sweet-Spot Default)**, which disables CSM and enables Above 4G (linked to ReBAR) plus turbo efficiency tuning by default; if you use a **legacy GPU / non-GOP display card that shows no output with CSM disabled**, choose **`[2]` (Stock Default `X99MD3ZH_V40_DEF_8M.bin` / `X99MD3ZH_V40_DEF.ROM`)**, which preserves all modded features (SimSun 16px bitmap font, turbo/undervolt tuning, unlocked menus) while restoring stock default switches (CSM Enabled, Above 4G/ReBAR Disabled).
> 3. **Prefer the 8 MB BIOS-Only Flash Script ([`FLASH_WINDOWS_X99MD3_V40_BIOS_ONLY.bat`](FLASH_WINDOWS_X99MD3_V40_BIOS_ONLY.bat))**: Overwrites only the upper 8 MB BIOS region without touching the stock lower 8 MB IFD/ME—lowest risk, with hardware pre-checks, auto-backup, 8 MB size guard, and `fc /b` read-back verification; extract to a **short ASCII-only path** (e.g. `D:\X99MD3_V40\`) and run as Administrator, and never cut power during flashing.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Flash the Firmware
- **Windows Primary (8 MB BIOS Region Only)**: Place the folder in a short ASCII-only path (e.g. `D:\X99MD3_V40\`), right-click [`FLASH_WINDOWS_X99MD3_V40_BIOS_ONLY.bat`](FLASH_WINDOWS_X99MD3_V40_BIOS_ONLY.bat) → **Run as Administrator**. Choose `[1]` Sweet-Spot Default (or `[2]` Stock Default for legacy GPUs); the script runs hardware pre-checks, backs up `BACKUP_BIOS_PRE_X99MD3_V40.BIN`, flashes `X99MD3ZH_V40_8M.bin`, and runs `fc /b` read-back verification—press `Y` when FPT prompts.
- **Windows Full-Chip Flash (16 MB Fallback)**: To write the full 16 MB image, run [`FLASH_WINDOWS_X99MD3_V40_FULL.bat`](FLASH_WINDOWS_X99MD3_V40_FULL.bat) to flash `X99MD3ZH_V40.ROM`.
- **DOS Method**: Copy to a FreeDOS bootable USB drive, boot into DOS, run [`X_X99MD3_V40.bat`](X_X99MD3_V40.bat), and press `Y`.

### Step 2: Clear CMOS & Tune Undervolting / Ratios as Needed
1. After flashing, reboot and clear CMOS, or enter BIOS, press **`F3`** to Load Optimized Defaults, and press **`F4`** to Save & Exit;
2. By default, OverClocking Feature, native Resizable BAR (enabled with `大于 4G 地址解码`), pure UEFI, Package C2 limit, and ASPM optimizations are all active, **starting safely at `0 mV` undervolt**;
3. Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup → OverClocking Feature`) to adjust undervolting and ratios as needed:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Description |
| :--- | :--- | :--- |
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo unlock & voltage tuning; set to `禁用` (`Disabled`) to bypass for troubleshooting |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (Auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a manual cap to lower sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Prefix`) | `50` ~ `65` / `[-]` | Start stress testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache & IMC stability under heavy large-RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Prefix`) | `35` ~ `45` / `[-]` | Avoid undervolting cache too deeply to prevent WHEA errors (`5 mV` steps, range `5–110 mV`) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Probes `0x80000310` before applying; safely skipped automatically if Domain 3 is locked on retail stepping |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2 state / Disabled / Disabled`, default) | Prevents voltage-droop freezes during load transitions under deep negative offsets |

> [!WARNING]
> **Must-Read Before Undervolting: `偏移符号` (Prefix) MUST be set to `[-]` (negative undervolt)!** Entering `[+]` is ineffective and positive voltage writes are blocked; always verify the prefix is `[-]` when tuning IA / CLR / SA voltage offsets.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Windows 11 Microcode Bypass & Verify ReBAR
- Boot into Windows, right-click [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) → Run as Administrator, and press `Y` to enable the Microsoft-signed microcode bypass (run again to check status or press `R` for lossless restore; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**).
- This build transplants native `PciBus` Resizable BAR bound to **`大于 4G 地址解码` (`Above 4G Decoding`, enabled by default)**—**no need to run `ReBarState.exe`**. Open **GPU-Z** in Windows and confirm `Resizable BAR` shows **`Enabled`**.

---

## ❓ FAQ & Rollback

- **Q: Why is there no separate `ReBAR / Re-Size BAR` option under "大于 4G 地址解码" (`Above 4G Decoding`) in the BIOS menu?**
  - **ReBAR is NOT missing—it is single-toggle linked to `大于 4G 地址解码` (`Above 4G Decoding`)**: The stock JGINYUE X99M-PLUS D3 base image (`X9D33104.bin`, `X9MP2004`) has no standalone `Re-Size BAR Support` control in its menu or `$SPF` table, so under `高级 → PCI 子系统设置` (`Advanced → PCI Subsystem Settings`), **`大于 4G 地址解码` is immediately followed by `SR-IOV 虚拟化支持` (`SR-IOV Support`)—this is normal**.
  - This firmware sets that option to **`启用` (`Enabled`)** by default (with **`CSM 兼容支持` (`CSM Support`)** set to **`禁用` (`Disabled`)**), enabling native ReBAR automatically after clearing CMOS; if a particular older GPU requires disabling ReBAR, simply set `大于 4G 地址解码` to `禁用` (`Disabled`) in BIOS.

- **Q: GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Confirm `大于 4G 地址解码` (`Above 4G Decoding`) is `启用` (`Enabled`) and `CSM 兼容支持` (`CSM Support`) is `禁用` (`Disabled`) in BIOS, Windows boots in pure UEFI mode on a GPT partition, and your GPU driver is up to date with ReBAR support.

- **Q: Black screen / legacy GPU shows no display after flashing?**
  - If you use a non-GOP legacy GPU and flashed `[1]` Sweet-Spot Default, disabling CSM by default may prevent display output. Clear CMOS first and swap in a modern GPU to enable `CSM 兼容支持` (`CSM Support`), or re-run the flash script and choose **`[2]` Stock Default (`X99MD3ZH_V40_DEF_8M.bin`)**.
  - If excessive undervolting prevents POST, simply **clear CMOS** to restore the default `0 mV` offset.

- **Q: How do I roll back to my pre-flash backup or the official stock base BIOS?**
  - **Restore pre-flash backup**: Use the `BACKUP_BIOS_PRE_X99MD3_V40.BIN` auto-generated during flashing and run `fptw64.exe -f BACKUP_BIOS_PRE_X99MD3_V40.BIN -bios` in an Administrator command prompt.
  - **Restore official stock base image**: Copy [`bak/X9D33104.bin`](bak/X9D33104.bin) to the current directory and run `fptw64.exe -f X9D33104.bin` (or flash this 16 MB stock base image with an SPI programmer).
  - **Restore Win11 stock microcode**: Run [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) again and press `R` for lossless restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Mod Technical Details</summary>

1. **Full Preservation of Stock Base (IFD / ME / SMBIOS / Hardware Drivers)**
   - Based on JGINYUE **X99M-PLUS D3 V3.1 / V4.0** (package `X99M-PLUS-D3 V3.1_004_H81_B85_Q85_Z87_2022-2-23`, stock image [`bak/X9D33104.bin`](bak/X9D33104.bin), `$FID = X9MP2004`, BIOS date `02/23/2022`, SMBIOS Type 2 preserving stock `JGINYUE / X99M-PLUS D3`).
   - The lower 8 MB (`0x00000000–0x007FFFFF`, Flash Descriptor / IFD + Intel ME) of `X99MD3ZH_V40.ROM` is byte-for-byte identical to [`bak/X9D33104.bin`](bak/X9D33104.bin);
   - Preserves stock `DAF4BF89` SMBIOS static table (`JGINYUE / X99M-PLUS D3 / V3.1`), NCT5532D SmartFan control, NVMe protocol stack, TPM 1.2/2.0, and stock onboard LAN / audio drivers;
   - Applies unified branding via `SnowModBrandDxe` (`5A90D301`, `ReadyToBoot`), `AMITSE.efi` top/bottom banner patches, and an `800×600 8bpp` SnowMod boot Logo, while **strictly preserving SMBIOS Type 2 stock manufacturer and model** (updating only Type 2 Version to `V3.1/V4.0 / SnowMod-V40`).
2. **Chinese–English Reference & Annotation Menu + Same-Origin SimSun 16px Bitmap Font**
   - Fully localized `AMITSE` (`158` strings), `Setup` (`693` left-pane + `155` help), and `Platform` (`4,094` left-pane + `860` help), keeping the `x-UEFI-AMI` language pack byte-for-byte intact, pinning `[Original English Name]` on the first line of the right-pane help and adding `[本固件]` practical notes on OC, undervolting, power limits, C-State, Above 4G/ReBAR, CSM, and ASPM options;
   - Embedded the `SimSun 16px` 1bpp `SimpleFont` bitmap font (`103` narrow + `815` wide, `918` glyphs total) while keeping stock `AMITSE` executable code untouched, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, and 0 glossary blacklist hits**.
3. **`A134C001` v5 Dynamic Turbo Unlock + 3-Rail IA/CLR/SA Undervolt + PCU CSR RAPL Sync (Replacing Legacy `XFModE5-30Dxe`)**
   - Removed the legacy static fixed-undervolt driver `XFModE5-30Dxe` (`98171327`), and injected the precision-compiled `A134C001` v5 driver (8M offset `0x3CE588`, `DEPEX = VariableWriteArch AND CpuCsrAccess`) matched to this board's `Platform` `IntelSetup` struct (total length **`0x17CB`** bytes: `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644 / Prefix = 0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F / Prefix = 0x1681`, `Uncore Voltage Offset = 0x1684 / Prefix = 0x1686`, `CLR Min Ratio = 0x17A7`, `Long Pwr Limit Ovrd / Val = 0x13B7 / 0x13B5`, `Short Dur Pwr Limit En / Val = 0x13BB / 0x13BC`);
   - **3-Rail Independent Undervolt**: Supports independent `[-]` negative offsets (`5–110 mV`, `5 mV` steps; `[+]` positive voltage writes disallowed) for IA (`0x80000011`), CLR (`0x80000211`), and SA (`0x80000310` probe checking `DL == 0` before writing `0x80000311`);
   - **SDM Hardware Microcode Gating + IFR PL1/PL2 Priority + `PpmInitialize` 3-Site Decoupling Patch**: Unlocks all-core turbo only when `CPUID == 0x306F2` and `MSR 0x8B == 0` (automatically skips ratio unlock on E5 v4, retaining dynamic undervolting); `MSR 0x610` and PCU CSR `0x0A0040E8/EC` use synchronized RMW ("IFR user priority + 205W/230W fallback + 300W/350W clamp", never setting Lock), and 3 patches are applied to `PpmInitialize (3FFCAE95)` at `0x1F98 / 0x2FFB / 0x32CA` to prevent BDS from overwriting or locking PCU power limits (on retail `E5-2696 v3` and similar CPUs where `MSR 0xCE[29] == 0`, long-duration power remains constrained by the silicon 145W fused ceiling).
4. **All Hidden OC & Memory Timings Menus Unlocked (`Platform` IFR)**
   - Removed `SUPPRESS_IF` hidden restrictions under Xeon E5 CPUs for **`超频功能总开关` (`OverClocking Feature`, `0x03F0`)**, **`页面策略` (`Page Policy`, `0x007D`)**, **`内存训练` (`Memory Training`, `0x007E`)**, and **`至尊版 (XE) 倍频限制` (`XE Ratio Limit`, `0x0381`)**;
   - Directly inserted the **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`, `0x0081`)** entry inside `内存配置` (`0x0004`), and shifted all displaced `Platform` IFR offset pointers inside `$SPF` (`fe612b72`) by exactly `+15` bytes.
   - **`SnowMod-X99MD3-V40-V2` Fix Note**: Synced `Platform` FormSet package length at `$SPF + 0x7AB98` (`207019 → 207034`, `+15`), fixed `A134C001` little-endian `DEPEX`, and normalized PAD GUIDs.
5. **Fixed Misaligned Stock `FIT` Pointers (Preserving `0x406F1` & `MPDT`)**
   - Stock `X9D33104.bin` already removed `0x000306F2`, but `FIT[3..4]` (`0xD90000`) retained stale un-updated pointers (pointing to `0xFFE9E8C0` and `0xFFEA64C0`); this firmware fixes `FIT[1..3]` to point accurately to `0x0306F1` (`0xFFE8DCC0`), `0x0406F0` (`0xFFE964C0`), and **`0x0406F1 rev 0x0B000038` (`0xFFE9E0C0`, E5 v4 production)** and clears `FIT[4]`, fully preserving the trailing `MPDT` structure (`0xEA58C4`).
6. **Transplanted Official Native `PciBus` Resizable BAR Engine (Single-Toggle Linked to `大于 4G 地址解码` / `Above 4G Decoding`, No `ReBarDxe` or `ReBarState.exe`)**
   - Stock `X9MP2004`'s `PciBus` (`3C1DE39F`) did not yet integrate ReBAR; this firmware transplants the sibling JGINYUE `X9MP2014` native ReBAR `PciBus` driver (`Setup` `0x7E → 0x7D`, 33 `Setup` field offsets relocated, binding `Re-Size BAR Support` to `大于 4G 地址解码` `Setup[0x47]`);
   - Enables `Above 4G Decoding` and disables `CSM` by default—**native Resizable BAR works out of the box after clearing CMOS with no need to run `ReBarState.exe`**.
7. **Full 4-Store Defaults Sync (`FV[0] StdDefaults`, `9221315B`, `FE612B72 ($SPF)`, and `Setup/Platform` IFR)**
   - `Above 4G Decoding = Enabled` (`0x0047 = 1`, linked to native ReBAR), `CSM Support = Disabled` (`0x0073 = 0`)
   - `OverClocking Feature = Enabled` (`0x161E = 1`), `Overclocking Lock = Disable` (`0x13DC = 1`, inverted logic)
   - `CPU C State = Enable` (`0x0069 = 1`), `Package C State limit = C2 state` (`0x006C = 1`), `CPU C3 report = Disable` (`0x006D = 0`), `CPU C6 report = Disable` (`0x006E = 0`)
   - `PCH DMI ASPM = Disabled` (`0x01B5 = 0`), `PCIe Root Port 1~8 L1 Substates = Disabled` (`0x0281–0x0288 = 0`), `ACPI Sleep State = Disabled` (`0x002A = 0`), `MemTest = Disable` (`0x11EF = 0`), `Command Timing = Auto` (`0x1245 = 0`)

</details>

<details>
<summary>📦 Click to expand: Directory File List & MD5 / SHA-256 Checksums</summary>

```text
Jingyue-X99M-PLUS-D3-V4.0/
├─ X99MD3ZH_V40_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME)
├─ X99MD3ZH_V40_DEF_8M.bin                   # Stock-default 8MB BIOS region (keeps stock defaults, legacy GPU compatible)
├─ X99MD3ZH_V40.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ X99MD3ZH_V40_DEF.ROM                      # Stock-default 16MB full image (keeps stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_X99MD3_V40_BIOS_ONLY.bat    # Windows primary: elevate + hardware check + backup + 8MB guard + BIOS-only flash + fc /b verify
├─ FLASH_WINDOWS_X99MD3_V40_FULL.bat         # Windows fallback: elevate + backup + full 16MB flash
├─ X_X99MD3_V40.bat / X_X99MD3_V40_NOBACKUP.bat  # DOS/FreeDOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat                 # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                                 # Chinese documentation
└─ bak/
   └─ X9D33104.bin                           # Stock X99M-PLUS D3 V3.1/V4.0 (X9MP2004) 16MB base backup
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`X99MD3ZH_V40_8M.bin`** | `8,388,608` | Modded 8MB pure BIOS region (`0x800000–0xFFFFFF`, primary for Windows `-bios`) | `39c2c88382ed87d54a22a57d66e96a3a` | `1fa34f9db68984467643188aa0f06e290ec41c07ffea597788eb12530e2b6a20` |
| **`X99MD3ZH_V40_DEF_8M.bin`** | `8,388,608` | Stock-default 8MB pure BIOS region (stock defaults kept, legacy/non-GOP GPU compatible) | `43b29225cfc371c8c21266ab933bf0e0` | `fb9a3a3b2ff2a85d3e49b058a084ecc570e6d81e443253ff62da8e608c0e9587` |
| **`X99MD3ZH_V40.ROM`** | `16,777,216` | Modded 16MB full image (lower 8MB IFD/ME byte-for-byte identical to stock) | `c3aeb1032e431bebf503ee4f7438d5e1` | `7b1bbb83a55fe55ed80ca12c2922e9b82016f537c09c10607c4b079fa589979a` |
| **`X99MD3ZH_V40_DEF.ROM`** | `16,777,216` | Stock-default 16MB full image (lower 8MB stock IFD/ME, stock defaults kept, legacy GPU compatible) | `b42b21dd87d4a71fd9ec55fa0ab7f4b7` | `cc5b6f1a36e73e6b68598cf8b35c28dcd4c494636c278967521dcc93c41f882b` |
| [`bak/X9D33104.bin`](bak/X9D33104.bin) | `16,777,216` | Stock 16MB base image (`X9MP2004`, 2022-02-23) | `ed8090667dff16c98bef003e1b4f59c8` | `d1f50deb2fe6ab199e957fcfaa001e2945b165de3738f2ea6d050806f330b308` |

</details>
