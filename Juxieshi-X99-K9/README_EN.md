# MACHINIST X99-K9 (D4) (Modded BIOS)

> **Supported Motherboard**: MACHINIST X99-K9 (D4) (LGA2011-3 DDR4, 16MB SPI Flash, `$FID = X9XK9008`) | **Verification Status**: ⚠️ Not yet hardware-tested  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/Juxieshi-X99-K9-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the MACHINIST `X99-K9 D4` stock image `X99K9D450.bin` (`$FID = X9XK9008`, SMBIOS `MACHINST / X99-K9 / V5.2 / MB-202505052025`, 2025-05-05), with stock IFD/ME, hardware drivers, and factory board vendor/model completely preserved. Built for **out-of-the-box use without external EFI tools**: after flashing, you can directly adjust IA/CLR/SA three-rail undervolting and all-core turbo unlock right inside the BIOS Chinese–English reference-and-annotation menus, with native Resizable BAR enabled out of the box.

---

## ✨ What Do You Get After Flashing?

* **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes added to key items; built-in `SimSun 16px` bitmap font with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolting**: No external EFI drivers required—built-in `A134C001` v5 engine (paired with the 3-site `PpmInitialize` safety patch to prevent locking power limits and multipliers) lets you directly adjust Core (IA), Ring/Cache (CLR), and Uncore (SA) negative voltage offsets (`5–110 mV`, `5 mV` steps) plus power limits and multipliers in BIOS, starting safely at `0 mV` by default; E5 v4 CPUs are also plug-and-play.
* **Stock Native ReBAR Out of the Box (No External Tool Needed)**: Keeps the stock native `PciBus` ReBAR engine, enables `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) and disables `CSM` by default, taking effect immediately after clearing CMOS—**no need to run `ReBarState.exe`**.
* **Hidden Menu Unlocks + Out-of-the-Box Stability Tuning**: Unlocks `超频设置` (`OverClocking Feature`), `页面策略` (`Page Policy`), `内存训练` (`Memory Training`), and `XE 倍频限制` (`XE Ratio Limit`) (as well as `内存时序与电压手动调节` / `Memory Timings & Voltage Override`), with default C-State tuning (Package C2 limit, C3/C6 disabled), PCIe ASPM/L1 power saving disabled, and MemTest disabled for faster boot—reducing idle freeze and GPU-drop risks under undervolting.
* **Companion Win11 Anti-BSOD Microcode Toggle**: Includes a Microsoft-signed microcode bypass script, fully compatible with Win11 24H2 / 25H2.

---

## ⚠️ Must-Read Before Flashing (3 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Model & Untested Notice**: This firmware is **⚠️ not yet hardware-tested** (all FV/FFS checksums, LZMA stream round-trips, bitmap font checks, 4-store default synchronization, byte-identical stock IFD/ME verification, and `audit-ffs` DXE audits have passed; real-hardware feedback is pending). Always keep a backup before your first flash and have a hardware SPI programmer ready.
> 2. **Pick the Right Variant Before Flashing (The script prompts you to choose)**:
>    * Choose **`[1]` Sweet-Spot Defaults Edition** (`K9D4ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock-Defaults Edition** (`K9D4ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! All modded features are included, except stock CSM-enabled defaults are preserved to **guarantee a safe POST without a black screen**; you can adjust settings in BIOS later as needed.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\K9D4\`), and preferentially run **`FLASH_WINDOWS_K9D4_BIOS_ONLY.bat`** to flash only the upper 8MB without touching stock IFD/ME—lowest risk with automatic read-back verification.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the folder to a **short ASCII-only path** (such as `C:\K9D4\`).
2. Right-click **`FLASH_WINDOWS_K9D4_BIOS_ONLY.bat`** → **Run as administrator**.
3. When prompted, enter **`1`** (Sweet-Spot edition) or **`2`** (Stock-Defaults edition), verify the motherboard info and enter **`Y`**; the script will first automatically back up your original BIOS to `BACKUP_BIOS_PRE_K9D4.BIN` (verifying `8,388,608` bytes), then flash the firmware (press **`Y`** when FPT prompts) and perform automatic read-back comparison verification.
   * For a full 16MB flash, use `FLASH_WINDOWS_K9D4_FULL.bat`; under DOS, boot into FreeDOS and run `X_K9D4.bat`.

### Step 2: Clear CMOS & Adjust Undervolting as Needed

1. After flashing and rebooting, **clear CMOS once** (or enter BIOS, press **`F3`** to load optimized defaults, then **`F4`** to save and reboot).
2. By default, voltage offsets start safely at **`0 mV`**. Enter **`Intel 平台设置 → 超频设置`** (`Intel Platform Setup → OverClocking Feature`) to tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Beginner Recommended | Plain-English Function |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for turbo unlock & voltage offsets |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or cap as needed | `0` automatically unlocks max all-core turbo; enter a manual multiplier cap to lower temps/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / **`[-]`** | Do not push too low with large RAM to avoid WHEA errors (`5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache & IMC stability under heavy large-RAM loads |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Probes `0x80000310` before running; safely skipped if fused/masked on retail steppings |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C2 状态` (`C2 state`) / `禁用` / `禁用` (default) | Prevents Vdroop freezes during sudden light-to-heavy load transitions under heavy undervolting |

> [!WARNING]
> **Read Before Undervolting: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (negative, preset by default in this firmware)!** Never change it to `[+]` (the engine safely skips positive offsets); `A134C001` v4 valid undervolt range is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Safe Bypass & Verify

1. In Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → Run as administrator, and press **`Y`** to enable the Microsoft-signed microcode bypass (**never directly delete `System32\mcupdate_GenuineIntel.dll`**, or Win11 24H2/25H2 will enter a Startup Repair BSOD loop).
2. This build includes native `PciBus` ReBAR—**no need to run `ReBarState.exe`**. After rebooting, confirm all-core turbo unlock, voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ & Rollback

**Q: Black screen on boot or no display on an older GPU after flashing?**  
A: The Sweet-Spot edition disables CSM by default (pure UEFI). If you are using an older GPU or mining card without UEFI GOP, flash **`[2]` Stock-Defaults Edition (`K9D4ZH_DEF_8M.bin`)** instead, or temporarily boot with a GOP-capable GPU to enable `CSM 兼容支持` (`CSM Support`) in BIOS.

**Q: GPU-Z still shows `Resizable BAR` as `Disabled` in Windows—how to troubleshoot?**  
A: Check in order:
1. Whether you cleared CMOS or pressed `F3` (load optimized defaults) + `F4` (save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are enabled and `CSM` is disabled in BIOS (this build does not need `ReBarState.exe`);
3. Whether the OS drive uses GPT partitioning + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
* **Restore pre-flash backup** (most recommended): In an ASCII-only directory, run `fptw64.exe -f BACKUP_BIOS_PRE_K9D4.BIN -bios` in an Administrator terminal.
* **Restore stock 16MB image**: Copy [`bak/X99K9D450.bin`](bak/X99K9D450.bin) to the current directory and run `fptw64.exe -f X99K9D450.bin` in an Administrator terminal.
* **Restore stock Win11 microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** to revert cleanly in one click.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Technical Details</summary>

Deeply customized from the MACHINIST `X99-K9 D4` stock image `X99K9D450.bin` (`$FID = X9XK9008`, SMBIOS `MACHINST / X99-K9 / V5.2 / MB-202505052025`, 2025-05-05) (all FV/FFS checksums, LZMA stream round-trips, zero-missing-glyph SimSun 16px bitmap font, 4-store default synchronization, `audit-ffs`, and byte-identical stock IFD/ME verification completed):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS)**
   * The first 8MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `K9D4ZH.ROM` and `K9D4ZH_DEF.ROM` is byte-for-byte identical to [`bak/X99K9D450.bin`](bak/X99K9D450.bin);
   * `AMITSE.efi` header/footer bars updated to `SnowMod-X99BIOS` (preserving `%04x` / `%x.%02x.%04x` format specifiers and recalculating PE CheckSum), while keeping the stock boot Splash Logo (`7BB28B99`);
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) updates Type 0 (`SnowMod-K9D4-10` / `12/08/2026`), Type 1, Type 2 Version (`V5.2 / SnowMod-V10`), and the first Type 11 OEM string at `ReadyToBoot`, **completely preserving the stock Type 2 motherboard manufacturer and product model**.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` modules, keeping the `x-UEFI-AMI` language package byte-identical; the right-hand help pane keeps `[Original English Name]` on the first line and appends `[本固件]` practical notes;
   * Built from scratch a **911-glyph** (103 half-width + 808 wide glyphs) `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified by `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank bitmaps, 0 terminology blacklist hits, and 100% format specifier match**.
3. **`A134C001` v5 Full Dynamic Turbo + IA/CLR/SA Independent Undervolting + 3-Site `PpmInitialize` Patch**
   * Injected `A134C001` v5 driver targeting this board's `IntelSetup` (total length **`0x17EC`** bytes: `OverClocking Feature = 0x163F`, `PL1/PL2 = 0x13D6/0x13DD`, `Core Max OC Ratio = 0x1661`, `Core Voltage Offset/Prefix = 0x1665/0x1667`, `CLR Max OC Ratio = 0x169C`, `CLR Voltage Offset/Prefix = 0x16A0/0x16A2`, `Uncore (SA) = 0x16A5/0x16A7`, `CLR Min Ratio = 0x17C8`), supporting full dynamic turbo unlock, IFR PL1/PL2 readback, and independent `[-]` undervolting for IA / CLR / SA (`5–110 mV`, `5 mV` steps)—all audited via `audit_dxe_driver.py audit-ffs`;
   * Applied the 3-site safety patch to **`PpmInitialize (3FFCAE95)`** and recalculated PE OptionalHeader `CheckSum`, preventing `ExitPmAuth` from locking power limits and PCU CSRs.
4. **Hidden Overclocking Menu Unlocks (Stock Already Exposed Memory Timings)**
   * Removed `SUPPRESS_IF` hiding conditions under Xeon E5 for `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`;
   * Stock `Memory Timings & Voltage Override (0x0081)` is already natively exposed on this board, so **no 15-byte `EFI_IFR_REF` was inserted**; `$SPF (FE612B72)` only synchronizes default values without pointer shifting.
5. **Precision Microcode Cleanup (Compatible with E5 v3 Turbo & Plug-and-Play E5 v4, Preserving `MPDT`)**
   * Stock base already omits `0x000306F2`; keeps `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, **E5 v4 `0x0406F1 rev 0x0B000038`**, and trailing `MPDT`, and **fixed a `0x110`-byte misalignment in the stock `FIT` Type 0x01 pointer offset**.
6. **Stock Native `PciBus` Resizable BAR Enabled Out of the Box (Path A)**
   * Stock `PciBus (3C1DE39F)` natively includes the PCIe ExtCap `0x15` engine (`cmp word ptr [rsp + 0x34], 0x15`), reading `Above 4G Decoding` and `Re-Size BAR Support` respectively;
   * All 4 default stores are synced to enable `Above 4G` + `Re-Size BAR` and disable `CSM` (including explicit `EFI_IFR_DEFAULT 0x5B` and `Storage/Video/Other PCI OpROM = UEFI`), requiring no `ReBarState.exe` after clearing CMOS.
7. **Full 4-Store Default Synchronization + `_DEF` Stock-Defaults Companion Edition**
   * Synchronized NVRAM `StdDefaults`, `9221315B`, `FE612B72 ($SPF)` (including `ndef > 0` trailing `DefaultId=0/1` entries), and `Setup/Platform IFR` (including explicit `EFI_IFR_DEFAULT 0x5B` for `CSM/Storage/Video`): `Above 4G Decoding = Enabled` (`0x0048=1`), `Re-Size BAR Support = Enabled` (`0x0049=1`), `CSM Support = Disabled` (`0x0075=0`), `Storage/Video/Other PCI OpROM = UEFI` (`0x007B/0x007C/0x007D=1`), `ACPI Sleep State = Suspend Disabled` (`0x002A=0`), `OverClocking Feature = Enabled` (`0x163F=1`), `Overclocking Lock = Disable` (inverted logic `RAW=1`, `0x13FD=1`), `CPU C State = Enable` (`0x0069=1`), `Package C State limit = C2` (`0x006C=1`), `CPU C3/C6 = Disable` (`0x006D/0x006E=0`), `PCH DMI ASPM = Disabled` (`0x01B5=0`), `PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`), `MemTest = Disable` (`0x11EF=0`), `Command Timing = Auto` (`0x1245=0`), `Bi-directional PROCHOT# = Bidirectional` (`0x13C8=2`), `IA/CLR/SA Offset Prefix = [-]`;
   * **`K9D4ZH_DEF_8M.bin` / `K9D4ZH_DEF.ROM`**: Preserves all modded features and the localized bitmap font intact, restoring only the 4 default stores above to stock factory defaults.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Juxieshi-X99-K9/
├─ K9D4ZH_8M.bin                       # 8MB BIOS region image (preferred, preserves stock IFD/ME)
├─ K9D4ZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (legacy GPU compatibility)
├─ K9D4ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ K9D4ZH_DEF.ROM                      # Stock-defaults 16MB full image (legacy GPU compatibility)
├─ FLASH_WINDOWS_K9D4_BIOS_ONLY.bat    # Windows preferred: elevation + backup + 8MB BIOS-only flash + read-back verify
├─ FLASH_WINDOWS_K9D4_FULL.bat         # Windows fallback: elevation + backup + full 16MB flash
├─ X_K9D4.bat / X_K9D4_NOBACKUP.bat   # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ bak/
   └─ X99K9D450.bin                 # Stock 16MB base image ($FID = X9XK9008)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`K9D4ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `3e2b4611b270486ad204ea775f8f4864` | `aaf58aad75c4c7fcf63e71eb3932824d70b2750efe16d564c02790475e0bf852` |
| **`K9D4ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (keeps stock defaults, legacy/non-GOP GPU compatible) | `043592fa01461ec4fd90bef6452dc659` | `066c127bdbc182bc942cbc904d08d694ec3e6fb6ad35e7c1014e72b71acfc833` |
| **`K9D4ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `10c03937c00d391cecbea234c0b1db46` | `9d31c947bdcf1f54a5abdccd91f00b0ea94d3f629aa86900f19072802c1cb692` |
| **`K9D4ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, keeps stock defaults, legacy GPU compatible) | `b4b35c408b8c57c291e9bc2f060cffbe` | `85375b9efef1156f3683d1a793dc5867cb090be5ebdbde993efba03f1efa0a71` |
| [`bak/X99K9D450.bin`](bak/X99K9D450.bin) | `16,777,216` | Stock 16MB base image (`X9XK9008`, 2025-05-05) | `d0002b68b7d0823fc06983bdde20fbb8` | `743e3b15a83282961127db3ad8aba03579d335095144e2f553e7221eace717d8` |

</details>
