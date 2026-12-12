# HUANANZHI X99-BD3 V1.35 (Custom BIOS)

> **Supported Motherboard**: HUANANZHI X99-BD3 V1.35 (Single-Socket LGA2011-3, 16 MB SPI Flash)  
> **Verification Status**: ⚠️ Untested on real hardware  
> **Quick Entry**: [📦 Download Release Flash Kit (X99-BD3-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/X99-BD3-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the stock HUANANZHI **X99-BD3 V1.35** 16 MB firmware [`bak/X9BD3011.bin`](bak/X9BD3011.bin) (`$FID = X9BD3011`, 2023-11-18). Integrates **SnowMod v5** dynamic E5 v3 all-core turbo unlock and 3-rail IA/CLR/SA undervolting, power-limit PCU CSR synchronization, hidden overclocking menu unlocks, stock native Resizable BAR enabled out of the box, and Chinese–English reference & annotation menus.

---

## ✨ What You Get After Flashing

- **E5 v3 Dynamic All-Core Turbo Unlock + E5 v4 Drop-In Support**: Precisely cleans `0x306F2` microcode while retaining E5 v4 microcode and `MPDT`, supports manual multiplier capping in the BIOS menu, dynamically raises power limits while removing `PpmInitialize` overwrite locks, and automatically skips turbo-multiplier unlocking on E5 v4 CPUs.
- **3-Rail Independent Undervolting (SnowMod v5)**: Supports independent negative voltage offsets for Core (IA), Ring/Cache (CLR), and Uncore/System Agent (SA) (`5–110 mV`, `5 mV` steps), starting safely at `0 mV` by default with **`偏移符号` (`Offset Prefix`) pre-set to `[-]`**; also unlocks hidden OC menus (memory timings are already stock-exposed).
- **Stock Native Resizable BAR Out of the Box (No Tool Needed)**: Keeps the stock native `PciBus` ReBAR engine with `Above 4G` and `Re-Size BAR` enabled and CSM disabled by default — works right after clearing CMOS with **no need to run `ReBarState.exe`**.
- **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items; includes a built-in `SimSun 16px` bitmap font with 0 missing glyphs and preserves stock SMBIOS board identification.
- **Win11 Microcode Safe Bypass**: Bundles `WIN11_MCUPDATE_TOGGLE.bat`, using a Microsoft-signed placeholder replacement to avoid the Win11 24H2/25H2 microcode-deletion BSOD repair loop.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Untested Notice**: Strictly for **HUANANZHI X99-BD3 V1.35** (Single-Socket LGA2011-3, 16 MB SPI Flash). Currently **⚠️ Untested on real hardware**; although all low-level checksums and disassembly audits have passed, verify your exact board model and keep a stock backup.
> 2. **Choose Carefully Between `[1]` Sweet-Spot Default and `[2]` Stock-Defaults (`_DEF`) When Flashing**:
>    - **`[1]` Sweet-Spot Default** (`BD3ZH_8M.bin` / `BD3ZH.ROM`, best for most users): Enables the OC master switch, C2 Package limit (C3/C6 disabled), pure UEFI (CSM off), and native ReBAR by default — ideal for mainstream GPUs with UEFI GOP support from the last decade.
>    - **`[2]` Stock-Defaults Variant** (`BD3ZH_DEF_8M.bin` / `BD3ZH_DEF.ROM`, for legacy/non-GOP display cards): Retains 100% of modded features while restoring stock default settings (**CSM enabled, Above 4G/ReBAR disabled by default**), preventing black screens on older GPUs.
> 3. **Strongly Prefer Flashing Only the 8MB BIOS Region**: Use [`FLASH_WINDOWS_BD3_BIOS_ONLY.bat`](FLASH_WINDOWS_BD3_BIOS_ONLY.bat) first (flashes only the latter 8MB BIOS region, leaving stock IFD/ME untouched, with hardware pre-check, automatic backup, and `fc /b` read-back verification) — safest and easiest to roll back; only use [`FLASH_WINDOWS_BD3_FULL.bat`](FLASH_WINDOWS_BD3_FULL.bat) if you specifically need a full 16MB write.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Back Up & Flash Firmware

1. **Windows Method (8MB BIOS-only recommended)**: Place `Huananzhi-X99-BD3` in a **short ASCII-only path** (e.g., `D:\BD3\`), right-click [`FLASH_WINDOWS_BD3_BIOS_ONLY.bat`](FLASH_WINDOWS_BD3_BIOS_ONLY.bat) → **Run as administrator**, choose `[1]` (Sweet-Spot Default) or `[2]` (Stock-Defaults), and press `Y` when FPT asks for confirmation.
   - The script automatically backs up the current 8MB BIOS as `BACKUP_BIOS_PRE_BD3.BIN`, flashes `BD3ZH_8M.bin` (or `_DEF_8M.bin`), and runs `fc /b` read-back verification.
   - If a full 16MB flash is needed, run [`FLASH_WINDOWS_BD3_FULL.bat`](FLASH_WINDOWS_BD3_FULL.bat) (flashes `BD3ZH.ROM`); under DOS, boot into FreeDOS and run `X_BD3.bat`, pressing `Y`.

### Step 2: Clear CMOS & Tune Parameters as Needed

1. After flashing completes, reboot and clear CMOS, or enter BIOS and press **`F3`** (Load Optimized Defaults) followed by **`F4`** (Save & Reboot).
2. The OC master switch, native Resizable BAR (`Above 4G` + `Re-Size BAR`), pure UEFI, and C2 Package limit are now active by default, starting safely at `0 mV` offset. To undervolt, reduce heat, or cap clocks, go to **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and refer to the table below:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Setting | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Master switch for dynamic turbo unlock and voltage tuning |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a manual cap to lower sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / `[-]` | Start stress-testing from `-50 mV` (`5 mV` steps) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / `[-]` | Avoids WHEA errors from overly aggressive cache undervolting (`5 mV` steps) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Probes `0x80000310` first; safely skipped automatically if retail stepping fuses off Domain 3 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **Verify the sign before adjusting voltage: `偏移符号` (`Offset Prefix`) MUST be `[-]` (negative undervolt)!**  
> This SnowMod v5 build supports `5–110 mV` (`5 mV` steps) and forbids `[+]` positive overvoltage; if `偏移符号` is set to `[+]`, it will be skipped and have no effect.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Safe Bypass

1. Once in Windows, right-click [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) → **Run as administrator**, and press `Y` to enable the Microsoft-signed microcode bypass (**NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**, or Win11 24H2/25H2 will enter an automatic repair BSOD loop).
2. This build uses native `PciBus` Resizable BAR, so **no need to run `ReBarState.exe`** — simply reboot and verify in GPU-Z and HWiNFO.

---

## ❓ FAQ & Rollback

**Q: What if I get a black screen, cannot enter BIOS, or get no display on an older GPU after flashing?**  
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy display card without UEFI GOP support, select `[2]` Stock-Defaults (`BD3ZH_DEF_8M.bin`) in the flash script, or swap in a UEFI-capable GPU to enter BIOS and enable CSM.

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether both `Above 4G` and `Re-Size BAR` are enabled and `CSM` is disabled in BIOS (no need to run `ReBarState.exe` on this build);
3. Whether your OS disk is GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash BIOS or the stock factory image?**  
A:
- **Roll back to pre-flash BIOS**: Open an elevated terminal in the kit directory and run the following command to flash back the auto-generated 8MB backup:
  ```bat
  fptw64.exe -f BACKUP_BIOS_PRE_BD3.BIN -bios
  ```
- **Roll back to stock factory image**: Copy [`bak/X9BD3011.bin`](bak/X9BD3011.bin) to the current directory and run:
  ```bat
  fptw64.exe -f X9BD3011.bin
  ```
- **Restore original Windows microcode**: Run [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) and press `R` to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized based on the stock HUANANZHI **X99-BD3 V1.35** 16 MB firmware [`bak/X9BD3011.bin`](bak/X9BD3011.bin) (`$FID = X9BD3011`, BIOS version `5.11` / date `11/18/2023`, SMBIOS Type 2 keeps stock `HUANANZHI / X99-BD3`) (verified for all FV/FFS checksums, LZMA round-trips, SimSun 16px zero-missing-glyph font, 4-store default sync, byte-for-byte stock IFD/ME parity, and `capstone` disassembly audit):

1. **Stock Base Fully Preserved (IFD / ME / SMBIOS / Hardware Drivers)**
   - The first 8 MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `BD3ZH.ROM` is byte-for-byte identical to [`bak/X9BD3011.bin`](bak/X9BD3011.bin);
   - Fully preserves stock `DAF4BF89` SMBIOS Type 2 manufacturer/model (`HUANANZHI / X99-BD3`); `SnowModBrandDxe` only updates BIOS Brand/Version (`SnowMod-X99BD3-135`) and Type 2 Version (`V1.35 / SnowMod-135`) at `ReadyToBoot`.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   - Fully localized core interactive menus in `AMITSE`, `Setup`, and `Platform`, injecting a **915-glyph** (103 narrow + 812 wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, and 0 glossary blacklist hits**.
3. **`A134C001` v5 Fully Dynamic Turbo Unlock + 3-Rail Undervolt + PCU CSR RAPL Sync + `PpmInitialize` Decoupling**
   - Injected `A134C001` v5 (`DEPEX = VariableWriteArch AND CpuCsrAccess`) for this board's `IntelSetup` (total size **`0x17CB`**, `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F`);
   - Supports independent `[-]` undervolting across IA (`0x80000011`), CLR (`0x80000211`), and SA (`0x80000310` probe before writing `0x80000311`) (`5–110 mV`, `5 mV` steps, `+` positive voltage disallowed);
   - `MSR 0x610` uses `IFR user priority + 205W/230W fallback + 300W/350W clamp` (without setting `bit 63` Lock), synchronized via RMW to PCU CSR **`0x0A0040E8 / 0x0A0040EC`** (without setting `bit 31` Lock), while patching `PpmInitialize (3FFCAE95)` at 3 sites to stop `MSR 0xCE[29]` overwrites and `ExitPmAuth` lockouts (retail chips with `MSR 0xCE[29] == 0` such as `E5-2696 v3` remain constrained by their 145W fused long-term TDP ceiling).
4. **Hidden OC Menu Unlock (Memory Timings Already Stock-Exposed)**
   - Removed hiding restrictions on `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`; stock `Memory Timings & Voltage Override (0x0081)` is already accessible, so it stays natively reachable (`$SPF` only syncs 18 default items with no pointer shifting needed).
5. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In, Preserves `MPDT`)**
   - Removed `0x000306F2`, retaining `0x000306F1 (0x80000013)`, `0x000406F0 (0x00000014)`, and **E5 v4 `0x000406F1 rev 0x0B000038`** (2019-06-18), with `FIT` and `MPDT` maintained in sync.
6. **Stock Native `PciBus` Resizable BAR Enabled Out of the Box (Path A)**
   - Keeps the stock native `PciBus (3C1DE39F)` that already includes ExtCap `0x15` (unmodified), with `Above 4G` / `Re-Size BAR Support` enabled and `CSM` disabled by default.
7. **Full 4-Store Default Sync**
   - Default config: `OverClocking Feature = Enabled`, `Overclocking Lock = Disabled`, `Above 4G = Enabled`, `Re-Size BAR = Enabled`, `CSM = Disabled`, `S3 = Disabled`, `CPU C State = Enabled`, `Package C State limit = C2`, `CPU C3/C6 = Disabled`, `Bi-directional PROCHOT# = Enabled`, `MemTest = Disabled`.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

> **`bak/` Folder Note**: [`bak/X9BD3011.bin`](bak/X9BD3011.bin) in this directory is the stock 16 MB base BIOS image used for this mod, provided for first-8 MB IFD/ME parity verification and factory rollback.

```text
Huananzhi-X99-BD3/
├─ BD3ZH_8M.bin                        # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ BD3ZH_DEF_8M.bin                    # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ BD3ZH.ROM                           # 16MB full image (stock IFD/ME + modded BIOS region)
├─ BD3ZH_DEF.ROM                       # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ FLASH_WINDOWS_BD3_BIOS_ONLY.bat     # Windows primary: UAC elevation + backup + 8MB BIOS-only flash + read-back verify
├─ FLASH_WINDOWS_BD3_FULL.bat          # Windows alternative: UAC elevation + backup + full 16MB flash
├─ X_BD3.bat / X_BD3_NOBACKUP.bat      # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # Chinese documentation
└─ bak/
   └─ X9BD3011.bin                     # Stock 16MB base image
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`BD3ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `adb635e4a0771ab589f18bdda32c92b0` | `a435d90ffd016d852256346ea516c6f9f8937085bbd2a736f61c21b6a57f87e1` |
| **`BD3ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `5785cbb58cb751d2ef903d5040d70ee1` | `7000669e7e0cba6fafd61177e4689e6ebe1f7a25effae51089526ec15bb329b5` |
| **`BD3ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `423f48139479d3091a9957cdf6b3bcd3` | `eb979edea37a6ec2b7860b627e35a5ec27485ece64d4e55e3cd22425d24ed266` |
| **`BD3ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `0db96b65f4a183da62378f94c233c83b` | `5cf632ae27ab0eb6bf1c912cbfcc73870d4d0ec8898ab1159b5098c04edcec68` |
| [`bak/X9BD3011.bin`](bak/X9BD3011.bin) | `16,777,216` | Stock 16MB base image | `87167ba6dc10efe86b1a1849b73b8109` | `8b652b6a9a7bc23b8cfbd6473472b52a1a107554aea4216c45a30aba1f7731c9` |

</details>
