# HUANANZHI X99-QD4 V1.0 (Custom BIOS)

> **Supported Motherboard**: HUANANZHI **X99-QD4 V1.0** (Single-Socket LGA2011-3, 16MB SPI Flash, `$FID = H81X9903`) ｜ **Verification Status**: ✅ Community-tested ([Issue #5](https://github.com/snow930/SnowMod-X99BIOS/issues/5): `E5-2660 v3` microcode `0x0`, full-load all-core `3.27 GHz`, GPU-Z native `Resizable BAR = Enabled`, `BAR1 = 8192 MB`)  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/X99-QD4-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the stock HUANANZHI **X99-QD4 V1.0** 16MB firmware [`bak/QD4V10.bin`](bak/QD4V10.bin) (2022-10-10), with stock IFD/ME, SMBIOS/DMI, and hardware drivers fully preserved. Built for **no-external-tool, out-of-the-box use**: once flashed, you can directly adjust independent undervolting and all-core turbo unlock in the BIOS Chinese–English reference & annotation menus, with native Resizable BAR support included.

---

## ✨ What You Get After Flashing

* **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items; includes a built-in `SimSun 16px` bitmap font with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR Undervolting**: No external EFI driver required — integrates the hardware-proven classic `A134C001` engine (paired with the untouched stock `PpmInitialize`) to adjust Core (IA) and Ring/Cache (CLR) negative voltage offsets and multipliers directly in BIOS, starting safely at `0 mV`; E5 v4 CPUs also work drop-in.
* **Built-In Native ReBAR (No Tool Needed)**: Transplanted homologous native `PciBus` bound to `大于 4G 地址解码` (`Above 4G Decoding`) — works out of the box after clearing CMOS, with **no need to run `ReBarState.exe`**.
* **Out-of-the-Box Stability Tuning**: Pre-tuned C-State defaults (C2 Package limit, C3/C6 disabled), PCIe ASPM/L1 power-saving disabled, and fast boot with MemTest disabled to reduce idle freezes and GPU drop-out risks when undervolting.
* **Win11 Anti-BSOD Microcode Toggle Included**: Includes a Microsoft-signed microcode bypass script, fully compatible with Win11 24H2 / 25H2.

---

## ⚠️ Must-Read Before Flashing (3 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Model & Testing Notes**: Strictly for **HUANANZHI X99-QD4 V1.0** (16MB SPI Flash) — NEVER cross-flash across models. Verified on real hardware by a community member (`E5-2660 v3` turbo unlock + native ReBAR both working normally); still keep a backup on your first flash.
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`QD4ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock-Defaults Variant** (`QD4ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features, only leaving stock CSM enabled by default so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Using `FLASH_WINDOWS_QD4_BIOS_ONLY.bat` is safest — it leaves your stock ME and LAN MAC untouched and automatically creates `BACKUP_BIOS_PRE_QD4.BIN` before flashing.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Flash (Windows)
1. Download and extract the flash kit to a **short ASCII-only path** (e.g., `D:\QD4\`, not on the Desktop or in folders with non-ASCII characters).
2. Right-click [`FLASH_WINDOWS_QD4_BIOS_ONLY.bat`](FLASH_WINDOWS_QD4_BIOS_ONLY.bat) → **Run as administrator**.
3. Follow the prompt and enter **`1`** (Sweet-Spot) or **`2`** (Stock-Defaults / Legacy-GPU-compatible), and press **`Y`** when FPT prompts for confirmation.
   > The script automatically backs up your current BIOS to `BACKUP_BIOS_PRE_QD4.BIN` and runs read-back verification. For a full 16MB flash, use `FLASH_WINDOWS_QD4_FULL.bat`; under DOS, use `X_QD4.bat`.

### Step 2: Clear CMOS & Tune Undervolting as Needed
1. After rebooting from the flash, enter BIOS and press **`F3`** (Load Optimized Defaults) followed by **`F4`** (Save & Reboot) (or power off and clear CMOS) so native ReBAR and the new defaults take effect.
2. By default, the OC master switch and native ReBAR are enabled and voltage offsets are `0 mV`. To lower temperatures or power draw, go to **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune per the table below:

| Setting (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Explanation |
| :--- | :--- | :--- |
| `超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Set to `Disabled` to skip all turbo unlock and undervolting in one click |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) | `0` automatically unlocks max all-core turbo; enter a manual cap to cool sustained full loads |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress-testing from `-50 mV` (`5 mV` steps, max `110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | With large RAM capacities, don't push too low to avoid WHEA errors |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` (leave default) | Classic stable `A134C001` tunes only IA and CLR rails; leave at `0` |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **The offset prefix MUST be `[-]` (negative undervolt)!** Setting `[+]` positive values has no effect (the engine only processes negative offsets; positive values are ignored).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Toggle (Required Only for E5 v3 Turbo Unlock)
1. Once in Windows, right-click [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) → **Run as administrator**, and press **`Y`** to enable the Microsoft-signed microcode bypass (to restore the official microcode later, run it again and press **`R`**).
   > **NEVER manually delete** `System32\mcupdate_GenuineIntel.dll` — Win11 24H2/25H2 will enter an automatic repair BSOD loop!
2. **Reboot your PC** and open **GPU-Z / CPU-Z / HWiNFO** to verify all-core turbo, IA/CLR undervolting, and Resizable BAR are active (**no need to run `ReBarState.exe`**).

---

## ❓ FAQ & Rollback

* **Q: What if I get a black screen or cannot boot into OS after flashing?**
  * Usually this is because an older GPU/mining card does not support CSM disabled, or the OS disk uses Legacy MBR boot. Power off and clear CMOS first; if it stays black, swap in a UEFI-capable GPU to boot and either flash the **`_DEF` Stock-Defaults variant** or re-enable `CSM 支持` (`CSM Support`) in BIOS.
* **Q: Why is there no separate ReBAR toggle under "Above 4G Decoding" in BIOS?**
  * **This is by design**. This board's native `PciBus` binds ReBAR directly to `大于 4G 地址解码 (Above 4G Decoding)` (enabled by default), so no separate sub-toggle is required.
* **Q: What if GPU-Z shows Resizable BAR as Disabled?**
  * Click the `Resizable BAR` button in GPU-Z to see which item says `No`. Common causes: ① the GPU itself does not support it (e.g., RTX 20-series or older NVIDIA cards, mining cards); ② CSM was manually enabled; ③ the OS uses MBR instead of pure GPT UEFI boot.
* **Q: How do I roll back to my pre-flash BIOS or the official stock BIOS?**
  * **Method 1 (Recommended — restore your pre-flash state)**: Open an elevated command prompt in the flash directory and run `fptw64.exe -f BACKUP_BIOS_PRE_QD4.BIN -bios` (the 8MB backup auto-created before flashing, or use `BACKUP_INITIAL_BIOS_8M.BIN`).
  * **Method 2 (Restore stock HUANANZHI factory BIOS)**: Place the archived stock image [`QD4V10.bin`](bak/QD4V10.bin) in the flash directory and run `fptw64.exe -f QD4V10.bin` as Administrator for a full-chip restore.
  * **Restore official Win11 microcode**: Run `WIN11_MCUPDATE_TOGGLE.bat` again and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details (SnowMod-QD4-12 / Native PciBus / Defaults Sync)</summary>

1. **Stock Base Fully Preserved (IFD / ME / SMBIOS / Hardware Drivers)**
   * Source: Official `X99-QD4V1.022-10-10.rar` → <https://www.huananzhi.com/attach/Drive/X99-QDDrive/X99-QD4V1.022-10-10.rar> (`$FID = H81X9903`, BIOS version `5.11` / date `2022-10-10`).
   * The first 8 MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `QD4ZH.ROM` is byte-for-byte identical to [`bak/QD4V10.bin`](bak/QD4V10.bin);
   * Fully preserves stock `DAF4BF89` SMBIOS static table Type 0 (`American Megatrends Inc.` / `5.11` / `10/10/2022`) and Type 2 vendor/model (`HUANANZHI / X99-QD4`); `SnowModBrandDxe` only updates BIOS Brand/Version (`SnowMod-X99BIOS (AMI)` / `SnowMod-QD4-12` / `12/07/2026`), Type 1 Product Name (`X99-QD4 (SnowMod-X99BIOS)`), Type 2 Version (`V1.0 / SnowMod-12`), and the first Type 11 OEM string at `ReadyToBoot`.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   * Concise Chinese in the left pane, `[Original English]` pinned on the first line of the right-pane help; localized `Setup` (547 labels / 127 help), `Platform` (4310 labels / 862 help), and `AMITSE` (152 strings);
   * Injected a **918-glyph** (103 narrow + 815 wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, 0 glossary blacklist hits, and 100% format-specifier parity**.
3. **Classic `A134C001` Fully Dynamic Turbo Unlock + Independent IA/CLR Undervolt + Untouched Stock `PpmInitialize`**
   * Injected the hardware-proven classic `A134C001` driver for this board's `IntelSetup` (total size **`0x17CB`**) (dynamic all-core turbo unlock and 2-rail IA / CLR `[-]` independent undervolting);
   * **Preserves untouched stock `PpmInitialize (3FFCAE95)`**: [Issue #5](https://github.com/snow930/SnowMod-X99BIOS/issues/5) hardware troubleshooting confirmed that patches skipping `PpmInitialize` RAPL flow trigger a `12x (1.2 GHz)` clock lock on `X99-QD4`, so `SnowMod-QD4-12` release restores the stock `PpmInitialize` + classic `A134C001` pairing (verified on `E5-2660 v3` at full all-core `3.27 GHz`).
4. **Hidden OC Menu Unlock (Memory Timings Already Stock-Exposed)**
   * Removed hiding restrictions on `OverClocking Feature (0x03F0)` (`EqIdVal(0x13D7,0x00)` → `0xFF`), `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)` (`SUPPRESS TRUE → FALSE`);
   * Stock `Memory Timings & Voltage Override (0x0081)` is already natively reachable on this board, so **no 15-byte `EFI_IFR_REF` was inserted** and `$SPF (FE612B72)` only syncs 15 default items without pointer shifting.
5. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In, Preserves `MPDT`)**
   * Removed `0x000306F2 rev 0x0000003D`, keeping `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B000038`** (2019-06-18);
   * Microcode region compacted forward (`0xFF` after `0x17C00`), `MPDT` preserved in place, and `FIT` updated to `0xFFE7BBA0 / 0xFFE843A0 / 0xFFE8BFA0` + 1 empty slot (all `0xFF`); stock `FIT[0]` `C_V=0` convention left unchanged.
6. **Native `PciBus` Resizable BAR Enabled Out of the Box (Path B: Homologous Port)**
   * Disassembly confirmed this board's stock `PciBus (3C1DE39F)` is **byte-for-byte identical** to HUANANZHI `TF V3.0` / `PF7` and **contains no PCIe ExtCap `0x15` branch (i.e., no native ReBAR)**, so the proven homologous native `PciBus` from `TF V3R` was transplanted (replacing external `ReBarDxe`);
   * The transplanted module directly reads this board's `Setup (0x53)` and `IntelSetup (0x17CB)`, **binding the ReBAR policy byte to `Above 4G Decoding = 0x1E`**: `Setup`/`Platform` IFR variable mappings match `TF V3.0` 1-to-1 (`Setup 70/70`, `Platform 4742/4742`, 0 differences).
7. **Full 4-Store Default Sync**
   * `FV_NVRAM StdDefaults` + `9221315B` template + `$SPF` + `Setup/Platform IFR` synced to sweet-spot defaults: `OverClocking Feature = Enabled`, `Overclocking Lock = Disabled` (inverted logic `RAW=1`), `Above 4G = Enabled`, `CSM = Disabled`, `ACPI Sleep State = Suspend Disabled`, `CPU C State = Enabled`, `Package C State limit = C2`, `CPU C3/C6 = Disabled`, `PCH DMI ASPM = Disabled`, `PCIe Root Port 1~8 L1 Substates = Disabled`, `MemTest = Disabled`, `Command Timing = Auto`, `Bi-directional PROCHOT# = Enabled`.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
Huananzhi-X99-QD4/
├─ QD4ZH_8M.bin                        # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ QD4ZH_DEF_8M.bin                    # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ QD4ZH.ROM                           # 16MB full image (stock IFD/ME + modded BIOS region)
├─ QD4ZH_DEF.ROM                       # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ FLASH_WINDOWS_QD4_BIOS_ONLY.bat     # Windows primary: UAC elevation + backup + 8MB BIOS-only flash + read-back verify
├─ FLASH_WINDOWS_QD4_FULL.bat          # Windows alternative: UAC elevation + backup + full 16MB flash
├─ X_QD4.bat / X_QD4_NOBACKUP.bat      # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # Chinese documentation
└─ bak/
   └─ QD4V10.bin                       # Stock 16MB base image ($FID = H81X9903)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`QD4ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `e86d1a71b0b808d6f66d9005311047be` | `cce6d88860c37c69b8098af930e65a6861530e76451088e05219a0540f7d0885` |
| **`QD4ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `840e1c8dd7a53095208f22bc33761157` | `4be8cb7e2c45ecc6f79a77a1dded70aa46421045752855f57c971efbd7c62a78` |
| **`QD4ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `89cf95d820e52d38cdfa4d41264d5883` | `268177d7527a260bfc42679e12a50027eb18cdb973e36505cb4f296ac648782a` |
| **`QD4ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `f32b8d2c06ad2b955b113ec844f1efc2` | `f70f57f51b51c45b2e2b1cb72e4fb9c523aa60a588386730bfab1c899afad54a` |
| [`bak/QD4V10.bin`](bak/QD4V10.bin) | `16,777,216` | Stock 16MB base image (`H81X9903`, 2022-10-10) | `1b8da14b7968af4f76f35c1204ccd7e5` | `67fb351308197c5a4fa4dd9343b0470ed99a682e7e6e4f18ee060337ea2447c0` |

</details>
