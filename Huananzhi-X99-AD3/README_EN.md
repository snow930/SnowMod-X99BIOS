# HUANANZHI X99-AD3 (Custom BIOS)

> **Supported Board**: HUANANZHI X99-AD3 (10-phase VRM edition, **V1 / V2 compatible**, 16 MB SPI Flash; **V3 / V4 require a dedicated build — do NOT cross-flash**)  
> **Verification Status**: ✅ Community-tested (real-hardware community feedback confirms OC/turbo unlock, native ReBAR, and manual memory timing tuning all work properly)  
> **Quick Entry**: [📦 Download Release Flash Kit (X99-AD3-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from HUANANZHI's official **X99-AD3 V4.4 (2023-03-01)** stock image `AD3V44.bin` (`$FID = X9AD3008`). Integrates full-dynamic E5 v3 turbo unlock, independent IA/CLR undervolting, unlocked hidden overclocking and manual memory timing/voltage tuning menus, transplanted native Resizable BAR (linked directly to `大于 4G 地址解码` / `Above 4G Decoding`, no `ReBarState.exe` needed), and Chinese–English reference & annotation menus.

---

## ✨ What Does This Flash Bring?

- **E5 v3 All-Core Dynamic Turbo Unlock + Drop-In E5 v4 Compatibility**: Precisely cleans `0x306F2` microcode while preserving E5 v4 microcode and `MPDT`; supports menu-based multiplier capping and power-limit relaxation when unlocked, and automatically skips multiplier unlock on E5 v4 CPUs.
- **2-Rail Independent Undervolting + Manual Memory Timing & Voltage Tuning**: Supports independent Core (IA) and Ring/Cache (CLR) negative voltage offsets (`20–110 mV`, `5 mV` steps), and adds the **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`)** menu under `内存配置` (`Memory Configuration`) (set `DIMM 配置文件` / `DIMM profile` to `手动` / `Manual` inside to tune Command Rate, primary/secondary timings, and DRAM voltage).
- **Transplanted Native Resizable BAR (Single-Switch Linked, No `ReBarState.exe`)**: Bound directly to **`大于 4G 地址解码` (`Above 4G Decoding`)** (enabled by default, CSM disabled by default), enabling ReBAR automatically after clearing CMOS — **having no separate ReBAR option in the BIOS menu is expected by design**.
- **Player-Focused Chinese–English Reference & Annotation UI**: Concise professional Chinese in the left pane; the right pane pins `[Original English Name]` on the top line, with practical `[本固件]` ("This Firmware") notes on key items. Built-in `SimSun 16px` font with 0 missing glyphs across the entire firmware.
- **Win11 Microcode Safe Bypass**: Includes `WIN11_MCUPDATE_TOGGLE.bat`, using a Microsoft official signature replacement scheme to avoid Win11 24H2/25H2 microcode-deletion BSOD Automatic Repair loops.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Strictly No Cross-Hardware-Revision Flashing**: This firmware is ONLY for HUANANZHI **X99-AD3 (10-phase VRM edition, V1 / V2 compatible**, 16 MB SPI Flash); **V3 / V4 require their dedicated build — do NOT force-flash this image!** While this build has community real-hardware confirmation (turbo unlock, native ReBAR, and memory timing tuning all verified), always confirm your hardware revision and keep your stock backup before flashing.
> 2. **Choose Correctly Between `[1]` Sweet-Spot Default Edition and `[2]` Stock-Defaults Edition (`_DEF`)**:
>    - **`[1]` Sweet-Spot Default Edition** (`AD3ZH_8M.bin` / `AD3ZH.ROM`, top choice for most users): Enables the master turbo switch, Package C2 limit (C3/C6 off), pure UEFI (CSM off), and native ReBAR (via `Above 4G`) by default — ideal for mainstream UEFI GOP GPUs from the past decade.
>    - **`[2]` Stock-Defaults Edition** (`AD3ZH_DEF_8M.bin` / `AD3ZH_DEF.ROM`, for legacy / non-GOP display-only GPUs): Keeps 100% of modded features while restoring factory default settings (**CSM enabled, Above 4G/ReBAR disabled by default**) to prevent black screens on older GPUs.
> 3. **Strongly Prefer Flashing Only the 8MB BIOS Region**: Use [`FLASH_WINDOWS_AD3_BIOS_ONLY.bat`](FLASH_WINDOWS_AD3_BIOS_ONLY.bat) first (flashes only the upper 8MB BIOS region without touching factory IFD/ME, with hardware pre-check, backup, and read-back verification) — safest and easiest to roll back. Use [`FLASH_WINDOWS_AD3_FULL.bat`](FLASH_WINDOWS_AD3_FULL.bat) only if writing the full 16MB image is genuinely needed.

---

## 🚀 3-Step Flashing & Setup

### Step 1: Back Up & Flash Firmware

1. **Windows (8MB-Only Recommended)**: Place `Huananzhi-X99-AD3` in a **short ASCII-only path** (e.g., `D:\X99AD3\`), right-click [`FLASH_WINDOWS_AD3_BIOS_ONLY.bat`](FLASH_WINDOWS_AD3_BIOS_ONLY.bat) → **Run as administrator**, select `[1]` (Sweet-Spot edition) or `[2]` (Stock-Defaults edition), and press `Y` when FPT asks for confirmation.
   - The script automatically backs up the current 8MB BIOS to `BACKUP_BIOS_PRE_AD3.BIN`, flashes `AD3ZH_8M.bin` (or `_DEF_8M.bin`), and performs read-back verification.
   - To flash the full 16MB image if truly needed, run [`FLASH_WINDOWS_AD3_FULL.bat`](FLASH_WINDOWS_AD3_FULL.bat) (flashes `AD3ZH.ROM`); in DOS, boot into FreeDOS, run `X_AD3.bat`, and press `Y`.

### Step 2: Clear CMOS & Tune Parameters as Needed

1. After flashing, reboot and clear CMOS — or enter BIOS, press **`F3`** to load Optimized Defaults, and press **`F4`** to save and reboot.
2. At this point, the master turbo switch, native Resizable BAR (enabled with `Above 4G Decoding`), pure UEFI, C2 package limit, and ASPM optimizations are active, starting safely at `0 mV` default voltage offset. To tune voltages or cap multipliers further, go to **`Intel 平台设置 → 超频设置` (`Intel Platform Setup → OverClocking Feature`)** using the table below:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo and voltage tuning |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto max) or manual cap | `0` automatically unlocks max all-core turbo; set a manual cap to lower sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `50` ~ `65` / `[-]` | Start stress testing from `-50 mV` (`5 mV` steps) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache and IMC stability under heavy high-capacity RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / `[-]` | Avoid undervolting cache too deeply to prevent WHEA errors (`5 mV` steps) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2 state` / `Disable` / `Disable`, default) | Prevents voltage-droop freezes during rapid light/heavy load transitions under heavy undervolting |

> [!WARNING]
> **Always verify the voltage sign: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (negative undervolt)!**  
> If `偏移符号` (`Offset Prefix`) is set to `[+]` (positive), the engine does not take effect; supported range is `20–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Safe Bypass & Verify ReBAR

1. In Windows, right-click [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) → **Run as administrator**, and press `Y` to enable the Microsoft-signed microcode bypass (**NEVER delete `System32\mcupdate_GenuineIntel.dll` directly**, or Win11 24H2/25H2 will enter a BSOD Automatic Repair loop).
2. This build transplants native `PciBus` Resizable BAR bound directly to `大于 4G 地址解码` (`Above 4G Decoding`, enabled by default). **No need to run `ReBarState.exe`** — reboot into Windows and verify `Resizable BAR` shows `Enabled` in **GPU-Z**.

---

## ❓ FAQ & Rollback

**Q: Why is there no standalone `Re-Size BAR` option below "Above 4G Decoding" in the BIOS menu?**  
A: This is **expected by design**, not an omission! The HUANANZHI X99-AD3 stock base menu structure has no reserved standalone ReBAR control, so under `高级 → PCI 子系统设置` (`Advanced → PCI Subsystem Settings`), `SR-IOV 虚拟化支持` (`SR-IOV Support`) follows immediately below `大于 4G 地址解码` (`Above 4G Decoding`). This firmware binds native ReBAR directly to **`大于 4G 地址解码` (`Above 4G Decoding`)** (enabled by default, also noted in the right-hand help pane): keeping it enabled turns ReBAR on automatically; if a specific legacy device needs ReBAR disabled, simply set `大于 4G 地址解码` (`Above 4G Decoding`) to `禁用` (`Disabled`).

**Q: Black screen, cannot enter BIOS, or no display on an older GPU after flashing?**  
A: The Sweet-Spot edition disables CSM by default (pure UEFI). If you use an older GPU without UEFI GOP support, select `[2]` Stock-Defaults Edition (`AD3ZH_DEF_8M.bin`) in the flash script, or use a UEFI-capable GPU to enter BIOS and enable CSM.

**Q: GPU-Z still shows `Resizable BAR` as `Disabled` in Windows. How do I troubleshoot?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) is enabled and `CSM` is disabled in BIOS (no need to run `ReBarState.exe` on this build);
3. Whether your OS drive uses GPT partitioning + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the official factory base image?**  
A:
- **Restore pre-flash BIOS**: Open an Administrator terminal in the kit directory and run the following command to flash back the auto-generated 8MB backup:
  ```bat
  fptw64.exe -f BACKUP_BIOS_PRE_AD3.BIN -bios
  ```
- **Restore official factory base image**: Copy the official factory 16MB image [`bak/AD3V44.bin`](bak/AD3V44.bin) from this directory to the current directory and run:
  ```bat
  fptw64.exe -f AD3V44.bin
  ```
- **Restore stock Windows microcode**: Run [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) and press `R` for one-click lossless restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Details</summary>

Deeply customized from the stock image **`AD3V44.bin`** inside HUANANZHI's official **X99-AD3 V4.4 (2023-03-01)** BIOS archive [`X99-AD3V4.423-03-01.rar`](https://www.huananzhi.com/attach/Drive/X99-AD3Drive/X99-AD3V4.423-03-01.rar) (`$FID = X9AD3008`, SMBIOS `HUANANZHI / X99-AD3 / V4.4 / HNZ-202303012023`, single-socket LGA2011-3 DDR3, 10-phase VRM edition, V1/V2 compatible) — all FV/FFS checksums, LZMA round-trips, SimSun 16px zero-missing-glyph bitmap font, `$SPF` offset relocation, 4-store default sync, native `PciBus` relocation, and byte-for-byte factory IFD/ME verification completed:

1. **Full Preservation of Factory Base (IFD / ME / SMBIOS / Hardware Drivers)**
   - The first 8 MB (`0x00000000–0x007FFFFF`, Flash Descriptor / IFD + Intel ME) of `AD3ZH.ROM` is byte-for-byte identical to official `AD3V44.bin`;
   - The upper 8 MB BIOS region completely preserves factory `DAF4BF89` static SMBIOS data (`HUANANZHI / X99-AD3 / V4.4 / HNZ-202303012023`), boot Logo, `NCT5532D` SmartFan thermal control, NVMe stack, TPM 1.2/2.0, `RtkUndiDxe` (`32d4b2dd`) onboard Gigabit LAN, and factory audio/USB drivers.
2. **Chinese–English Reference & Annotation UI + Same-Lineage SimSun 16px Bitmap Font**
   - Fully localized the three core interactive modules `AMITSE` (`B1DA0ADF`, 161 entries), `Setup` (`899407D7`, 679 left-pane / 153 help entries), and `Platform` (`ABBCE13D`, 4,314 left-pane / 863 help entries), keeping the `x-UEFI-AMI` language package byte-for-byte intact; right-pane help pins `[Original English Name]` on line 1 and attaches `[本固件]` practical notes on OC, voltage, C-State, Above 4G/ReBAR, CSM, and ASPM options;
   - Preserves stock `AMITSE` executable code while embedding the `SimSun 16px` 1bpp `SimpleFont` bitmap font (`103` narrow + `814` wide, `917` glyphs total), verified with **0 missing glyphs, 0 blank bitmaps, and 0 terminology blacklist hits**.
3. **`A134C001` Full-Dynamic Menu-Linked Turbo Unlock & IA / CLR Independent Undervolt Engine**
   - Precisely matches this board's `Platform` `IntelSetup` struct (total size **`0x17CB`** bytes: `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644 / Prefix = 0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F / Prefix = 0x1681`, `CLR Min Ratio = 0x17A7`), injecting the `A134C001-0001-4C34-9A00-000000000001` dynamic DXE driver into `FV[1]`;
   - **Master Switch & Independent Tuning**: `超频功能总开关` (`OverClocking Feature`, `0x161E`) defaults to enabled (set to disabled to skip); issues IA Core and CLR Ring negative voltage offsets independently via `MSR 0x150` Plane 0 / Plane 2 (`20–110 mV`, `5 mV` steps, starting safely at `0 mV`);
   - **SDM Hardware Microcode Gating + Power-Limit Relaxation**: Self-checks via `wrmsr(0x8B,0) → cpuid(1) → rdmsr(0x8B)`, executing Haswell-EP all-core turbo unlock only when `CPUID == 0x306F2` with no microcode loaded (automatically skips multiplier unlock on E5 v4), relaxes default power limits when unlocked to `PL1 = 220 W / PL2 = 250 W`, and finally sets `MSR 0x194[20]` (`OC_LOCK`).
4. **All Hidden Overclocking & Memory Timing Menus Unlocked (`Platform` IFR)**
   - Removes `SUPPRESS_IF` restrictions for Xeon E5 CPUs on **`超频功能总开关` (`OverClocking Feature`, `0x03F0`)** (`OverclockingSupport == 0 → 0xFF`), **`页面策略` (`Page Policy`, `0x007D`)**, **`内存训练` (`Memory Training`, `0x007E`)**, and **`至尊版 (XE) 倍频限制` (`XE Ratio Limit`, `0x0381`)**;
   - Directly inserts the **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`, `0x0081`)** entry inside `内存配置` (`Memory Configuration`, `0x0004`), allowing manual adjustment of Command Rate (`1N/2N/3N`), primary timings (`tCL/tRCD/tRP/tRAS`), secondary timings, and DRAM voltage (after entering, change **`DIMM 配置文件`** / `DIMM profile` from `禁用` to `手动` to expose all timing and voltage items), and accurately shifts all `2,113` subsequent `Platform` IFR offsets inside `$SPF` (`fe612b72`) by `+15` bytes.
   - **`SnowMod-AD3-V2` Fix Note**: Synced `Platform` FormSet package length at `$SPF + 0x7A4F0` (`207106 → 207121`, `+15`) with exact LZMA uncompressed length.
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible, `MPDT` Preserved)**
   - Removes Haswell-EP **`0x000306F2 rev 0x3D`** (`0x8400` B) from the `FV[2]` microcode region `17088572` (`0xE91118`), shifts and aligns `0x000406F0` (`0xE99930`) and **`0x000406F1 rev 0x0B000038` (`0xEA1530`, Broadwell-EP E5 v4 production)**, updates `FIT[1..3]` (`0xD90000`), and **completely preserves the trailing `MPDT` structure (`0xEB1130`)** and `0x000306F1` microcode.
6. **Transplanted Native `PciBus` Resizable BAR Engine (Single-Switch Linked to `大于 4G 地址解码`, No `ReBarState.exe`)**
   - Transplanted the same-lineage native ReBAR `PciBus` (`3C1DE39F`) driver and relocated it to this board's `Setup` struct (`DataSize = 0x7D`, `Above 4G Decoding = Setup[0x48]`, with offsets `0x49..0x6A` aligned item-by-item);
   - Because stock `AD3V44.bin`'s menu structure reserves no separate `Re-Size BAR Support` slot, this firmware binds `Re-Size BAR Support` directly to **`大于 4G 地址解码` (`Setup[0x48]`)** — **no standalone ReBAR option appears below "Above 4G Decoding" in the BIOS menu (`SR-IOV 虚拟化支持` follows immediately); do not mistake this for a missing feature**;
   - `Above 4G Decoding` is enabled and `CSM` is disabled by default — **native Resizable BAR activates out of the box after clearing CMOS and shows `Resizable BAR: Enabled` in GPU-Z without running `ReBarState.exe`** (to disable ReBAR, set `大于 4G 地址解码` to `禁用`).
7. **4-Store Default Synchronization (`FV[0] StdDefaults`, `9221315B`, `FE612B72 ($SPF)`, and `Setup/Platform` IFR)**
   - `Above 4G Decoding = Enabled` (`Setup[0x0048] = 1`, enables native ReBAR), `CSM Support = Disabled` (`Setup[0x0074] = 0`), `ACPI Sleep State = Suspend Disabled` (`Setup[0x002A] = 0`)
   - `OverClocking Feature = Enabled` (`0x161E = 1`), `Overclocking Lock = Disable` (`0x13DC = 1`)
   - `CPU C State = Enable` (`0x0069 = 1`), `Package C State limit = C2 state` (`0x006C = 1`), `CPU C3 report = Disable` (`0x006D = 0`), `CPU C6 report = Disable` (`0x006E = 0`)
   - `PCH DMI ASPM = Disabled` (`0x01B5 = 0`), `PCIe Root Port 1~8 L1 Substates = Disabled` (`0x0281–0x0288 = 0`), `MemTest = Disable` (`0x11EF = 0`), `Command Timing = Auto` (`0x1245 = 0`)

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

> **`bak/` Folder Note**: [`AD3V44.bin`](bak/AD3V44.bin) inside `bak/` is the official factory 16 MB base image for **HUANANZHI X99-AD3 (10-phase VRM V1/V2 compatible, V4.4 2023-03-01)** used as the foundation for this mod (also kept for first-8 MB consistency comparison and factory rollback).

```text
Huananzhi-X99-AD3/
├─ AD3ZH_8M.bin                      # 8MB BIOS region image (recommended, preserves factory IFD/ME)
├─ AD3ZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS region (stock defaults, legacy GPU compatible)
├─ AD3ZH.ROM                         # 16MB full image (factory IFD/ME + modded BIOS region)
├─ AD3ZH_DEF.ROM                     # Stock-defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_AD3_BIOS_ONLY.bat   # Windows preferred: elevate + backup + 8MB BIOS-only flash + verify
├─ FLASH_WINDOWS_AD3_FULL.bat        # Windows fallback: elevate + backup + full 16MB flash
├─ X_AD3.bat / X_AD3_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat         # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                         # Chinese documentation
└─ bak/
   └─ AD3V44.bin                     # Official factory X99-AD3 V4.4 (2023-03-01, X9AD3008) 16MB base backup
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`AD3ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for `-bios` in Windows) | `7c27d2d8804f45c3c65ba48925eef43a` | `d58b21bdd3aa22454ec076a96298d8a5daeb7ae5be02e7752430574f2011d57b` |
| **`AD3ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (factory defaults, legacy/non-GOP GPU compatible) | `8863bfb11e22f696fce22287a9c25963` | `cb308ec005109732481e1aabb1d4fbc42f9da3d69c5f943d139b502e380dd35e` |
| **`AD3ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to factory) | `de4fe12473aafb8d0b484c6502d6ca0e` | `80c29c17d3978aabdb5ef9049b720a4f147c27f1b54782762ce712ecd8621c8c` |
| **`AD3ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB factory IFD/ME, stock defaults, legacy GPU compatible) | `90ea5e76b75f427b7e4bfd9e7aa46515` | `8c3217b1dd8f387f29dfaf8c775ba28785d0167c2a332ee959cb345a39319d06` |
| [`bak/AD3V44.bin`](bak/AD3V44.bin) | `16,777,216` | Official factory 16MB base dump (`X9AD3008`, 2023-03-01) | `be755fc9775ca79f8f4ce800417c08f2` | `7df684454181f8fa439e59be0a57c95dc10f0fa78922988997c772cbab395fe6` |

</details>
