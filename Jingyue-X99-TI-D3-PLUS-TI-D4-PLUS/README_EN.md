# JGINYUE X99-TI D3 PLUS (Custom BIOS)

> **Supported Motherboard**: JGINYUE X99-TI D3 PLUS (`$FID = J99TI302`, 2025-08-14 Stock-BIOS release, Single-Socket LGA2011-3 DDR3, 16 MB SPI Flash)
>
> **Compatible Motherboard**: JGINYUE X99-TI **D4 PLUS** (can directly flash this D3 PLUS firmware and run normally, verified by community testing)
>
> **Verification Status**: `✅ Community-tested` (all FV/FFS checksums, LZMA round-trips, zero-missing-glyph SimSun 16px bitmap font, `$SPF` offset relocation, 4-store defaults sync, and byte-for-byte stock IFD/ME checks also passed)
>
> **Community Test Source**: Bilibili [BV1bi1RzKEr2](https://www.bilibili.com/video/BV1bi1RzKEr2) comment feedback — X99-TI D3 PLUS (2 successes): @白马和我都老了, @crabhero tested POST & normal operation; X99-TI D4 PLUS (1 success): @白马和我都老了 tested flashing this TI D3 PLUS firmware directly with normal operation.
>
> **Quick Entry**: [📦 Download One-Click Flash Kit (`X99-TI-D3-PLUS-flash-kit.zip`)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/X99-TI-D3-PLUS-flash-kit.zip) ｜ [中文说明](README.md)

A dynamic all-core turbo unlock BIOS deeply customized from the official JGINYUE **2025-08-14 X99-TI D3 PLUS stock base image** [`bak/J99TI302.bin`](bak/J99TI302.bin), featuring an out-of-the-box Chinese–English reference & annotation UI. Say goodbye to fixed, non-tunable turbo drivers: adjust Core & Cache negative voltage offsets, ratios, and memory timings directly inside the Chinese BIOS menu, with native Resizable BAR enabled out of the box.

---

## ✨ What This Mod Brings

- **Dynamic All-Core Turbo Unlock + Independent IA / CLR Undervolt**: Replaces the legacy fixed-parameter driver with the `A134C001` dynamic engine, allowing independent `20–110 mV` negative voltage offsets (starting at `0 mV` by default) for **IA (CPU Core)** and **CLR (Ring/Cache)** right in the menu, while automatically relaxing power limits; when an E5 v4 CPU is installed, ratio unlocking is automatically skipped while retaining undervolting support.
- **Player-Focused Chinese–English Reference & Annotation Menu**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right pane, and `[本固件]` practical effect notes on key items; embeds a `SimSun 16px` bitmap font (0 missing glyphs, 0 blank glyphs).
- **Native Resizable BAR Out of the Box (Tool-Free)**: Enables the official stock `PciBus` native ReBAR, turning on `Above 4G Decoding` and `Re-Size BAR Support` and disabling `CSM` by default—active directly after clearing CMOS, **no need to run `ReBarState.exe`**.
- **Hidden OC & Memory Timings Menus Unlocked + Stability Tuning**: Unlocks hidden `超频功能总开关` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), and `XE 倍频限制` (`XE Ratio Limit`) options, and exposes **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`)** directly inside Memory Configuration; enables Package `C2` state and disables `C3/C6` and redundant PCIe power saving by default to reduce light-load voltage-droop freezes under heavy undervolting.
- **Stock Low-Level Base Preserved + Win11 Safe Bypass Script**: Lower 8 MB (IFD/ME) is byte-for-byte identical to the official base image, preserving stock Secure Boot, SmartFan control, and onboard LAN/Wi-Fi/audio drivers; includes `WIN11_MCUPDATE_TOGGLE.bat` to safely bypass OS microcode updates.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Board Model & Hardware Specs**: This kit targets **JGINYUE X99-TI D3 PLUS** (Single-Socket LGA2011-3 DDR3, 16 MB SPI Flash, base `J99TI302`) and is compatible with **JGINYUE X99-TI D4 PLUS** (can directly flash this firmware and run normally, community-tested); never flash onto other models, and always keep a stock backup before cross-flashing.
>    - **For modern UEFI-capable GPUs, choose `[1]` (Sweet-Spot Default)**, which disables CSM and enables Above 4G/ReBAR plus turbo power-efficiency tuning by default; if you use a **legacy GPU / non-GOP display card that shows no output with CSM disabled**, choose **`[2]` (Stock Default `TID3ZH_DEF_8M.bin` / `TID3ZH_DEF.ROM`)**, which preserves all modded features (SimSun 16px bitmap font, turbo/undervolt tuning, unlocked menus) while restoring stock default switches (CSM Enabled, Above 4G/ReBAR Disabled).
> 3. **Prefer the 8 MB BIOS-Only Flash Script ([`FLASH_WINDOWS_TID3_BIOS_ONLY.bat`](FLASH_WINDOWS_TID3_BIOS_ONLY.bat))**: Overwrites only the upper 8 MB BIOS region without touching the stock lower 8 MB IFD/ME—lowest risk, with hardware pre-checks, auto-backup, and read-back verification; extract to a **short ASCII-only path** (e.g. `D:\TID3\`) and run as Administrator, and never cut power during flashing.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Flash the Firmware
- **Windows Primary (8 MB BIOS Region Only)**: Place the folder in a short ASCII-only path (e.g. `D:\TID3\`), right-click [`FLASH_WINDOWS_TID3_BIOS_ONLY.bat`](FLASH_WINDOWS_TID3_BIOS_ONLY.bat) → **Run as Administrator**. Choose `[1]` Sweet-Spot Default (or `[2]` Stock Default for legacy GPUs); the script runs hardware pre-checks, backs up `BACKUP_BIOS_PRE_TID3.BIN`, flashes `TID3ZH_8M.bin`, and performs read-back verification—press `Y` when FPT prompts.
- **Windows Full-Chip Flash (16 MB Fallback)**: To write the full 16 MB image, run [`FLASH_WINDOWS_TID3_FULL.bat`](FLASH_WINDOWS_TID3_FULL.bat) to flash `TID3ZH.ROM`.
- **DOS Method**: Copy to a FreeDOS bootable USB drive, boot into DOS, run [`X_TID3.bat`](X_TID3.bat), and press `Y`.

### Step 2: Clear CMOS & Tune Undervolting / Ratios as Needed
1. After flashing, reboot and clear CMOS, or enter BIOS, press **`F3`** to Load Optimized Defaults, and press **`F4`** to Save & Exit;
2. By default, OverClocking Feature, native Resizable BAR, pure UEFI, Package C2 limit, and ASPM optimizations are all active, **starting safely at `0 mV` undervolt**;
3. Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup → OverClocking Feature`) to adjust undervolting and ratios as needed:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Description |
| :--- | :--- | :--- |
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo unlock & voltage tuning; set to `禁用` (`Disabled`) to bypass for troubleshooting |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (Auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a manual cap to lower sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Prefix`) | `50` ~ `65` / `[-]` | Start stress testing from `-50 mV` (`5 mV` steps, range `20–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache & IMC stability under heavy large-RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Prefix`) | `35` ~ `45` / `[-]` | Avoid undervolting cache too deeply to prevent WHEA errors (`5 mV` steps, range `20–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2 state / Disabled / Disabled`, default) | Prevents voltage-droop freezes during load transitions under deep negative offsets |

> [!WARNING]
> **Must-Read Before Undervolting: `偏移符号` (Prefix) MUST be set to `[-]` (negative undervolt)!** Entering `[+]` is ineffective and may cause anomalies—always verify the prefix is `[-]`.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Windows 11 Microcode Bypass & Verify ReBAR
- Boot into Windows, right-click [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) → Run as Administrator, and press `Y` to enable the Microsoft-signed microcode bypass (run again to check status or press `R` for lossless restore; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**).
- This build uses official native `PciBus` Resizable BAR—**no need to run `ReBarState.exe`**. Confirm `Resizable BAR` shows `Enabled` in GPU-Z inside Windows.

---

## ❓ FAQ & Rollback

- **Q: Black screen / unable to enter OS after flashing, or older GPU shows no display?**
  - If you use a non-GOP legacy GPU and flashed `[1]` Sweet-Spot Default, disabling CSM by default may prevent display output. Clear CMOS first and use a modern GPU to enable `CSM Support` in BIOS, or re-run the flash script and choose **`[2]` Stock Default (`TID3ZH_DEF_8M.bin`)**.
  - If excessive undervolting prevents POST, simply **clear CMOS** to restore the default `0 mV` offset.

- **Q: GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Enter BIOS and confirm both `Above 4G Decoding` and `Re-Size BAR Support` are `启用` (`Enabled`), and `CSM Support` is `禁用` (`Disabled`).
  - Also ensure Windows boots in pure UEFI mode on a GPT partition, and that your GPU supports ReBAR with recent drivers installed.

- **Q: How do I roll back to my pre-flash backup or the official stock base BIOS?**
  - **Restore pre-flash backup**: Use the `BACKUP_BIOS_PRE_TID3.BIN` auto-generated during flashing and run `fptw64.exe -f BACKUP_BIOS_PRE_TID3.BIN -bios` in an Administrator command prompt.
  - **Restore official stock base image**: Copy [`bak/J99TI302.bin`](bak/J99TI302.bin) to the current directory and run `fptw64.exe -f J99TI302.bin` (or flash this 16 MB stock firmware with an SPI programmer).
  - **Restore Win11 stock microcode**: Run [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) again and press `R` for lossless restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Mod Technical Details</summary>

1. **Full Preservation of Stock Base (IFD / ME / SMBIOS / Hardware Drivers)**
   - Source: <https://www.jginyue.com.cn/index/Article/show/cat_id/48/id/184> (`增加安全启动功能（原BIOS版本）`, base image `J99TI302.bin`, `$FID = J99TI302`, SMBIOS `JGINYUE / X99-TI D3 PLUS / 5.11 / 08/14/2025`).
   - The lower 8 MB (`0x00000000–0x007FFFFF`, Flash Descriptor / IFD + Intel ME) of `TID3ZH.ROM` is byte-for-byte identical to the official `J99TI302.bin`;
   - The upper 8 MB BIOS region preserves stock `DAF4BF89` SMBIOS static data (`JGINYUE / X99-TI D3 PLUS / 5.11 / 08/14/2025`), boot Logo, NCT5532D SmartFan control, NVMe protocol stack, Secure Boot, and stock onboard LAN / Wi-Fi / audio drivers, bundled with official `fpt.exe` and `fparts.txt`.
2. **Chinese–English Reference & Annotation Menu + Same-Origin SimSun 16px Bitmap Font**
   - Fully localized all three interactive modules: `AMITSE` (`B1DA0ADF`, 160 strings), `Setup` (`899407D7`, 761 strings), and `Platform` (`abbce13d`, 5,714 strings), keeping the `x-UEFI-AMI` language pack byte-for-byte intact, pinning `[Original English Name]` on the first line of the right-pane help and adding `[本固件]` practical notes on OC, undervolting, C-State, Above 4G, ReBAR, and CSM options;
   - Embedded the `SimSun 16px` 1bpp `SimpleFont` bitmap font (`103` narrow + `807` wide, `910` glyphs total covering `902` deduplicated characters) while keeping stock `AMITSE` executable code untouched, verified with **0 missing glyphs, 0 blank glyphs, and 0 glossary blacklist hits**.
3. **`A134C001` Dynamic Menu-Linked Turbo Unlock + Independent IA / CLR Undervolt Engine**
   - Injected the `A134C001-0001-4C34-9A00-000000000001` dynamic DXE driver matched to this board's `Platform` `IntelSetup` struct (total length **`0x17CA`** bytes: `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644 / Prefix = 0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F / Prefix = 0x1681`, `CLR Min Ratio = 0x17A6`), replacing the fixed non-tunable `Ser8989_DXETurboHack` in the official kit;
   - **Master Switch & Independent Voltage Tuning**: `超频功能总开关` (`0x161E`) is enabled by default (set to Disabled to skip in one click); writes independent negative voltage offsets for IA Core and CLR Ring via `MSR 0x150` Plane 0 / Plane 2 (`20–110 mV`, `5 mV` steps, starting safely at `0 mV`);
   - **SDM Hardware Microcode Gating + Power Limit Relaxation**: Self-checks via `wrmsr(0x8B,0) → cpuid(1) → rdmsr(0x8B)`, executing Haswell-EP all-core turbo unlock only when `CPUID == 0x306F2` with no microcode loaded (automatically skips ratio unlock when an E5 v4 is installed), relaxes default power limits to `PL1 = 220 W / PL2 = 250 W` when unlocked, and finally sets `MSR 0x194[20]` (`OC_LOCK`).
4. **All Hidden OC & Memory Timings Menus Unlocked (`Platform` IFR)**
   - Removed `SUPPRESS_IF` hidden restrictions under Xeon E5 CPUs for **`超频功能总开关` (`OverClocking Feature`, `0x03F0`)**, **`页面策略` (`Page Policy`, `0x007D`)**, **`内存训练` (`Memory Training`, `0x007E`)**, and **`至尊版 (XE) 倍频限制` (`XE Ratio Limit`, `0x0381`)**;
   - Directly inserted the **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`, `0x0081`)** entry inside `内存配置` (`0x0004`) to allow manual tuning of Command Rate (`1N/2N/3N`), primary timings (`tCL/tRCD/tRP/tRAS`), secondary timings, and DRAM voltage, while shifting all `2,111` displaced `Platform` IFR offsets inside `$SPF` (`fe612b72`) by `+15` bytes.
   - **`SnowMod-TID3-V2` Fix Note**: Synced `Platform` FormSet package length at `$SPF + 0x76E90` (`207012 → 207027`, `+15`) with exact LZMA uncompressed length (plus `A134C001` DEPEX and PAD GUID fixes on `_V5`).
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible)**
   - Removed only Haswell-EP **`0x000306F2 rev 0x43`** microcode from `FV[2]` microcode region `17088572` (`0xEA1BA8`) and `FIT[5]` (`0xD90050`), preserving the trailing `MPDT` structure, `0x000306F0`, `0x000306F1`, `0x000406F0`, and **`0x000406F1 rev 0x0B000036` (Broadwell-EP E5 v4 production microcode)**.
6. **Official Native Resizable BAR Out of the Box (No `ReBarDxe` or `ReBarState.exe`)**
   - Diff verification confirmed the stock `PciBus` (`3C1DE39F`) differs from native-ReBAR platforms by just a 1-byte `sizeof(Setup)` offset (`0x55` vs `0x56`), natively embedding PCIe Extended Cap `0x15` Resizable BAR enumeration directly bound to `Setup[0x001D]` (`Above 4G Decoding`) and `Setup[0x001E]` (`Re-Size BAR Support`), active after clearing CMOS with **no need to run `ReBarState.exe`**.
7. **Full 4-Store Defaults Sync (`FV_NVRAM StdDefaults`, `9221315B`, `FE612B72 ($SPF)`, and `Setup/Platform` IFR)**
   - `Above 4G Decoding = Enabled` (`0x001D = 1`), `Re-Size BAR Support = Enabled` (`0x001E = 1`), `CSM Support = Disabled` (`0x0048 = 0`)
   - `OverClocking Feature = Enabled` (`0x161E = 1`), `Overclocking Lock = Disable` (`0x13DC = 1`)
   - `CPU C State = Enable` (`0x0069 = 1`), `Package C State limit = C2 state` (`0x006C = 1`), `CPU C3 report = Disable` (`0x006D = 0`), `CPU C6 report = Disable` (`0x006E = 0`)
   - `PCH DMI ASPM = Disabled` (`0x01B5 = 0`), `PCIe Root Port 1~8 L1 Substates = Disabled` (`0x0281–0x0288 = 0`), `ACPI Sleep State = Disabled` (`0x000A = 0`), `MemTest = Disabled` (`0x11EF = 0`), `Command Timing = Auto` (`0x1245 = 0`)

</details>

<details>
<summary>📦 Click to expand: Directory File List & MD5 / SHA-256 Checksums</summary>

```text
Jingyue-X99-TI-D3-PLUS/
├─ TID3ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME)
├─ TID3ZH_DEF_8M.bin                   # Stock-default 8MB BIOS region (keeps stock defaults, legacy GPU compatible)
├─ TID3ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ TID3ZH_DEF.ROM                      # Stock-default 16MB full image (keeps stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_TID3_BIOS_ONLY.bat    # Windows primary: elevate + backup + flash 8MB BIOS region only + read-back verify
├─ FLASH_WINDOWS_TID3_FULL.bat         # Windows fallback: elevate + backup + full 16MB flash
├─ X_TID3.bat / X_TID3_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # Chinese documentation
└─ bak/
   └─ J99TI302.bin                     # Official JGINYUE stock X99-TI D3 PLUS (2025-08-14 Stock-BIOS release) 16MB base backup
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`TID3ZH_8M.bin`** | `8,388,608` | Modded 8MB pure BIOS region (`0x800000–0xFFFFFF`, primary for Windows `-bios`) | `0aadd561db027f930cab115a2f8e6ca6` | `46cd62972631ef26e28a8d946083e97d922120f2fff3b7328f15b05c342645d3` |
| **`TID3ZH_DEF_8M.bin`** | `8,388,608` | Stock-default 8MB pure BIOS region (stock defaults kept, legacy/non-GOP GPU compatible) | `9605843a88bc3409adcbae7a23bcb3cc` | `62139d3766c5f6cc275750b577d7043fcfa1fdbd289e40a475e5670bd8edff9d` |
| **`TID3ZH.ROM`** | `16,777,216` | Modded 16MB full image (lower 8MB IFD/ME byte-for-byte identical to stock) | `a642db891c0c933b830a45e8ff3b5138` | `a59f698e41e34ce1c659276fbe9d52381291bf3bf0bbfe854f3103815328d836` |
| **`TID3ZH_DEF.ROM`** | `16,777,216` | Stock-default 16MB full image (lower 8MB stock IFD/ME, stock defaults kept, legacy GPU compatible) | `c9ca8b3effaf09a394b4f2ccf2ae6eaf` | `f4aee81dd1ee4389f556b849317cff2e75f18589f53494a17da686fa5647ca85` |
| [`bak/J99TI302.bin`](bak/J99TI302.bin) | `16,777,216` | Official stock 16MB base image (`J99TI302`, 2025-08-14) | `f6fe5d276a0d533bc4494b1c265683aa` | `ca3b97a78a903281a332311357864b1a2facd35bdb4649c156fcb9ea3e526a20` |

</details>
