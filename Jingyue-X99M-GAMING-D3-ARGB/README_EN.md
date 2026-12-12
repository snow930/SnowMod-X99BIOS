# JGINYUE X99M GAMING D3/ARGB (Custom BIOS)

> **Supported Motherboard**: JGINYUE X99M GAMING D3/ARGB (`$FID = X9MPS007`, 2026-03-18, Single-Socket LGA2011-3 DDR3, 16 MB SPI Flash)
>
> **Verification Status**: `⚠️ Untested on real hardware` (all FV/FFS checksums, LZMA round-trips, zero-missing-glyph SimSun 16px bitmap font, 4-store defaults sync, and byte-for-byte stock IFD/ME verification passed, awaiting real-hardware power-on feedback)
>
> **Quick Entry**: [📦 Download One-Click Flash Kit (`X99M-GAMING-D3-ARGB-flash-kit.zip`)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/X99M-GAMING-D3-ARGB-flash-kit.zip) ｜ [中文说明](README.md)

A dynamic all-core turbo unlock BIOS deeply customized from the official JGINYUE **`X9MPS007` non-turbo-unlocked stock base image** [`bak/X9MPS007.bin`](bak/X9MPS007.bin), featuring an out-of-the-box Chinese–English reference & annotation UI. Unlike the official fixed-parameter turbo-unlock build, this build lets you tune 3-rail Core, Cache, and SA negative voltage offsets, ratios, and memory timings directly in the Chinese menu, with native Resizable BAR enabled by default.

---

## ✨ What This Mod Brings

- **Dynamic All-Core Turbo Unlock + Independent 3-Rail IA / CLR / SA Undervolt**: Injects the `A134C001` v5 dynamic engine to replace the official fixed, non-tunable `Ser8989_DXETurboHack` (keeping stock `PpmInitialize` untouched), allowing independent negative voltage offsets (`5–110 mV`, starting safely at `0 mV`) for **IA (CPU Core)**, **CLR (Ring/Cache)**, and **SA (Uncore/System Agent)** right inside the menu while synchronizing IFR PL1/PL2 and PCU CSR power limits; automatically skips ratio unlocking while preserving undervolt control when an E5 v4 CPU is installed.
- **Player-Focused Chinese–English Reference & Annotation Menu**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right pane, and `[本固件]` practical effect notes on key items; embeds a `SimSun 16px` bitmap font (0 missing glyphs, 0 blank glyphs).
- **Native Resizable BAR Out of the Box (Tool-Free)**: The stock `PciBus` natively includes a Resizable BAR engine. This build enables `Above 4G Decoding` and `Re-Size BAR Support` and disables `CSM` by default—active directly after clearing CMOS, **no need to run `ReBarState.exe`**.
- **Hidden OC Menus Unlocked + Stability Defaults Tuned**: Unlocks hidden `超频功能总开关` (`OverClocking Feature`) and `至尊版 (XE) 倍频限制` (`XE Ratio Limit`) menus (while keeping the stock already-exposed memory timings menu); enables Package `C2` state and disables `C3/C6` and redundant PCIe power saving by default to reduce light-load voltage-droop freezes under heavy undervolting.
- **Stock Low-Level Base Preserved + Win11 Microcode Bypass**: Lower 8 MB (IFD/ME) is byte-for-byte identical to the official base image, preserving stock NVRAM, SmartFan control, and onboard LAN / ARGB / audio drivers; includes `WIN11_MCUPDATE_TOGGLE.bat` for one-click OS microcode hot-update bypass.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **This release is currently `⚠️ Untested on real hardware`**: Double-check that your board is **JGINYUE X99M GAMING D3/ARGB** (Single-Socket LGA2011-3 DDR3, 16 MB SPI Flash) before flashing; never cross-flash across models, and keep a stock backup or SPI programmer ready.
> 2. **Interactive Prompt Choice `[1]` Sweet-Spot Default vs `[2]` Stock Default (`_DEF`)**: The flash script asks you to pick a variant—**for modern UEFI-capable GPUs, choose `[1]` (Sweet-Spot Default)**, which disables CSM and enables Above 4G/ReBAR plus turbo efficiency tuning by default; if you use a **legacy GPU / non-GOP display card that shows no output with CSM disabled**, choose **`[2]` (Stock Default `MGD3ZH_DEF_8M.bin` / `MGD3ZH_DEF.ROM`)**, which preserves all modded features (SimSun 16px bitmap font, turbo/undervolt tuning, unlocked menus) while restoring stock default switches (CSM Enabled, Above 4G/ReBAR Disabled).
> 3. **Prefer the 8 MB BIOS-Only Flash Script ([`FLASH_WINDOWS_MGD3_BIOS_ONLY.bat`](FLASH_WINDOWS_MGD3_BIOS_ONLY.bat))**: Writes only the upper 8 MB BIOS region without touching the stock lower 8 MB IFD/ME—lowest risk, with hardware pre-checks, auto-backup, and read-back verification; extract to a **short ASCII-only path** (e.g. `D:\MGD3\`), run as Administrator, and never cut power during flashing.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Flash the Firmware
- **Windows Primary (8 MB BIOS Region Only)**: Place the folder in a short ASCII-only path (e.g. `D:\MGD3\`), right-click [`FLASH_WINDOWS_MGD3_BIOS_ONLY.bat`](FLASH_WINDOWS_MGD3_BIOS_ONLY.bat) → **Run as Administrator**. Choose `[1]` Sweet-Spot Default (or `[2]` Stock Default for legacy GPUs); the script runs hardware pre-checks, backs up `BACKUP_BIOS_PRE_MGD3.BIN`, flashes `MGD3ZH_8M.bin`, and performs read-back verification—press `Y` when FPT prompts.
- **Windows Full-Chip Flash (16 MB Fallback)**: To write the full 16 MB image, run [`FLASH_WINDOWS_MGD3_FULL.bat`](FLASH_WINDOWS_MGD3_FULL.bat) to flash `MGD3ZH.ROM`.
- **DOS Method**: Copy to a FreeDOS bootable USB drive, boot into DOS, run [`X_MGD3.bat`](X_MGD3.bat), and press `Y`.

### Step 2: Clear CMOS & Tune Undervolting / Ratios as Needed
1. After flashing, reboot and clear CMOS, or enter BIOS, press **`F3`** to Load Optimized Defaults, and press **`F4`** to Save & Exit;
2. By default, OverClocking Feature, native Resizable BAR (`Above 4G` + `Re-Size BAR Support`), pure UEFI, Package C2 limit, and ASPM optimizations are all active, **starting safely at `0 mV` undervolt**;
3. Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup → OverClocking Feature`) to adjust undervolting and ratios as needed:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Description |
| :--- | :--- | :--- |
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo unlock & voltage tuning; set to `禁用` (`Disabled`) to bypass for troubleshooting |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (Auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a manual cap to lower sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Prefix`) | `50` ~ `65` / `[-]` | Start stress testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache & IMC stability under heavy large-RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Prefix`) | `35` ~ `45` / `[-]` | Avoid undervolting cache too deeply to prevent WHEA errors (`5 mV` steps, range `5–110 mV`) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Probes `0x80000310` before applying; safely skipped if locked on retail stepping (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2 state / Disabled / Disabled`, default) | Prevents voltage-droop freezes during load transitions under deep negative offsets |

> [!WARNING]
> **Must-Read Before Undervolting: `偏移符号` (Prefix) MUST be set to `[-]` (negative undervolt)!** Entering `[+]` is ineffective—always verify the prefix is `[-]`.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Windows 11 Microcode Bypass & Verify ReBAR
- Boot into Windows, right-click [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) → Run as Administrator, and press `Y` to enable the Microsoft-signed microcode bypass (run again to check status or press `R` for lossless restore; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**).
- This build uses official native `PciBus` Resizable BAR—**no need to run `ReBarState.exe`**. Confirm `Resizable BAR` shows `Enabled` in GPU-Z under Windows.

---

## ❓ FAQ & Rollback

- **Q: Black screen / unable to enter OS after flashing, or older GPU shows no display?**
  - If you use a non-GOP legacy GPU and flashed `[1]` Sweet-Spot Default, disabling CSM by default may prevent display output. Clear CMOS first and use a modern GPU to enable `CSM Support` in BIOS, or re-run the flash script and choose **`[2]` Stock Default (`MGD3ZH_DEF_8M.bin`)**.
  - If excessive undervolting prevents POST, simply **clear CMOS** to restore the default `0 mV` offset.

- **Q: GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Enter BIOS and confirm both `Above 4G Decoding` and `Re-Size BAR Support` are `启用` (`Enabled`), and `CSM Support` is `禁用` (`Disabled`).
  - Also ensure Windows boots in pure UEFI mode on a GPT partition, and that your GPU supports ReBAR with the latest driver installed.

- **Q: How do I roll back to my pre-flash backup or the official stock base BIOS?**
  - **Restore pre-flash backup**: Use the `BACKUP_BIOS_PRE_MGD3.BIN` auto-generated during flashing and run `fptw64.exe -f BACKUP_BIOS_PRE_MGD3.BIN -bios` in an Administrator command prompt.
  - **Restore official stock base image**: Copy [`bak/X9MPS007.bin`](bak/X9MPS007.bin) to the directory and run `fptw64.exe -f X9MPS007.bin` (or flash this 16 MB stock base image with an SPI programmer).
  - **Restore Win11 stock microcode**: Run [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) again and press `R` for lossless restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Mod Technical Details</summary>

1. **Full Preservation of Stock Base (IFD / ME / SMBIOS / Hardware Drivers)**
   - Source: <https://www.jginyue.com.cn/public/upload/0f/aa2669f2a5699785579ea50132c4b5.rar>, non-turbo-unlocked stock base `原版BIOS\EFI\BOOT\X9MPS007.bin` inside the kit, `$FID = X9MPS007`, SMBIOS `JGINYUE / X99M GAMING D3/ARGB / V3.1 / MB-202603182026` / `5.11` / `03/18/2026`.
   - The lower 8 MB (`0x00000000–0x007FFFFF`, Flash Descriptor / IFD + Intel ME) of `MGD3ZH.ROM` is byte-for-byte identical to the official `X9MPS007.bin`, strictly preserving the stock NVRAM partition `FV[0]` (`0x800000–0x83FFFF`);
   - The upper 8 MB BIOS region preserves stock `DAF4BF89` SMBIOS static data (`JGINYUE / X99M GAMING D3/ARGB / V3.1 / MB-202603182026`), boot Logo, NCT5532D SmartFan control, NVMe protocol stack, TPM 2.0, and stock onboard LAN / ARGB / audio drivers.
2. **Chinese–English Reference & Annotation Menu + Same-Origin SimSun 16px Bitmap Font**
   - Fully localized all three interactive modules: `AMITSE` (`B1DA0ADF`, 165 strings), `Setup` (`899407D7`, 679 left-pane + 155 help strings), and `Platform` (`abbce13d`, 4,310 left-pane + 868 help strings), keeping the `x-UEFI-AMI` language pack byte-for-byte intact, pinning `[Original English Name]` on the first line of the right-pane help and adding `[本固件]` practical notes on OC, undervolting, C-State, Above 4G, ReBAR, CSM, S3, and ASPM options;
   - Embedded the `SimSun 16px` 1bpp `SimpleFont` bitmap font (`103` narrow + `811` wide, `914` glyphs total) while keeping stock `AMITSE` executable code untouched, verified with **0 missing glyphs, 0 blank glyphs, and 0 glossary blacklist hits**.
3. **`A134C001` v5 Dynamic Menu-Linked Turbo Unlock + Independent 3-Rail IA / CLR / SA Undervolt Engine (Replacing Official Fixed `Ser8989_DXETurboHack`)**
   - The "turbo BIOS" bundled inside the official archive uses the fixed, non-tunable `Ser8989_DXETurboHack`, which cannot adjust ratios or independent offsets from the BIOS menu. Built on the non-turbo stock `X9MPS007.bin`, this firmware injects the `A134C001-0001-4C34-9A00-000000000001` v5 dynamic DXE driver matched to this board's `Platform` `IntelSetup` struct (total length **`0x17EC`** bytes: `OverClocking Feature = 0x163F`, `PL1/PL2 = 0x13D6/0x13DD`, `Core Max OC Ratio = 0x1661`, `Core Voltage Offset = 0x1665 / Prefix = 0x1667`, `CLR Max OC Ratio = 0x169C`, `CLR Voltage Offset = 0x16A0 / Prefix = 0x16A2`, `SA Voltage Offset = 0x16A5 / Prefix = 0x16A7`, `CLR Min Ratio = 0x17C8`), keeping stock `PpmInitialize` untouched;
   - **Master Switch & 3-Rail Independent Undervolt**: `超频功能总开关` (`0x163F`) is enabled by default (set to Disabled to skip in one click); writes independent negative voltage offsets for IA Core, CLR Ring, and SA via `MSR 0x150` Plane 0 / Plane 2 / Plane 3 (Domain 3 probed via `0x80000310` before writing `0x80000311`, `5–110 mV`, `5 mV` steps, starting safely at `0 mV`);
   - **SDM Hardware Microcode Gating + IFR PL1/PL2 & PCU CSR Power-Limit Sync**: Self-checks via `wrmsr(0x8B,0) → cpuid(1) → rdmsr(0x8B)`, executing Haswell-EP all-core turbo unlock only when `CPUID == 0x306F2` with no microcode loaded (automatically skips ratio unlock when an E5 v4 is installed), reads IFR PL1/PL2 (falling back to `205 W / 230 W` when `0`/disabled) and syncs both `MSR 0x610` and PCU CSR `0x0A0040E8/EC`, finally setting `MSR 0x194[20]` (`OC_LOCK`).
4. **Hidden OC Menus Unlocked (Stock Memory Timings Already Exposed)**
   - The stock `Platform` IFR already natively exposes `页面策略` (`Page Policy`, `0x007D`), `内存训练` (`Memory Training`, `0x007E`), and `内存时序与电压手动调节` (`Memory Timings & Voltage Override`, `0x0081`), so the stock layout is left intact (zero `$SPF` offset shift needed);
   - Removed `SUPPRESS_IF` hidden restrictions under Xeon E5 non-K CPUs for **`超频功能总开关` (`OverClocking Feature`, `0x03F0`)** (`EQ(Q=0x13FD, 0x00) → 0xFF`) and **`至尊版 (XE) 倍频限制` (`XE Ratio Limit`, `0x0381`)** (`TRUE → FALSE`).
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible, `MPDT` Preserved)**
   - Matches the clean microcode layout of the official turbo package: removed Haswell-EP **`0x000306F2 rev 0x3D`** (`0x8400` B) from `FV[2]` microcode region `17088572` (`0xE93978`), shifted `0x000406F0` and **`0x000406F1 rev 0x0B000038` (Broadwell-EP E5 v4 production microcode)** upward and updated `FIT[1..3]` (`0xD90000`), **fully preserving the trailing `MPDT` structure (`0xEB3994`)** and `0x000306F1` microcode.
6. **Official Native `PciBus` Resizable BAR Enabled Out of the Box (No `ReBarDxe` or `ReBarState.exe`)**
   - Verified that stock `PciBus` (`3C1DE39F`) natively includes the PCIe ExtCap `0x15` Resizable BAR engine (byte-for-byte identical to `Angxun-X99-XD3`), directly bound to `Setup[0x0048]` (`Above 4G Decoding`) and `Setup[0x0049]` (`Re-Size BAR Support`);
   - `Above 4G Decoding` and `Re-Size BAR Support` are now enabled and `CSM` is disabled by default—**native Resizable BAR works out of the box after clearing CMOS with no need to run `ReBarState.exe`**.
7. **Full 4-Store Defaults Sync (`FV_NVRAM StdDefaults`, `9221315B`, `FE612B72 ($SPF)`, and `Setup/Platform` IFR)**
   - `Above 4G Decoding = Enabled` (`0x0048 = 1`), `Re-Size BAR Support = Enabled` (`0x0049 = 1`), `CSM Support = Disabled` (`0x0075 = 0`)
   - `OverClocking Feature = Enabled` (`0x163F = 1`), `Overclocking Lock = Disable` (`0x13FD = 1`, stock inverted definition)
   - `CPU C State = Enable` (`0x0069 = 1`), `Package C State limit = C2 state` (`0x006C = 1`), `CPU C3 report = Disable` (`0x006D = 0`), `CPU C6 report = Disable` (`0x006E = 0`)
   - `PCH DMI ASPM = Disabled` (`0x01B5 = 0`), `PCIe Root Port 1~8 L1 Substates = Disabled` (`0x0281–0x0288 = 0`), `ACPI Sleep State = Disabled` (`0x002A = 0`), `MemTest = Disable` (`0x11EF = 0`), `Command Timing = Auto` (`0x1245 = 0`)

</details>

<details>
<summary>📦 Click to expand: Directory File List & MD5 / SHA-256 Checksums</summary>

> **`bak/` Folder Note**: [`X9MPS007.bin`](bak/X9MPS007.bin) inside `bak/` is the official stock BIOS file for **JGINYUE X99M GAMING D3/ARGB** used as the base for this mod (full 16 MB stock image, also used for lower-8 MB comparison and stock rollback).

```text
Jingyue-X99M-GAMING-D3-ARGB/
├─ MGD3ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME)
├─ MGD3ZH_DEF_8M.bin                   # Stock-default 8MB BIOS region (keeps stock defaults, legacy GPU compatible)
├─ MGD3ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ MGD3ZH_DEF.ROM                      # Stock-default 16MB full image (keeps stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_MGD3_BIOS_ONLY.bat    # Windows primary: elevate + backup + flash 8MB BIOS region only + read-back verify
├─ FLASH_WINDOWS_MGD3_FULL.bat         # Windows fallback: elevate + backup + full 16MB flash
├─ X_MGD3.bat / X_MGD3_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # Chinese documentation
└─ bak/
   └─ X9MPS007.bin                     # Stock base BIOS for this board (X99M GAMING D3/ARGB, 2026-03-18, 16MB)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`MGD3ZH_8M.bin`** | `8,388,608` | Modded 8MB pure BIOS region (`0x800000–0xFFFFFF`, primary for Windows `-bios`) | `c04cfd984112723b4eab6a5c00281d1c` | `e9c477bf44b03db181f573bbfa59f5e3528503d43b3016ca178a36e14d85c9b0` |
| **`MGD3ZH_DEF_8M.bin`** | `8,388,608` | Stock-default 8MB pure BIOS region (stock defaults kept, legacy/non-GOP GPU compatible) | `4ce2b431708e511eef3180b26fbfac9b` | `c69b82a5ebdfacca0c66d5bbad8153dccd095c61f5f3b6b3277d1c720b904bf6` |
| **`MGD3ZH.ROM`** | `16,777,216` | Modded 16MB full image (lower 8MB IFD/ME byte-for-byte identical to stock) | `670389b379b4692a3edbe9cc3d9b9b88` | `1b64205602c63f65a389f9d577020636f01df7e9fd33894c69713080f5ce313e` |
| **`MGD3ZH_DEF.ROM`** | `16,777,216` | Stock-default 16MB full image (lower 8MB stock IFD/ME, stock defaults kept, legacy GPU compatible) | `aaa5db41755d897fc29f6960f1bafb19` | `c48582e305fef674cee5c8ed9fdb25b8e1fa973162e3aeb1231899241a084750` |
| [`bak/X9MPS007.bin`](bak/X9MPS007.bin) | `16,777,216` | Official stock 16MB base image (`X9MPS007`, 2026-03-18) | `b62f01a279a195a18cd700e56e66a5ba` | `9d52305975bcf093741eb7f0c39bfa95cabd12c3d3ab3f82f8ae7ab9b68713fd` |

</details>
