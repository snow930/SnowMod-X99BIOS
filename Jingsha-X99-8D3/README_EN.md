# JINGSHA X99-8D3 Dual-Socket (Custom BIOS)

> **Supported Motherboard**: JINGSHA X99-8D3 Dual-Socket (Dual-Socket LGA2011-3, `$FID = KLX99017`, 16 MB SPI Flash)  
> **Verification Status**: ⚠️ Untested on real hardware (all FV/FFS checksums, LZMA round-trips, SimSun 16px zero-missing-glyph font, 4-store default sync, byte-for-byte stock IFD/ME parity, and `capstone` disassembly audit have passed; awaiting real-hardware power-on feedback)  
> **Quick Entry**: [📦 Download Integrated Flash Kit (Release Zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip) · [📄 Official Stock BIOS Backup](bak/X99-8D3.rom) ｜ [中文说明](README.md)

This custom BIOS is deeply built on the stock JINGSHA **X99-8D3 Dual-Socket** 16 MB firmware [`bak/X99-8D3.rom`](bak/X99-8D3.rom) (`$FID = KLX99017`, date `09/10/2019`), bringing **Chinese–English reference & annotation menus, dual-socket synchronized all-core turbo unlock, 3-rail independent undervolting, native Resizable BAR, and full memory timing unlocks** out of the box for dual-socket E5 platforms, while fully preserving stock IFD/ME and hardware drivers.

---

## ✨ What You Get After Flashing

- **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items; includes a built-in `SimSun 16px` bitmap font with 0 missing glyphs and crisp, garble-free rendering.
- **Dual-Socket E5 v3 All-Core Turbo Unlock + Synchronized Dual-CPU Undervolting**: Through the `A134C001` v5 main driver and `Js8d3MpAll` dual-socket companion driver, max all-core turbo is automatically unlocked for both CPUs at boot, and Core / Ring / SA negative voltage offsets can be tuned in sync for Socket 0 and Socket 1 directly in BIOS (no repeated re-flashing needed).
- **Native Resizable BAR Out of the Box (No `ReBarState.exe`)**: Transplanted homologous native `PciBus` ReBAR driver linked via a single switch to `Above 4G Decoding` (`大于 4G 地址解码`), with pure UEFI and ReBAR enabled by default on the Sweet-Spot build to unlock modern discrete GPU performance.
- **Hidden OC & Memory Timings Fully Unlocked**: Exposes stock-hidden OC submenus and the `0x0081` Memory Timings & Voltage Override entry for fine-tuning multi-channel dual-socket memory timings.
- **Microcode Cleanup & Stability Defaults**: Precisely removes `0x306F2` microcode while retaining E5 v4 support and `MPDT`, and enables C2 Package limit and stability power defaults out of the box to reduce droop risks during light/heavy load transitions under heavy undervolts.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Hardware Revision**: Confirm your board is **JINGSHA X99-8D3 Dual-Socket (Dual-Socket LGA2011-3, 16 MB SPI Flash)**. This firmware is currently **⚠️ Untested on real hardware** — ensure stable power before flashing and ideally keep an SPI programmer ready or complete the automatic backup first.
> 2. **Choose `[1]` Sweet-Spot Default or `[2]` Stock-Defaults (`_DEF`) Based on Your GPU**: The flash script prompts interactively — **for modern UEFI GOP-capable GPUs, choose `[1]` Sweet-Spot Default** (CSM off, Above 4G/ReBAR and stability presets enabled by default); **for older GPUs / non-GOP display cards, choose `[2]` Stock-Defaults (`JS8D3ZH_DEF_8M.bin` / `JS8D3ZH_DEF.ROM`)**, which restores CSM enabled and Above 4G/ReBAR disabled by default to prevent black screens while preserving 100% of modded features (Chinese–English reference & annotation UI, dual-socket turbo unlock, microcode cleanup, native ReBAR, and menu unlocks).
> 3. **Prefer the 8 MB BIOS-Only Flash Script**: Under Windows, strongly prefer running **`FLASH_WINDOWS_JS8D3_BIOS_ONLY.bat`**, which flashes only the 8 MB BIOS region and leaves stock IFD and Intel ME partitions completely untouched for maximum safety.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Flash Firmware
- **Windows Recommended Method (8 MB BIOS-Only)**: Place the extracted `Jingsha-X99-8D3` folder in a **short ASCII-only path** (e.g., `D:\JS8D3\`), right-click **`FLASH_WINDOWS_JS8D3_BIOS_ONLY.bat`** → **Run as administrator**. The script automatically performs hardware pre-checks, backs up the current BIOS region as **`BACKUP_BIOS_PRE_JS8D3.BIN`**, writes the image per your choice (`[1]` or `[2]`), and runs `fc /b` read-back verification (press **`Y`** when FPT prompts for confirmation).
- **Other Flash Methods**: To flash the full 16 MB image, run **`FLASH_WINDOWS_JS8D3_FULL.bat`** (writes `JS8D3ZH.ROM` / `JS8D3ZH_DEF.ROM`); under DOS, copy the folder to a FreeDOS bootable USB drive and run `X_JS8D3.bat`, pressing `Y`.

### Step 2: Clear CMOS & Tune Undervolting / Multipliers as Needed
1. After flashing, power off and clear CMOS, or boot into BIOS, press **`F3`** to Load Optimized Defaults, and press **`F4`** to Save & Reboot.
2. The OC master switch, dual-socket synchronized turbo unlock, native ReBAR, pure UEFI, and C2 Package limit are now active by default, starting safely at **`0 mV` negative offset**.
3. To undervolt, lower temps, or manually cap multipliers, go to **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune per the table below (automatically applied to both CPUs in sync):

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Plain-English Explanation |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Master switch for dual-socket dynamic turbo unlock and voltage tuning |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; manually cap for cooler sustained full loads |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / `[-]` | Start stress-testing from `-50 mV` (`5 mV` steps) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / `[-]` | Avoids WHEA errors from overly aggressive cache undervolting (`5 mV` steps) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Probes `0x80000310` before applying; safely skipped automatically if fused off on retail CPUs |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **When adjusting voltage offsets, `偏移符号` (`Offset Prefix`) below MUST be set to `[-]` (negative undervolt)! Setting `[+]` has no effect.**

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Windows 11 Microcode Safe Bypass
- Once in Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → **Run as administrator**, and press **`Y`** to enable the Microsoft-signed microcode safe bypass (prevents OS updates from auto-loading `0x306F2` microcode and breaking E5 v3 turbo unlock; run it again to check status or press `R` to restore losslessly, and **NEVER manually delete `System32\mcupdate_GenuineIntel.dll`**).
- This build uses native `PciBus` Resizable BAR, so **no need to run `ReBarState.exe`** — check `Resizable BAR` status directly in GPU-Z once in Windows.

---

## ❓ FAQ & Rollback

- **Q: What if I get a black screen on boot, cannot enter OS, or get no display on an older GPU?**
  - The Sweet-Spot Default build disables `CSM` and enables `Above 4G Decoding` by default; some older GPUs or cards without UEFI GOP firmware cannot display in pure UEFI mode.
  - Try clearing CMOS, or temporarily swap in a UEFI-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`); alternatively, re-flash and select **`[2]` Stock-Defaults (`JS8D3ZH_DEF_8M.bin` / `JS8D3ZH_DEF.ROM`)**.
- **Q: What if GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Confirm you are using the Sweet-Spot Default build (or have ensured **`大于 4G 地址解码 (Above 4G Decoding)` = `启用` (`Enabled`)** and **`CSM 兼容支持` (`CSM Support`) = `禁用` (`Disabled`)** in BIOS).
  - Note: This board links native ReBAR directly to **`大于 4G 地址解码` (`Setup[0x39]`) via a single switch**, so there is no need to look for a separate `Re-Size BAR` toggle or run `ReBarState.exe`; also verify that your GPU hardware/driver supports Resizable BAR and that your OS drive uses GPT pure UEFI boot.
- **Q: How do I roll back to my pre-flash backup or the stock factory image?**
  - **Roll back to pre-flash backup**: Open an elevated command prompt in this directory and run `fptw64.exe -f BACKUP_BIOS_PRE_JS8D3.BIN -bios` to restore the 8 MB BIOS region.
  - **Roll back to stock factory image**: Copy [`bak/X99-8D3.rom`](bak/X99-8D3.rom) to the same directory and run `fptw64.exe -f X99-8D3.rom` (or flash with a programmer).
  - **Restore original Windows Intel microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** again as Administrator and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

1. **Stock Base Fully Preserved (IFD / ME / SMBIOS / Hardware Drivers)**
   - The first 8 MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `JS8D3ZH.ROM` is byte-for-byte identical to [`bak/X99-8D3.rom`](bak/X99-8D3.rom) (`$FID = KLX99017`, BIOS date `09/10/2019`);
   - Fully preserves stock `DAF4BF89` SMBIOS Type 2 manufacturer/model (`X99-D3`); `SnowModBrandDxe` only updates BIOS Brand/Version (`SnowMod-JS8D3-V2`) and Type 2 Version (`1.0 / SnowMod-JS8D3-V2`) at `ReadyToBoot`.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   - Fully localized core interactive menus in `AMITSE`, `Setup`, and `Platform`, injecting a **909-glyph** (103 narrow + 806 wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, and 0 glossary blacklist hits**.
3. **Dual-Socket Dynamic Turbo Unlock + Socket 1 Companion Driver + Dual-Socket PCU CSR Sync (`A134C001` v5 + [`src/Js8d3MpAll.efi`](src/Js8d3MpAll.efi))**
   - Injected Socket 0 main driver `A134C001` and dual-socket Socket 1 sync driver **`Js8d3MpAll`** (GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`, bound to AMI `MP_SERVICES …3D08`) for this board's `IntelSetup` (total size **`0x17CB`**, `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset = 0x1644`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset = 0x167F`);
   - AP callback syncs Socket 1's `MSR 0x610`, `0x1AD..0x1AF`, `0x620`, `0x194`, and `MSR 0x150` 3-rail `[-]` undervolts (`5–110 mV`, SA probes `0x80000310` first); BSP writes PCU CSR **`0x0A0040E8 / 0x0A0040EC`** in sync for `SocId = 0` and `SocId = 1` (without setting `bit 31` Lock), while 3-site `PpmInitialize` patches remove `ExitPmAuth` overwrites and lockouts.
4. **Homologous Native `PciBus` Resizable BAR Port (Linked via Single Switch to `大于 4G 地址解码 / Above 4G Decoding`)**
   - Stock `PciBus` lacked the ExtCap `0x15` ReBAR branch, so native `PciBus (3C1DE39F)` was transplanted from homologous `Koenao-X99D4M4` and relocated for `Setup(0x70)` / `IntelSetup(0x17CB)` / `Above 4G & ReBAR (0x39)`; `Above 4G Decoding` defaults to `Enabled` and `CSM` to `Disabled` in BIOS, enabling native ReBAR out of the box (no `ReBarDxe` or `ReBarState.exe`).
5. **All Hidden OC & `0x0081` Memory Timings Unlocked + `$SPF` Offset Sync**
   - Unlocked `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`, inserted a 15 B `REF` to expose **`Memory Timings & Voltage Override (0x0081)`**, and verified exact `+15` shifting of **2,110** pointers in `$SPF (FE612B72)`.
   - **`SnowMod-JS8D3-V2` Fix Note**: Synced `Platform` FormSet package length at `$SPF + 0x78318` (`206924 → 206939`, `+15`), fixed `A134C001` little-endian `DEPEX`, synced active NVRAM tails, and aligned `FV_MAIN` `17088572` to 16 bytes.
6. **Precision Microcode Cleanup (Preserves `0x406F1` & `MPDT`)**
   - Removed 2 copies of `0x000306F2` microcode and compacted forward, retaining `0x000306F0/1`, `0x000406F0`, **E5 v4 `0x000406F1 rev 0x0B000021`** (2017-03-01), and `MPDT`, with `FIT` updated in sync.
7. **Full 4-Store Default Sync**
   - Sweet-Spot Default config: `OverClocking Feature = Enabled`, `OverClocking Lock = Disabled`, `Above 4G = Enabled`, `CSM = Disabled`, `S3 = Disabled`, `CPU C State = Enabled`, `Package C State limit = C2`, `CPU C3/C6 = Disabled`, `Bi-directional PROCHOT# = Enabled`, `MemTest = Disabled`.
   - Stock-Defaults variant (`JS8D3ZH_DEF_*`): Restores all 4 default storages back to factory stock defaults (CSM enabled, Above 4G/ReBAR disabled, etc.) while keeping 100% of all modded features above.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

> **`bak/` Folder Note**: [`bak/X99-8D3.rom`](bak/X99-8D3.rom) in this directory is the stock 16 MB base BIOS image used for this mod, provided for first-8 MB IFD/ME parity verification and factory rollback.

```text
Jingsha-X99-8D3/
├─ JS8D3ZH_8M.bin                        # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ JS8D3ZH_DEF_8M.bin                    # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ JS8D3ZH.ROM                           # 16MB full image (stock IFD/ME + modded BIOS region)
├─ JS8D3ZH_DEF.ROM                       # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ FLASH_WINDOWS_JS8D3_BIOS_ONLY.bat     # Windows primary: UAC elevation + backup + 8MB BIOS-only flash + read-back verify
├─ FLASH_WINDOWS_JS8D3_FULL.bat          # Windows alternative: UAC elevation + backup + full 16MB flash
├─ X_JS8D3.bat / X_JS8D3_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat             # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ src/                                  # Dual-socket companion driver source & binaries (A134C001 / Js8d3MpAll)
├─ README.md                             # Chinese documentation
└─ bak/
   └─ X99-8D3.rom                        # Stock 16MB base image
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`JS8D3ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `e05c8584038320dfeb224f0e82e541ed` | `0e8b4c1798e924430656c774b318c3cd5c30475aad631520a64e25a8a2888452` |
| **`JS8D3ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `ceb5f23506d16780758b2703dae31891` | `c1d5112a9da2ebdcaac050344fa2912addc862878eb48aca0b1419acf5269f90` |
| **`JS8D3ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `973e78d56d05c7d119e4dd15e582ace5` | `cb34b6405c284066442f229b5d49961f71ff1cfae0728f4b65dfc996ed4a3baf` |
| **`JS8D3ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `572cc59a24773afbf5671eb3e79c5de9` | `18cba3a95508c1a831fb4e5c20f38a43dc83a7ae02e8c135489c5ec22befe75f` |
| [`bak/X99-8D3.rom`](bak/X99-8D3.rom) | `16,777,216` | Stock 16MB base image | `dd29d32cffb7727fe6d673cacd638e4b` | `21458135c0be8a4b323fde563d9dfc6cb477dbb05c77fe9447883e2d8a943dee` |
| [`src/A134C001.efi`](src/A134C001.efi) | `11,776` | Socket 0 main driver (`A134C001` v5 + PCU CSR) | `ebe0805d095be69447c2bf36515b22bd` | `436c9a440a53595de37a758668eeb49a2e3a8a677590cc73546a255c8f558ea9` |
| [`src/Js8d3MpAll.efi`](src/Js8d3MpAll.efi) | `8,192` | Dual-socket Socket 1 companion driver (AP MSR + BSP CSR) | `173724e7c1055ecff902bf64ac09bea1` | `cb16a43d062d5131638148c9c8ff45b38ece1af17870a80353463befcda0c4d7` |

</details>
