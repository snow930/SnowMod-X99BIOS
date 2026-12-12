# aigo X99-D3MAX (Custom BIOS)

> **Supported Board**: aigo X99-D3MAX (LGA2011-3 DDR3, 16MB SPI chip, `$FID = X9MD3001`) ｜ **Verification Status**: ⚠️ Not yet hardware-tested  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/Aigo-X99-D3MAX-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the factory full-dump base image `fullbackup_020826_115501.bin` for the aigo `X99-D3MAX` (`$FID = X9MD3001`, SMBIOS `aigo / X99M D3 MAX / V1.1 / MB-202411052024`, 2024-11-05), completely preserving the factory IFD/ME, hardware drivers, and factory board model strings. Built for **external-tool-free, out-of-the-box** operation: once flashed, you can directly tune IA/CLR/SA 3-rail negative voltage offsets and all-core turbo unlock inside the BIOS Chinese–English reference & annotation menus, with native Resizable BAR support enabled out of the box.

---

## ✨ What Does This Flash Bring?

* **Player-Focused Chinese–English Reference & Annotation UI**: Concise professional Chinese in the left pane; the right pane pins `[Original English Name]` on the top line, with practical `[本固件]` ("This Firmware") notes on key items. Embeds a `SimSun 16px` bitmap font with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolting**: No external EFI driver needed — built-in `A134C001` v5 engine (paired with the 3-site `PpmInitialize` safety patch to prevent power-limit and multiplier lockups) lets you adjust Core (IA), Ring/Cache (CLR), and Uncore (SA) negative voltage offsets (`5–110 mV`, `5 mV` steps) plus power limits and multipliers directly in BIOS, starting safely at `0 mV` by default. E5 v4 CPUs also work as drop-in replacements.
* **Factory Native ReBAR Out-of-the-Box (No External Tools)**: Retains the factory native `PciBus` ReBAR engine with `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) enabled and `CSM` disabled by default. Takes effect immediately after clearing CMOS — **no need to run `ReBarState.exe`**.
* **Hidden Menus Unlocked + Out-of-the-Box Stability Tuning**: Unlocks `超频设置` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), and `XE 倍频限制` (`XE Ratio Limit`) (alongside `内存时序与电压手动调节` / `Memory Timings & Voltage Override`). Pre-tunes C-States (Package C2 limit, C3/C6 disabled), disables PCIe ASPM/L1 power saving, and disables MemTest for fast boot, reducing the risk of idle freezes and GPU dropouts while undervolting.
* **Win11 Anti-BSOD Microcode Toggle Included**: Bundled with a Microsoft-signed microcode bypass script, fully compatible with Windows 11 24H2 / 25H2.

---

## ⚠️ Must-Read Before Flashing (3 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Model & Untested Notice**: This firmware is **⚠️ not yet hardware-tested** (all FV/FFS checksums, LZMA stream round-trips, bitmap font checks, 4-store default sync, byte-for-byte factory IFD/ME verification, and `audit-ffs` DXE audit have passed; real-hardware feedback is pending). Always keep a backup on your first flash, and having an SPI programmer ready is recommended.
> 2. **Choose the Right Variant Before Flashing (the script offers two choices)**:
>    * Choose **`[1]` Sweet-Spot Default Edition** (`D3MAXZH_8M.bin`): Pick this if your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock-Defaults Edition** (`D3MAXZH_DEF_8M.bin`): **Strongly recommended for legacy GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI!** All modded features remain included, while factory default settings (CSM enabled) are preserved to **guarantee safe display output without a black screen**; you can adjust settings in BIOS afterward as needed.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\D3MAX\`) and preferentially run **`FLASH_WINDOWS_D3MAX_BIOS_ONLY.bat`** to flash only the upper 8MB BIOS region without touching the factory IFD/ME — lowest risk and includes automatic read-back verification.

---

## 🚀 3-Step Flashing & Setup

### Step 1: One-Click Firmware Flash

1. Extract the directory to a **short ASCII-only path** (such as `C:\D3MAX\`).
2. Right-click **`FLASH_WINDOWS_D3MAX_BIOS_ONLY.bat`** → **Run as administrator**.
3. Enter **`1`** (Sweet-Spot edition) or **`2`** (Stock-Defaults edition) when prompted, verify the motherboard info and enter **`Y`**. The script automatically backs up your current BIOS to `BACKUP_BIOS_PRE_D3MAX.BIN` (verified at `8,388,608` bytes), writes the firmware (press **`Y`** when FPT prompts), and performs automatic read-back comparison.
   * To flash the full 16MB chip, use `FLASH_WINDOWS_D3MAX_FULL.bat`; in DOS, boot into FreeDOS and run `X_D3MAX.bat`.

### Step 2: Clear CMOS & Tune Undervolt as Needed

1. After flashing and rebooting, **clear CMOS once** (or enter BIOS, press **`F3`** to load Optimized Defaults, then **`F4`** to save and reboot).
2. Voltage offsets default to **`0 mV`** for zero-risk startup. Navigate to **`Intel 平台设置 → 超频设置` (`Intel Platform Setup → OverClocking Feature`)** and adjust as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Beginner Recommended | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for turbo unlock and voltage offset |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a multiplier cap manually to lower temps/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress testing from `-50 mV` (`5 mV` step, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / **`[-]`** | Avoid undervolting too aggressively with high-capacity RAM to prevent WHEA errors (`5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache and IMC stability under heavy high-capacity RAM loads |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore Voltage Offset`) | `0` ~ `30` / **`[-]`** | Automatically probes `0x80000310` before applying; safely skips if masked on retail stepping |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2 state` / `Disable` / `Disable`, default) | Prevents voltage-droop freezes during rapid light/heavy load transitions under heavy undervolting |

> [!WARNING]
> **Check before tuning voltage: `偏移符号` (`Offset Prefix`) MUST be `[-]` (negative sign, pre-set in this firmware)!** Never switch it to `[+]` (the engine safely skips positive offsets); the `A134C001` v4 effective undervolt range is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Safe Bypass & Verify

1. Once in Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** and **Run as administrator**, then press **`Y`** to enable the Microsoft-signed microcode bypass (**NEVER delete `System32\mcupdate_GenuineIntel.dll` directly**, or Windows 11 24H2/25H2 will enter an Automatic Repair BSOD loop).
2. This build includes native `PciBus` ReBAR — **no need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ & Rollback

**Q: What if the screen stays black after flashing or an older GPU shows no display?**  
A: The Sweet-Spot edition disables CSM by default (pure UEFI). If you use an older GPU or mining card without UEFI GOP support, re-flash **`[2]` Stock-Defaults Edition (`D3MAXZH_DEF_8M.bin`)**, or temporarily install a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: GPU-Z still shows `Resizable BAR` as `Disabled` in Windows. How do I troubleshoot?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are enabled and `CSM` is disabled in BIOS (no need to run `ReBarState.exe` on this build);
3. Whether your OS drive uses GPT partitioning + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the official factory base image?**  
A:
* **Restore pre-flash backup** (recommended): From an Administrator terminal in a short ASCII-only directory, run `fptw64.exe -f BACKUP_BIOS_PRE_D3MAX.BIN -bios`.
* **Restore factory 16MB base image**: Copy [`bak/fullbackup_020826_115501.bin`](bak/fullbackup_020826_115501.bin) to the current directory and run `fptw64.exe -f fullbackup_020826_115501.bin` as Administrator.
* **Restore stock Win11 microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** for one-click restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Details</summary>

Deeply customized from the aigo `X99-D3MAX` factory full-dump base image `fullbackup_020826_115501.bin` (`$FID = X9MD3001`, SMBIOS `aigo / X99M D3 MAX / V1.1 / MB-202411052024`, 2024-11-05) — all FV/FFS checksums, LZMA stream round-trips, SimSun 16px zero-missing-glyph bitmap font, 4-store default sync, `audit-ffs`, and byte-for-byte factory IFD/ME verification completed:

1. **Factory Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS)**
   * The first 8MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `D3MAXZH.ROM` and `D3MAXZH_DEF.ROM` is byte-for-byte identical to [`bak/fullbackup_020826_115501.bin`](bak/fullbackup_020826_115501.bin);
   * `AMITSE.efi` header/footer strings updated to `SnowMod-X99BIOS` (preserving `%04x` / `%x.%02x.%04x` format specifiers with PE `CheckSum` recalculated), keeping the factory boot Splash Logo (`7BB28B99`);
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) updates Type 0 (`SnowMod-D3MAX10` / `12/08/2026`), Type 1, Type 2 Version (`V1.1 / SnowMod-V10`), and the first Type 11 OEM string at `ReadyToBoot`, **preserving the factory Type 2 board manufacturer and product name**.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` modules while keeping the `x-UEFI-AMI` language package byte-for-byte intact; right-pane help pins `[Original English Name]` on line 1 and appends `[本固件]` practical behavior notes;
   * Built a **910-glyph** (`103` narrow + `807` wide glyphs) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank bitmaps, 0 terminology blacklist hits, and 100% format-specifier parity**.
3. **`A134C001` v5 Full-Dynamic Turbo Unlock + IA/CLR/SA Independent Undervolt + 3-Site `PpmInitialize` Patch**
   * Injected `A134C001` v5 targeting this board's `IntelSetup` layout (total size **`0x17EC`** bytes: `OverClocking Feature = 0x163F`, `PL1/PL2 = 0x13D6/0x13DD`, `Core Max OC Ratio = 0x1661`, `Core Voltage Offset/Prefix = 0x1665/0x1667`, `CLR Max OC Ratio = 0x169C`, `CLR Voltage Offset/Prefix = 0x16A0/0x16A2`, `Uncore (SA) = 0x16A5/0x16A7`, `CLR Min Ratio = 0x17C8`), supporting full-dynamic turbo unlock, IFR PL1/PL2 readback, and 3-rail IA / CLR / SA `[-]` negative voltage offsets (`5–110 mV`, `5 mV` steps) — all audited via `audit_dxe_driver.py audit-ffs`;
   * Applied the 3-site safety patch to **`PpmInitialize (3FFCAE95)`** with PE OptionalHeader `CheckSum` recalculated to prevent `ExitPmAuth` from locking power limits and PCU CSRs.
4. **Hidden Overclocking Menu Unlocks (Memory Timings Already Open in Stock)**
   * Removed `SUPPRESS_IF` restrictions for Xeon E5 CPUs on `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`;
   * Stock `Memory Timings & Voltage Override (0x0081)` is already natively accessible on this board, so **no 15-byte `EFI_IFR_REF` was inserted** and `$SPF (FE612B72)` only synchronizes default values without pointer shifting.
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible, `MPDT` Preserved)**
   * Removed only Haswell-EP `0x000306F2 rev 0x3D`, compacting and preserving `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B000038`**, while keeping the trailing `MPDT` and all non-microcode `FIT` entries intact.
6. **Factory Native `PciBus` Resizable BAR Out-of-the-Box (Path A)**
   * Stock `PciBus (3C1DE39F)` natively includes the PCIe ExtCap `0x15` engine (`cmp word ptr [rsp + 0x34], 0x15`), reading `Above 4G Decoding` and `Re-Size BAR Support` respectively;
   * All 4 default stores are synchronized to enable `Above 4G` + `Re-Size BAR` and disable `CSM` (including explicit `EFI_IFR_DEFAULT 0x5B` and `Storage/Video/Other PCI OpROM = UEFI`), taking effect after clearing CMOS with no `ReBarState.exe` required.
7. **4-Store Default Synchronization + `_DEF` Stock-Defaults Companion Edition**
   * Synchronized NVRAM `StdDefaults`, `9221315B`, `FE612B72 ($SPF)` (including trailing `DefaultId=0/1` entries where `ndef > 0`), and `Setup/Platform IFR` (including explicit `EFI_IFR_DEFAULT 0x5B` on `CSM/Storage/Video`): `Above 4G Decoding = Enabled` (`0x0048=1`), `Re-Size BAR Support = Enabled` (`0x0049=1`), `CSM Support = Disabled` (`0x0075=0`), `Storage/Video/Other PCI OpROM = UEFI` (`0x007B/0x007C/0x007D=1`), `ACPI Sleep State = Suspend Disabled` (`0x002A=0`), `OverClocking Feature = Enabled` (`0x163F=1`), `Overclocking Lock = Disable` (inverted logic `RAW=1`, `0x13FD=1`), `CPU C State = Enable` (`0x0069=1`), `Package C State limit = C2` (`0x006C=1`), `CPU C3/C6 = Disable` (`0x006D/0x006E=0`), `PCH DMI ASPM = Disabled` (`0x01B5=0`), `PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`), `MemTest = Disable` (`0x11EF=0`), `Command Timing = Auto` (`0x1245=0`), `Bi-directional PROCHOT# = Bidirectional` (`0x13C8=2`), `IA/CLR/SA Offset Prefix = [-]`;
   * **`D3MAXZH_DEF_8M.bin` / `D3MAXZH_DEF.ROM`**: Retains all modded features and localization/bitmap font while restoring all 4 default stores to stock factory settings.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Aigo-X99-D3MAX/
├─ D3MAXZH_8M.bin                       # 8MB BIOS region image (recommended, preserves factory IFD/ME)
├─ D3MAXZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (stock defaults, legacy GPU compatible)
├─ D3MAXZH.ROM                          # 16MB full image (factory IFD/ME + modded BIOS region)
├─ D3MAXZH_DEF.ROM                      # Stock-defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_D3MAX_BIOS_ONLY.bat    # Windows preferred: UAC elevation + backup + 8MB BIOS-only flash + verify
├─ FLASH_WINDOWS_D3MAX_FULL.bat         # Windows fallback: UAC elevation + backup + full 16MB flash
├─ X_D3MAX.bat / X_D3MAX_NOBACKUP.bat   # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ bak/
   └─ fullbackup_020826_115501.bin                 # Factory 16MB base dump ($FID = X9MD3001)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`D3MAXZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `69d63e1a549aa654ecedb46bb46ff38b` | `f059c4247fe6fcd7c0cb61abc5774d6bd0cb393d61dfd7a8e7ea0362e9ac2fe7` |
| **`D3MAXZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (factory defaults, legacy/non-GOP GPU compatible) | `54009959467f68838a7bdba2bbd99578` | `c577cbdd36d7d548341f1a5df01bb960f86113e33985019a362cad466aeb1c03` |
| **`D3MAXZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to factory) | `9fd8724bf0172c98bb846db8c831d398` | `e11800c56b2251f88cca2a37bad7cd91a5e09486177afc6f5ea3516613cf91a6` |
| **`D3MAXZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB factory IFD/ME, stock defaults, legacy GPU compatible) | `8cc0a7240cce056c5231c3495439981d` | `d045df725b2bd170aea1075520f178118fb6a24214901b1e250456450148a2ac` |
| [`bak/fullbackup_020826_115501.bin`](bak/fullbackup_020826_115501.bin) | `16,777,216` | Factory 16MB base dump (`X9MD3001`, 2024-11-05) | `7d2694db41149eff999b159a80682f67` | `7e54f10a445312f64490b95d85f138568b32a910c0cf97ddce2bb3025b260259` |

</details>
