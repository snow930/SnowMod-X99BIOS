# Angxun X99-P8D3 V2.2 (Custom BIOS)

> **Supported Board**: Angxun X99-P8D3 V2.2 (Single-Socket LGA2011-3, 16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Not yet hardware-tested  
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/X99-P8D3-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from Angxun's **X99-P8D3 V2.2** factory 16 MB firmware [`bak/XP8D3005.bin`](bak/XP8D3005.bin) (`12/30/2025`), completely preserving factory IFD/ME, Type 2 board identifiers, and hardware drivers, and providing Chinese–English reference & annotation menus, E5 v3 full-dynamic turbo unlock, 3-rail independent undervolting, PCU CSR RAPL sync, and native ReBAR.

---

## ✨ What Does This Flash Bring?

- **Player-Focused Chinese–English Reference & Annotation UI**: Concise professional Chinese in the left pane; the right pane pins `[Original English Name]` on the top line, with practical `[本固件]` ("This Firmware") notes on key items. Embeds a `919`-glyph `SimSun 16px` bitmap font, verified with 0 missing glyphs, 0 blank bitmaps, and 0 terminology blacklist hits.
- **E5 v3 All-Core Turbo Unlock + IA/CLR/SA 3-Rail Undervolt + Power-Limit Decoupling**: Built-in `A134C001` v5 full-dynamic engine supporting 3-rail `5–110 mV` independent negative offsets on Core (IA), Ring/Cache (CLR), and System Agent (SA), plus PCU CSR sync and `PpmInitialize` decoupling (default fallback `205W/230W`, ceiling `300W/350W`); automatically keeps voltage tuning while skipping multiplier unlock on E5 v4 CPUs.
- **Factory Native Resizable BAR**: Stock `PciBus` already supports ReBAR natively and has been relocated/adapted; `Above 4G` and `Re-Size BAR Support` are enabled and `CSM` is disabled by default — no need to run `ReBarState.exe` or `ReBarDxe`.
- **Out-of-the-Box Stability Tuning**: Master OC switch enabled and voltage offsets set to `0 mV` by default for zero-risk startup; Package C-State limited to `C2` with `C3/C6` disabled to prevent low-load droop freezes; hidden OC menus unlocked (memory timings already open in stock). Includes a Stock-Defaults edition image for legacy GPUs without GOP.
- **Win11 24H2/25H2 Microcode Safe Bypass**: Bundled with `WIN11_MCUPDATE_TOGGLE.bat`, using a Microsoft WHQL-signed placeholder replacement to avoid Automatic Repair boot loops caused by deleting system files directly.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Testing Status**: Confirm your board is **Angxun ANGXUN X99-P8D3 V2.2 (Single-Socket LGA2011-3, 16 MB SPI Flash)** before flashing. All container checks, bitmap checks, and disassembly audits have passed, but **it has not yet been tested on real hardware** — always back up your current BIOS before proceeding.
> 2. **Choose `[1]` or `[2]` Based on Your GPU**: The flash script prompts for one of two editions — for mainstream UEFI GOP-capable GPUs + GPT OS drives, select **`[1]` Sweet-Spot Default Edition** (`P8D3ZH_8M.bin`, CSM disabled, native ReBAR enabled out of the box); if you use a legacy GPU, mining card, non-GOP GPU, or are unsure about compatibility, select **`[2]` Stock-Defaults Edition** (`P8D3ZH_DEF_8M.bin`, keeps all modded features while keeping CSM enabled at factory defaults for safe display output).
> 3. **Prefer Flashing Only the 8 MB BIOS Region**: Preferentially run **`FLASH_WINDOWS_P8D3_BIOS_ONLY.bat`** (automatic hardware pre-check, backs up original BIOS to `BACKUP_BIOS_PRE_P8D3.BIN`, and runs `fc /b` read-back verification after writing), leaving factory IFD/ME and NIC MAC untouched for lower risk.

---

## 🚀 3-Step Flashing & Setup

### Step 1: One-Click Flash (Windows)

1. Place the extracted `Angxun-X99-P8D3` folder in a **short ASCII-only path** (e.g., `D:\P8D3\`).
2. Right-click **`FLASH_WINDOWS_P8D3_BIOS_ONLY.bat`** → **Run as administrator** (the script automatically backs up `BACKUP_BIOS_PRE_P8D3.BIN`).
3. Enter **`1`** (Sweet-Spot edition `P8D3ZH_8M.bin`) or **`2`** (Stock-Defaults edition `P8D3ZH_DEF_8M.bin`) when prompted, press **`Y`** when FPT asks for confirmation, and wait for flashing and `fc /b` read-back verification to complete.

> **Alternative Methods**: To flash the full 16 MB image, run **`FLASH_WINDOWS_P8D3_FULL.bat`** to flash `P8D3ZH.ROM`; in DOS, copy the files to the root of a FreeDOS USB drive, run **`X_P8D3.bat`**, and press `Y`.

### Step 2: Clear CMOS & Tune Undervolt as Needed

1. After flashing, reboot and clear CMOS once — or enter BIOS, press **`F3`** to load Optimized Defaults, and press **`F4`** to save and reboot.
2. At this point, master OC switch, native Resizable BAR (`Above 4G`), pure UEFI, and `C2` package limit are already active, starting safely at `0 mV` default voltage offset.
3. Enter **`Intel 平台设置 → 超频设置` (`Intel Platform Setup → OverClocking Feature`)** to adjust undervolting and multipliers as needed:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended | Description |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo and undervolting |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto max) or manual cap | `0` automatically unlocks max all-core turbo; set a manual cap to lower sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress testing from `-50 mV` (`5–110 mV` range, `5 mV` steps) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins improves cache and IMC stability under heavy high-capacity RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / **`[-]`** | Avoid undervolting cache too deeply to prevent WHEA errors (`5–110 mV` range, `5 mV` steps) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore Voltage Offset`) | `0` ~ `30` / **`[-]`** | Probes `0x80000310` before running; automatically and safely skips if Domain 3 is masked on retail stepping |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2 state` / `Disable` / `Disable`, default) | Prevents voltage-droop freezes during rapid light/heavy load transitions under heavy undervolting |

> [!WARNING]
> **When adjusting voltages, `偏移符号` (`Offset Prefix`) MUST be set to `[-]`!** Entering `[+]` does nothing (the driver only handles negative offsets; positive offsets are ignored).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Toggle (E5 v3 Turbo Unlock Only)

> If you are using an **E5 v4 processor**, you do not need the microcode bypass script and can skip directly to verifying in Windows.

1. In Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → **Run as administrator**, and press **`Y`** to enable the Microsoft-signed microcode bypass (**NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**).
2. Reboot and open **HWiNFO / CPU-Z / GPU-Z** to verify all-core turbo, 3-rail negative offsets, and Resizable BAR are active (no need to run `ReBarState.exe`).

---

## ❓ FAQ & Rollback

- **Q: Black screen, cannot boot into Windows, or stuck booting back into BIOS after flashing?**
  - Power off, disconnect power, and clear CMOS once.
  - If an older GPU / mining card / non-GOP GPU gives a black screen with CSM disabled, re-flash and select **`[2]` Stock-Defaults Edition** (`P8D3ZH_DEF_8M.bin`), which keeps CSM enabled by default for safe display output.
  - If it loops back into BIOS instead of booting Windows, your OS drive is likely **MBR-partitioned** while the Sweet-Spot edition disables CSM by default: temporarily re-enable CSM in BIOS, or losslessly convert the OS drive to GPT.
- **Q: GPU-Z still shows Resizable BAR as `Disabled` in Windows?**
  - Confirm your GPU and driver support ReBAR (e.g., RTX 30/40, RX 6000/7000, Intel Arc, etc.) and that Windows boots in pure UEFI mode (`CSM` disabled, GPT OS drive).
  - Verify `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are both `启用` (`Enabled`) in BIOS. This build uses native ReBAR — do not run `ReBarState.exe`.
- **Q: How do I roll back to my pre-flash backup or the official factory BIOS?**
  - **Restore pre-flash backup (recommended)**: Open an Administrator Command Prompt in the kit directory and flash the auto-generated backup: `fptw64.exe -f BACKUP_BIOS_PRE_P8D3.BIN -bios`.
  - **Restore official factory BIOS**: Copy [`bak/XP8D3005.bin`](bak/XP8D3005.bin) to the kit root directory and run `fptw64.exe -f XP8D3005.bin`.
  - **Restore stock Win11 Intel microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** again and press **`R`** for one-click lossless restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Details</summary>

Deeply customized from Angxun's **X99-P8D3 V2.2** factory 16 MB firmware [`bak/XP8D3005.bin`](bak/XP8D3005.bin) (`$FID = XP8D3005`, BIOS version `5.11` / date `12/30/2025`, SMBIOS Type 2 preserves factory `INTEL / X99-P8D3`), with all FV/FFS checksums, LZMA round-trips, SimSun 16px zero-missing-glyph bitmap font, 4-store default sync, byte-for-byte factory IFD/ME verification, and `capstone` disassembly audit completed.

1. **Full Preservation of Factory Base (IFD / ME / SMBIOS / Hardware Drivers)**:
   - The first 8 MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `P8D3ZH.ROM` is byte-for-byte identical to [`bak/XP8D3005.bin`](bak/XP8D3005.bin);
   - Preserves factory `DAF4BF89` SMBIOS Type 2 manufacturer/product (`INTEL / X99-P8D3`); `SnowModBrandDxe` only updates BIOS Brand/Version (`SnowMod-XP8D3-005`) and Type 2 Version at `ReadyToBoot`.
2. **Chinese–English Reference & Annotation UI + SimSun 16px Bitmap Font**:
   - Fully localized core interactive menus of `AMITSE`, `Setup`, and `Platform`, injecting a **919-glyph** (`103` narrow + `816` wide glyphs) `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank bitmaps, and 0 terminology blacklist hits**.
3. **`A134C001` v5 Full-Dynamic Turbo Unlock + 3-Rail Undervolt + PCU CSR RAPL Sync + `PpmInitialize` Decoupling**:
   - Injected `A134C001` v5 (`DEPEX = VariableWriteArch AND CpuCsrAccess`) matching this board's `IntelSetup` layout (total size **`0x17CB`**, `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F`);
   - Supports 3-rail independent `[-]` negative voltage offsets (`5–110 mV`, `5 mV` steps; `+` positive offsets blocked; with `RUN_BUSY` polling and `DL == 0` check) on IA (`0x80000011`), CLR (`0x80000211`), and SA (`0x80000310` probe followed by `0x80000311`);
   - `MSR 0x610` uses `IFR user-priority + 205W/230W fallback + 300W/350W clamp` (never setting `bit 63` Lock) and syncs RMW writes to Uncore PCU CSR **`0x0A0040E8 / 0x0A0040EC`** (never setting `bit 31` Lock), paired with 3-site byte patches in `PpmInitialize (3FFCAE95)` to eliminate `MSR 0xCE[29]` overwrites and unconditional `0x0A0040EC[31]` lock at `ExitPmAuth` (note: CPUs with `MSR 0xCE[29] == 0` such as retail `E5-2696 v3` remain constrained by the chip's internal 145W fused sustained power ceiling).
4. **Hidden Overclocking Menu Unlocks (Memory Timings Already Open in Stock)**:
   - Removed hidden restrictions on `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`; `Memory Timings & Voltage Override (0x0081)` is already directly open in stock and remains natively accessible (`$SPF` only syncs 16 default items without pointer shifting).
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible, `MPDT` Preserved)**:
   - Removed `0x000306F2` from the `17088572` microcode region, preserving `0x000306F1`, `0x000406F0`, and **Broadwell-EP E5 v4 `0x000406F1 rev 0x0B000038`** (`2019-06-18`), while maintaining `FIT` and `MPDT`.
6. **Factory Native `PciBus` Resizable BAR Out-of-the-Box (Path A)**:
   - Stock `PciBus (3C1DE39F)` already natively supports PCIe ExtCap `0x15` and is relocated to this board's `Setup (0x7E)` / `IntelSetup (0x17CB)` with no porting or `ReBarDxe` needed; 4-store defaults enable `Above 4G` / `Re-Size BAR Support` and disable `CSM`.
7. **4-Store Default Synchronization**:
   - Default config: `OverClocking Feature = Enabled`, `Overclocking Lock = Disabled`, `Above 4G = Enabled`, `Re-Size BAR = Enabled`, `CSM = Disabled`, `S3 = Disabled`, `CPU C State = Enabled`, `Package C State limit = C2`, `CPU C3/C6 = Disabled`, `Bi-directional PROCHOT# = Enabled`, `MemTest = Disabled`.
8. **Stock-Defaults Edition (`P8D3ZH_DEF_8M.bin` / `P8D3ZH_DEF.ROM`)**:
   - Preserves all modded features (Chinese–English reference & annotation UI + SimSun 16px font, `A134C001`/3-rail undervolt, microcode cleanup, native ReBAR, hidden menu unlocks, and branding) while **restoring all 4 default stores to factory defaults** (CSM enabled, Above 4G/ReBAR disabled, etc.) for out-of-the-box compatibility with **legacy / non-GOP GPUs that fail to display when CSM is off**.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

> **`bak/` Folder Note**: [`bak/XP8D3005.bin`](bak/XP8D3005.bin) in this directory is the exact factory 16 MB BIOS image used as the base for this mod, kept for first-8 MB IFD/ME consistency comparison and factory rollback.

```text
Angxun-X99-P8D3/
├─ P8D3ZH_8M.bin                        # 8MB BIOS region image (recommended, preserves factory IFD/ME)
├─ P8D3ZH_DEF_8M.bin                    # Stock-defaults 8MB BIOS region (stock defaults, legacy GPU compatible)
├─ P8D3ZH.ROM                           # 16MB full image (factory IFD/ME + modded BIOS region)
├─ P8D3ZH_DEF.ROM                       # Stock-defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_P8D3_BIOS_ONLY.bat     # Windows preferred: elevate + backup + 8MB BIOS-only flash + verify
├─ FLASH_WINDOWS_P8D3_FULL.bat          # Windows fallback: elevate + backup + full 16MB flash
├─ X_P8D3.bat / X_P8D3_NOBACKUP.bat     # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ bak/
   └─ XP8D3005.bin                      # Factory 16MB base dump
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`P8D3ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `b31b7905ea000e93b520ce1509aa1717` | `4cc66af2706643eb69ee175bedc91b23b2bf2eacb67f4244970c9730ff144b65` |
| **`P8D3ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (factory defaults, legacy/non-GOP GPU compatible) | `3b7336872060243762679cf76a38b25c` | `16fe6a057008561e0268fa030fae6c0ea854721d2b024bc6c953b443a64d04ff` |
| **`P8D3ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to factory) | `b9cb2a9ddb723905f5830c79639d55e1` | `934398c936f5760fc100f92537fdb7e56d83ab83f5e73b4098c270a4683f29c6` |
| **`P8D3ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB factory IFD/ME, stock defaults, legacy GPU compatible) | `f7c1868d3383726f82da191f7b15dc51` | `aace6bd403a526266fb8d1d161cefa23c7d4c59b36fe21c5e91a7399deba8659` |
| [`bak/XP8D3005.bin`](bak/XP8D3005.bin) | `16,777,216` | Factory 16MB base dump | `f666507631f119714137c350bc4424aa` | `7c9a455b1d6bfa08dc1916165cc41c512c2bf8dc9ad144f584f3bdf751fe978f` |

</details>
