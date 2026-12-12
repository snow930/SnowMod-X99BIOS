# HUANANZHI X99-F8 V5.0 (Custom BIOS)

> **Supported Motherboard**: HUANANZHI **X99-F8 V5.0** (Single-Socket LGA2011-3, 16MB SPI Flash, `$FID = G3X99916`) ｜ **Verification Status**: ⚠️ Untested on real hardware  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/X99-F8-V5.0-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the stock HUANANZHI **X99-F8 V5.0** 16MB firmware [`bak/99F8V50.bin`](bak/99F8V50.bin), with stock IFD/ME and hardware drivers fully preserved. Once flashed, you immediately get **Chinese–English reference & annotation menus, E5 v3 dynamic all-core turbo unlock + 3-rail independent undervolting, native ReBAR, and out-of-the-box stability tuning**, without any external EFI driver.

---

## ✨ What You Get After Flashing

* **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items; includes a built-in `SimSun 16px` bitmap font with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting**: No external driver required — built-in `A134C001` v5 engine lets you directly adjust Core (IA), Ring/Cache (CLR), and Uncore (SA) negative voltage offsets (`5–110 mV`) and multipliers in BIOS, starting safely at `0 mV`; E5 v4 CPUs also work drop-in with dynamic voltage tuning supported.
* **Built-In Native ReBAR (No Tool Needed)**: Transplanted native `PciBus` from the homologous `TF V3R` and linked it to `大于 4G 地址解码` (`Above 4G Decoding`) — works out of the box after clearing CMOS, with **no need to run `ReBarState.exe`**.
* **Out-of-the-Box Stability Tuning + SnowMod Branding**: Pre-tuned C-State defaults (C2 Package limit, C3/C6 disabled), PCIe ASPM/L1 power-saving disabled, and fast boot with MemTest disabled, plus a replacement `1200×900` linear-grayscale boot Logo.
* **Win11 Anti-BSOD Microcode Toggle Included**: Bundles a Microsoft-signed microcode bypass script, fully compatible with Win11 24H2 / 25H2.

---

## ⚠️ Must-Read Before Flashing (3 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Model & Untested Notice**: Strictly for **HUANANZHI X99-F8 V5.0** (16MB SPI Flash) — NEVER cross-flash across different models. All containers, bitmap font, default values, and disassembly audits have passed, though it is **untested on real hardware**; always keep a backup on your first flash.
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`F8ZH_V50_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock-Defaults Variant** (`F8ZH_V50_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features, only leaving stock CSM enabled by default so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Using `FLASH_WINDOWS_F8V50_BIOS_ONLY.bat` is safest — it leaves your stock ME and LAN MAC untouched and automatically creates `BACKUP_BIOS_PRE_F8V50.BIN` before flashing.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Flash (Windows)
1. Download and extract the flash kit to a **short ASCII-only path** (e.g., `D:\F8V50\`, not on the Desktop or in folders with non-ASCII characters).
2. Right-click [`FLASH_WINDOWS_F8V50_BIOS_ONLY.bat`](FLASH_WINDOWS_F8V50_BIOS_ONLY.bat) → **Run as administrator**.
3. Follow the prompt and enter **`1`** (Sweet-Spot) or **`2`** (Stock-Defaults / Legacy-GPU-compatible), and press **`Y`** when FPT prompts for confirmation.
   > The script automatically backs up your current BIOS and runs read-back verification. For a full 16MB flash, use `FLASH_WINDOWS_F8V50_FULL.bat`; under DOS, use `X_F8V50.bat`.

### Step 2: Clear CMOS & Tune Undervolting as Needed
1. After rebooting from the flash, enter BIOS and press **`F3`** (Load Optimized Defaults) followed by **`F4`** (Save & Reboot) (or power off and clear CMOS) so native ReBAR and the new defaults take effect.
2. By default, the OC master switch and native ReBAR are enabled and voltage offsets are `0 mV`. To lower temperatures or power draw, go to **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune per the table below:

| Setting (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Explanation |
| :--- | :--- | :--- |
| `超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Set to `Disabled` to skip all turbo unlock and undervolting in one click |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) | `0` automatically unlocks max all-core turbo; enter a manual cap to cool sustained full loads |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `40` ~ `50` / **`[-]`** | Start stress-testing from `-40 ~ -50 mV` (`5 mV` steps, max `110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | Start from `-35 mV` to avoid WHEA errors from excessive cache undervolting |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Optional; safely skipped automatically if retail CPU does not support Domain 3 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **The offset prefix MUST be `[-]` (negative undervolt)!** Setting `[+]` positive values has no effect (the engine only processes negative offsets; positive values are ignored).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Toggle (Required Only for E5 v3 Turbo Unlock)
1. Once in Windows, right-click [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) → **Run as administrator**, and press **`Y`** to enable the Microsoft-signed microcode bypass (to restore the official microcode later, run it again and press **`R`**).
   > **NEVER manually delete** `System32\mcupdate_GenuineIntel.dll` — Win11 24H2/25H2 will enter an automatic repair BSOD loop!
2. **Reboot your PC** and open **GPU-Z / CPU-Z / HWiNFO** to verify all-core turbo, 3-rail undervolting, and Resizable BAR are active (**no need to run `ReBarState.exe`**).

---

## ❓ FAQ & Rollback

* **Q: What if I get a black screen or cannot boot into OS after flashing?**
  * Usually this is because an older GPU/mining card does not support CSM disabled, or the OS disk uses Legacy MBR boot. Power off and clear CMOS first; if it stays black, swap in a UEFI-capable GPU to boot and either flash the **`_DEF` Stock-Defaults variant** or re-enable `CSM 支持` (`CSM Support`) in BIOS.
* **Q: Why is there no separate ReBAR toggle under "Above 4G Decoding" in BIOS?**
  * **This is by design**. This board's native `PciBus` binds ReBAR directly to `大于 4G 地址解码 (Above 4G Decoding)` (enabled by default), so no separate sub-toggle is required.
* **Q: What if GPU-Z shows Resizable BAR as Disabled?**
  * Click the `Resizable BAR` button in GPU-Z to see which item says `No`. Common causes: ① the GPU itself does not support it (e.g., RTX 20-series or older NVIDIA cards, mining cards); ② CSM was manually enabled; ③ the OS uses MBR instead of pure GPT UEFI boot.
* **Q: How do I roll back to my pre-flash BIOS or the official stock BIOS?**
  * **Method 1 (Recommended — restore your pre-flash state)**: Open an elevated command prompt in the flash directory and run `fptw64.exe -f BACKUP_BIOS_PRE_F8V50.BIN -bios` (the 8MB backup auto-created before flashing).
  * **Method 2 (Restore stock HUANANZHI factory BIOS)**: Place the archived stock image [`99F8V50.bin`](bak/99F8V50.bin) in the flash directory and run `fptw64.exe -f 99F8V50.bin` as Administrator for a full-chip restore.
  * **Restore official Win11 microcode**: Run `WIN11_MCUPDATE_TOGGLE.bat` again and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details (SnowMod v5 / Native PciBus / Defaults Sync)</summary>

1. **Stock Base & Branding (IFD / ME / SMBIOS / Logo)**
   * The first 8 MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `F8ZH_V50.ROM` is byte-for-byte identical to [`bak/99F8V50.bin`](bak/99F8V50.bin) (`[:0x800000]` SHA-256 = `8cd381afd7f950487aa63fe9ede608f3c95430ae275e73352e274571a5cd425a`);
   * `AMITSE.efi` top/bottom banners updated to `SnowMod-X99BIOS` (PE CheckSum recalculated, preserving `%04x` / `%x.%02x.%04x`); boot Logo (`7BB28B99`) replaced with a `1200×900 8bpp` linear-grayscale SnowMod Logo;
   * `SnowModBrandDxe` (`5A90D301`) updates Type 0 (`SnowMod-X99BIOS (AMI)` / `SnowMod-X99F8-V50` / `12/05/2026`), Type 1 (`X99-F8 (SnowMod-X99BIOS)`), Type 2 Version (`V5.0 / SnowMod-X99F8-V50`), and the first Type 11 OEM string at `ReadyToBoot`, **fully preserving stock Type 2 vendor/model (`HUANANZHI / X99-F8 GAMING`)**.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   * Concise Chinese in the left pane, `[Original English]` pinned on the first line of the right-pane help; localized `Setup` (`542` labels / `127` help), `Platform` (`4035` labels / `862` help), and `AMITSE` (`139` strings);
   * Built a **906-glyph** (103 narrow + 803 wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, 0 glossary blacklist hits, and 100% format-specifier parity**.
3. **`A134C001` v5 Fully Dynamic Turbo Unlock + 3-Rail Undervolt + PCU CSR RAPL Sync + `PpmInitialize` Decoupling**
   * Injected single-socket `A134C001` v5 (`DEPEX = 665E3FF6... AND 0067835F...`) for this board's `IntelSetup` (total size **`0x17CB`**, `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset/Prefix = 0x1644/0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset/Prefix = 0x167F/0x1681`, `CLR Min Ratio = 0x17A7`, `Uncore(SA) Voltage Offset/Prefix = 0x1684/0x1686`, `PL1 = 0x13B5`, `PL2 = 0x13BC`);
   * Supports independent `[-]` undervolting across IA (`0x80000011`), CLR (`0x80000211`), and SA (`0x80000310` probe before writing `0x80000311`) (`5–110 mV`, `5 mV` steps, `+` disallowed), polling `MSR 0x150[63] RUN_BUSY` before/after writes;
   * `MSR 0x610` uses `IFR user priority + 205W/230W fallback + 300W/350W clamp` (dynamic `0x606[3:0]` scaling + RMW preserving `Tau/Clamp`, without setting `bit 63` Lock, ensuring `PL2 >= PL1`), synced via RMW to PCU CSR **`0x0A0040E8 / 0x0A0040EC`** (without setting `bit 31` Lock);
   * `PpmInitialize (3FFCAE95)` patched at 3 sites (`0x1F9B`/`0x2FFF`/`0x32C6`) to prevent `MSR 0xCE[29]` overwrites and `ExitPmAuth` lockouts (retail chips with `MSR 0xCE[29]==0` such as `E5-2696 v3` remain bound by the `pcode` 145W physical fuse limit, `[pending hardware verification]`).
4. **Hidden OC Menu Unlock (Memory Timings Already Stock-Exposed)**
   * Unlocked `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, `XE Ratio Limit (0x0381)`, etc.;
   * Stock `Memory Timings & Voltage Override (0x0081)` is already open, so no 15-byte `EFI_IFR_REF` was inserted and `$SPF (FE612B72)` only syncs 18 default items without pointer shifting.
5. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4, Preserves `MPDT`)**
   * Removed `0x000306F2 rev 0x3D`, keeping `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B000038`**, with `MPDT` fully preserved and `FIT` updated in sync (keeping `C_V=0`).
6. **Native `PciBus` Resizable BAR Enabled Out of the Box (Path B: Homologous Port & Relocation)**
   * Transplanted native ReBAR `PciBus (3C1DE39F)` from homologous `Huananzhi-X99-TF-V3.0-ReBAR-Native` and relocated `PE+0xE710: mov al, byte ptr [rsi + 0x1e]`, binding the ReBAR switch directly to `Above 4G Decoding (Setup+0x1E)`, enabled by default with `CSM` disabled — no `ReBarState.exe` needed.
7. **Full 4-Store Default Sync**
   * `FV[0] StdDefaults` + `9221315B` + `$SPF (FE612B72)` + `Setup/Platform IFR` synced to sweet-spot defaults: `OverClocking Feature = Enabled`, `Overclocking Lock = Disabled` (inverted `raw=1`), `Above 4G = Enabled`, `CSM = Disabled`, `ACPI Sleep State = Suspend Disabled`, `Package C State limit = C2`, `CPU C3/C6 = Disabled`, `PCH DMI ASPM = Disabled`, `PCIe L1 Substates = Disabled`, `MemTest = Disabled`, `Command Timing = Auto`, `Bi-directional PROCHOT# = Enabled`, `IA/CLR/SA Offset Prefix = [-]`.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
Huananzhi-X99-F8-V5.0/
├─ F8ZH_V50_8M.bin                      # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ F8ZH_V50_DEF_8M.bin                  # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ F8ZH_V50.ROM                         # 16MB full image (stock IFD/ME + modded BIOS region)
├─ F8ZH_V50_DEF.ROM                     # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ FLASH_WINDOWS_F8V50_BIOS_ONLY.bat    # Windows primary: UAC elevation + backup + 8MB BIOS-only flash + read-back verify
├─ FLASH_WINDOWS_F8V50_FULL.bat         # Windows alternative: UAC elevation + backup + full 16MB flash
├─ X_F8V50.bat / X_F8V50_NOBACKUP.bat   # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ bak/
   └─ 99F8V50.bin                       # Stock 16MB base image ($FID = G3X99916)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`F8ZH_V50_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `72e7724e51b57d909dfef23d93864ad4` | `dd44a3cb2a7de13dcc97615711bd4532612b42588d8635ad723d8fffd28d6c7a` |
| **`F8ZH_V50_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `7326500e194cef8dca634c2a9f7e1be5` | `72545ad72f488f0352853db5a2e377e93fc1d554b55324334c77c3214f426db7` |
| **`F8ZH_V50.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `1ad1fb57b7af93e5684c06d2795250c2` | `20a790cc752d18094f703916a32efa7344365670009d0a6efc89b361a442b02d` |
| **`F8ZH_V50_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `c9bd3dcb195e2f8ed44ab02be6d3211d` | `259653f5d65fef6c7e3828cf0aba3501423805350eb24555d176594cd0036e3f` |
| [`bak/99F8V50.bin`](bak/99F8V50.bin) | `16,777,216` | Stock 16MB base image (`G3X99916`) | `0779c56835c60a7ba796efcf933a6124` | `b4ff1c496cec146c2c1dfd191759e81f6c377eb6f4e904d7d098a2725f93c44f` |

</details>
