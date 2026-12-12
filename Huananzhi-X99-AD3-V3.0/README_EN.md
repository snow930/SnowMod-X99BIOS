# HUANANZHI X99-AD3 V3.0 (6-Phase VRM Edition) (Custom BIOS)

> **Supported Motherboard**: HUANANZHI X99-AD3 V3.0 (6-Phase VRM Edition) (Single-Socket LGA2011-3 DDR3, 16MB SPI Flash, `$FID = X9AD3010`) ｜ **Verification Status**: ✅ Community-tested ([Issue #7](https://github.com/snow930/SnowMod-X99BIOS/issues/7): `E5-2696 v3` + AMD Radeon AI PRO R9700 32GB + Ubuntu Linux, flashed `AD3V3ZH.ROM` via `AfuEfix64.efi`, booted out of the box with native 32G ReBAR working directly, `BAR=32768M`)  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/X99-AD3-V3.0-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the official HUANANZHI `X99-AD3 V3.0` package [`X99AD3-V4.52023-11-21.rar`](http://www.huananzhi.com/attach/Drive/X99-AD3Drive/X99AD3-V4.52023-11-21.rar) (`增加Resizable BAR_S3_010_2023-11-21`, `$FID = X9AD3010`, SMBIOS `HUANANZHI / X99-AD3 / V4.5 / HNZ-202311212023`), with stock IFD/ME, hardware drivers, and factory board model fully preserved. Built for **no-external-tool, out-of-the-box use**: once flashed, you can directly adjust independent IA/CLR/SA negative voltage offsets and all-core turbo unlock in the BIOS Chinese–English reference & annotation menus, with native Resizable BAR support included.

---

## ✨ What You Get After Flashing

* **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` (firmware behavior) notes on key items; includes a built-in `SimSun 16px` bitmap font with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolting**: No external EFI driver required — built-in `A134C001` v5 engine (paired with the 3-site `PpmInitialize` unlock patch so power limits and frequency bands are not overwritten/locked) lets you directly tune Core (IA), Ring/Cache (CLR), and Uncore/System Agent (SA) negative voltage offsets (`5–110 mV`) and power limits/multipliers in BIOS, starting safely at `0 mV` by default; E5 v4 CPUs also work drop-in.
* **Stock Native ReBAR Out of the Box (No Tool Needed)**: Retains the stock native `PciBus` ReBAR engine with `Above 4G Decoding` (`大于 4G 地址解码`) and `Re-Size BAR Support` (`Resizable BAR 支持`) enabled and `CSM` disabled by default — works immediately after clearing CMOS, with **no need to run `ReBarState.exe`**.
* **Hidden Menus Unlocked + Out-of-the-Box Stability Tuning**: Unlocks `超频设置` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), and `XE 倍频限制` (`XE Ratio Limit`) (plus `内存时序与电压手动调节` / `Memory Timings & Voltage Override`), with tuned defaults for C-State (C2 Package limit, C3/C6 disabled), PCIe ASPM/L1 power-saving disabled, and fast boot with MemTest disabled to reduce idle freezes and GPU drop-out risks when undervolting.
* **Win11 Anti-BSOD Microcode Toggle Included**: Includes a Microsoft-signed microcode bypass script, fully compatible with Win11 24H2 / 25H2.

---

## ⚠️ Must-Read Before Flashing (3 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Model & Testing Notes**: This firmware is **strictly for the 6-Phase VRM X99-AD3 V3.0** (16MB SPI Flash); **for 10-Phase VRM V1 / V2 boards, use [`Huananzhi-X99-AD3/`](../Huananzhi-X99-AD3/README.md) — NEVER cross-flash!** This build has been verified by a community user on real hardware ([Issue #7](https://github.com/snow930/SnowMod-X99BIOS/issues/7): `E5-2696 v3` + AMD R9700 32GB + Ubuntu Linux, flashed the sweet-spot build via UEFI Shell `AfuEfix64.efi AD3V3ZH.ROM /P /B /N /X`, booted out of the box with native 32G ReBAR active, `rocm-smi` and local inference stress tests passed). Always keep a stock backup on your first flash.
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`AD3V3ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock-Defaults Variant** (`AD3V3ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features, only leaving stock CSM enabled by default so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\AD3V3\`) and prefer running **`FLASH_WINDOWS_AD3V3_BIOS_ONLY.bat`** to flash only the latter 8MB without touching stock IFD/ME — lowest risk, with automatic read-back verification.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the package to a **short ASCII-only path** (e.g., `C:\AD3V3\`).
2. Right-click **`FLASH_WINDOWS_AD3V3_BIOS_ONLY.bat`** → **Run as administrator**.
3. Follow the prompt and enter **`1`** (Sweet-Spot) or **`2`** (Stock-Defaults), verify the board info and enter **`Y`**; the script automatically backs up your current BIOS as `BACKUP_BIOS_PRE_AD3V3.BIN` (verifying `8,388,608` bytes), writes the firmware (press **`Y`** when FPT prompts), and performs automatic read-back verification.
   * For a full 16MB flash, use `FLASH_WINDOWS_AD3V3_FULL.bat`; in DOS, boot into FreeDOS and run `X_AD3V3.bat`.
   * In headless/server Linux environments, if `flashrom` is blocked by stock 5.11 SMM protection, you can flash from UEFI Shell using AMI `AfuEfix64.efi AD3V3ZH.ROM /P /B /N /X` (community-tested and working).

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After rebooting from the flash, **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
2. At default settings, all voltage offsets start safely at **`0 mV`**. Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Master switch for turbo unlock and voltage tuning |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a multiplier cap to reduce heat/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress-testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | With large RAM capacities, don't push too low to avoid WHEA errors (`5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Probes `0x80000310` before applying; safely skipped if fused/disabled on retail stepping (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **Must-Check Before Tuning Voltage: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (minus sign, pre-configured by default)!** Never change it to `[+]` (the engine safely ignores positive offsets); the valid `A134C001` v5 undervolt range is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Safe Bypass & Verify

1. Once in Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → **Run as administrator**, and press **`Y`** to enable the Microsoft-signed microcode bypass (**NEVER delete `System32\mcupdate_GenuineIntel.dll` directly**, or Win11 24H2/25H2 will enter an automatic repair BSOD boot loop).
2. This build uses the native `PciBus` ReBAR engine, so **you do NOT need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ & Rollback

**Q: What if I get a black screen on boot or no display on an older GPU after flashing?**  
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Stock-Defaults (`AD3V3ZH_DEF_8M.bin`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are `Enabled` and `CSM` is `Disabled` in BIOS (no need to run `ReBarState.exe` on this build);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
* **Restore pre-flash backup** (recommended): From an elevated terminal in an ASCII-only folder, run `fptw64.exe -f BACKUP_BIOS_PRE_AD3V3.BIN -bios`.
* **Restore stock 16MB image**: Copy [`bak/X9AD3010.bin`](bak/X9AD3010.bin) to the current directory and run `fptw64.exe -f X9AD3010.bin` in an elevated terminal.
* **Restore original Win11 microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized based on the official HUANANZHI `X99-AD3 V3.0` package [`X99AD3-V4.52023-11-21.rar`](http://www.huananzhi.com/attach/Drive/X99-AD3Drive/X99AD3-V4.52023-11-21.rar) (`增加Resizable BAR_S3_010_2023-11-21`, `$FID = X9AD3010`, SMBIOS `HUANANZHI / X99-AD3 / V4.5 / HNZ-202311212023`) (verified for all FV/FFS checksums, LZMA round-trip, SimSun 16px zero-missing-glyph bitmap font, 4-store default synchronization, `audit-ffs`, and byte-for-byte stock IFD/ME parity):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS)**
   * The first 8MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of both `AD3V3ZH.ROM` and `AD3V3ZH_DEF.ROM` is byte-for-byte identical to [`bak/X9AD3010.bin`](bak/X9AD3010.bin);
   * `AMITSE.efi` top/bottom banners updated to `SnowMod-X99BIOS` (preserving `%04x` / `%x.%02x.%04x` format specifiers with PE CheckSum recalculated), while keeping the stock boot Splash Logo (`7BB28B99`);
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) updates Type 0 (`SnowMod-AD3V3-V10` / `12/08/2026`), Type 1, Type 2 Version (`V4.5 / SnowMod-V10`), and the first Type 11 OEM string at `ReadyToBoot`, **fully preserving the stock Type 2 motherboard manufacturer and model**.
2. **Chinese–English Reference & Annotation UI + SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` modules while keeping the `x-UEFI-AMI` language pack byte-for-byte intact; the first line of the right-pane help retains `[Original English Name]` followed by `[本固件]` effective behavior notes;
   * Built a **907-glyph** (103 narrow + 804 wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, 0 glossary blacklist hits, and 100% format-specifier parity**.
3. **`A134C001` v5 Fully Dynamic Turbo Unlock + IA/CLR/SA Independent Undervolt + 3-Site `PpmInitialize` Patch**
   * Injected the `A134C001` v5 driver (`11,264 B` PE, diagnostic variable `Sm17ECA134D`) tailored to this board's `IntelSetup` (total size **`0x17EC`** bytes: `OverClocking Feature = 0x163F`, `PL1/PL2 = 0x13D6/0x13DD`, `Core Max OC Ratio = 0x1661`, `Core Voltage Offset/Prefix = 0x1665/0x1667`, `CLR Max OC Ratio = 0x169C`, `CLR Voltage Offset/Prefix = 0x16A0/0x16A2`, `Uncore (SA) = 0x16A5/0x16A7`, `CLR Min Ratio = 0x17C8`), supporting dynamic turbo unlock, IFR PL1/PL2 read + PCU CSR `0x0A0040E8/EC` sync, and independent IA / CLR / SA `[-]` undervolting (`5–110 mV`, `5 mV` steps);
   * Applied the unified 3-site safety patch to `PpmInitialize (3FFCAE95)` (`sigA`, `15,040 B`) and recalculated PE OptionalHeader `CheckSum` to prevent `ExitPmAuth` from locking power limits and PCU CSRs (see [`docs/CONVERGENCE_MATRIX.md`](../docs/CONVERGENCE_MATRIX.md)).
4. **Hidden OC Menu Unlock (Memory Timings Already Stock-Exposed)**
   * Removed `SUPPRESS_IF` hiding conditions under Xeon E5 for `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`;
   * Stock `Memory Timings & Voltage Override (0x0081)` is already natively accessible on this board, so **no 15-byte `EFI_IFR_REF` was inserted** and `$SPF (FE612B72)` only synchronizes default values without pointer shifting.
5. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In, Preserves `MPDT`)**
   * Removed only Haswell-EP `0x000306F2 rev 0x3D` from `FV[2]` `17088572`, compacting forward to keep `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B000038`**, while fully preserving trailing `MPDT` and all non-microcode `FIT` entries (keeping stock `FIT[0].C_V = 0` convention).
6. **Stock Native `PciBus` Resizable BAR Enabled Out of the Box (Path A)**
   * Disassembly audit with `capstone` confirmed the stock `PciBus (3C1DE39F)` natively includes the PCIe ExtCap `0x15` engine, reading `Setup[0x48]` (`Above 4G Decoding`) and `Setup[0x49]` (`Re-Size BAR Support`) respectively;
   * All 4 default storages sync `Above 4G Decoding` and `Re-Size BAR Support` to `Enabled` and `CSM` to `Disabled` (including explicit `EFI_IFR_DEFAULT 0x5B` and `Storage/Video/Other PCI OpROM = UEFI`), so no `ReBarState.exe` is needed after clearing CMOS.
7. **Full 4-Store Default Sync + `_DEF` Stock-Defaults Companion**
   * Synced `FV[0] StdDefaults`, `9221315B`, `FE612B72 ($SPF)` (including `ndef > 0` trailing `DefaultId=0/1` entries), and `Setup/Platform IFR` (including explicit `EFI_IFR_DEFAULT 0x5B` for `CSM/Storage/Video`): `Above 4G Decoding = Enabled` (`0x0048=1`), `Re-Size BAR Support = Enabled` (`0x0049=1`), `CSM Support = Disabled` (`0x0075=0`), `Storage/Video/Other PCI OpROM = UEFI` (`0x007B/0x007C/0x007D=1`), `ACPI Sleep State = Suspend Disabled` (`0x002A=0`), `OverClocking Feature = Enabled` (`0x163F=1`), `Overclocking Lock = Disable` (inverted logic `RAW=1`, `0x13FD=1`), `CPU C State = Enable` (`0x0069=1`), `Package C State limit = C2` (`0x006C=1`), `CPU C3/C6 = Disable` (`0x006D/0x006E=0`), `PCH DMI ASPM = Disabled` (`0x01B5=0`), `PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`), `MemTest = Disable` (`0x11EF=0`), `Command Timing = Auto` (`0x1245=0`), `Bi-directional PROCHOT# = Bidirectional` (`0x13C8=2`), `IA/CLR/SA Offset Prefix = [-]`;
   * **`AD3V3ZH_DEF_8M.bin` / `AD3V3ZH_DEF.ROM`**: Retains 100% of modded features and localized font, restoring only the 4 default storages above back to stock factory defaults.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
Huananzhi-X99-AD3-V3.0/
├─ AD3V3ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ AD3V3ZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ AD3V3ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ AD3V3ZH_DEF.ROM                      # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ FLASH_WINDOWS_AD3V3_BIOS_ONLY.bat    # Windows primary: UAC elevation + backup + 8MB BIOS-only flash + read-back verify
├─ FLASH_WINDOWS_AD3V3_FULL.bat         # Windows alternative: UAC elevation + backup + full 16MB flash
├─ X_AD3V3.bat / X_AD3V3_NOBACKUP.bat   # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ bak/
   └─ X9AD3010.bin                 # Stock 16MB base image ($FID = X9AD3010)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`AD3V3ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `7d368e54a485ca4b81e390eee45eb1cc` | `07e5d03e3716110205340fd6af1343c27a7e1d2bdb47cdb772c4db1bcc58bd62` |
| **`AD3V3ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `8052f383071b85266f747df9e0721c51` | `20dac572509a458e103de9b7eff286807a3fe564268eba001cf5b89d476e20b5` |
| **`AD3V3ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `a96adf26c298fafa9a73848677a5d982` | `325e583d4b472ff4303697ea6e7a51b84573955df1641c41a924197eb6c0a08c` |
| **`AD3V3ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `e1e94216b352cbf4b1284095c28b0b02` | `c31215bd57bf9252ecba700373a15d5477612872b840f3b5a6f1e6e26be2d95b` |
| [`bak/X9AD3010.bin`](bak/X9AD3010.bin) | `16,777,216` | Stock 16MB base image (`X9AD3010`, 2023-11-21) | `92adbf404dbac9c9749d88d46113edf8` | `a910fe0489791385fe4f84d50bf1905473dfc8db7567498d371c32371e1406f0` |

</details>
