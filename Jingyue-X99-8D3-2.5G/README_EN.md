# JGINYUE X99-8D3/2.5G Dual-Socket (Custom BIOS)

> **Supported Motherboard**: JGINYUE X99-8D3/2.5G Dual-Socket Motherboard (`$FID = J9984301`, 2024-09-20, Dual-Socket LGA2011-3 DDR3, 16 MB SPI Flash)
>
> **Verification Status**: `⚠️ Untested on real hardware` (all structural validations and dual-socket companion driver build checks passed, awaiting real-hardware power-on feedback; keep an SPI programmer or stock image backup ready before flashing)
>
> **Quick Entry**: [📦 Download One-Click Flash Kit (`X99-8D3-2.5G-flash-kit.zip`)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip) ｜ [中文说明](README.md)

A dynamic all-core turbo unlock BIOS deeply customized from the official JGINYUE **X99-8D3/2.5G (`J9984301`)** stock 16 MB firmware [`bak/J9984301.bin`](bak/J9984301.bin), featuring an out-of-the-box Chinese–English reference & annotation UI. After flashing, no external EFI driver is needed—you can directly tune independent 3-rail negative voltage offsets (IA/CLR/SA) for both CPUs inside the BIOS menu, with native Resizable BAR enabled out of the box.

---

## ✨ What This Mod Brings

- **Dual-Socket All-Core Turbo Unlock + Independent 3-Rail IA / CLR / SA Undervolt**: Built-in `A134C001` v5 main driver and dedicated dual-socket companion driver [`src/J8d3MpAll.efi`](src/J8d3MpAll.efi) (keeping stock `PpmInitialize` untouched), automatically synchronizing ratio limits, power limits (including dual-socket PCU CSR `0x0A0040E8/EC`), and independent **IA (Core) / CLR (Ring/Cache) / SA (Uncore/System Agent)** negative voltage offsets (`5` to `110 mV`) across both CPUs (Socket 0 and Socket 1), eliminating external EFI drivers.
- **Player-Focused Chinese–English Reference & Annotation Menu**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right pane, and `[本固件]` practical effect notes on key items; embeds a `SimSun 16px` bitmap font while preserving JGINYUE dual-socket fan control, dual 2.5G NICs, and wake-on-power options with 0 missing glyphs.
- **Native Resizable BAR Out of the Box (Tool-Free)**: The stock `PciBus` natively supports Resizable BAR. This build enables `Above 4G` and `Re-Size BAR Support` and disables `CSM` by default, taking effect automatically after clearing CMOS—**no need to run `ReBarState.exe`**.
- **Hidden Menus Unlocked + Undervolt Freeze-Prevention Tuning**: Unlocks hidden OverClocking Feature, Memory Page Policy/Training, and XE Ratio Limit menus; defaults Package C-State to `C2` and disables `C3/C6` to reduce the risk of light-load idle voltage-droop reboots or freezes under deep undervolting.
- **Stock Low-Level Base Preserved + Win11 Anti-BSOD Script**: Lower 8 MB (IFD/ME) is byte-for-byte identical to the official stock image, fully preserving onboard dual 2.5G LAN, audio, and SmartFan control; includes `WIN11_MCUPDATE_TOGGLE.bat` for safe one-click bypass of OS runtime microcode updates.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **This release is currently `⚠️ Untested on real hardware`**: Double-check that your board is indeed the **JGINYUE X99-8D3/2.5G Dual-Socket Motherboard** (16 MB SPI Flash) and never cross-flash across different models; keep a stock backup or SPI programmer ready just in case.
> 2. **Interactive Prompt Choice `[1]` Sweet-Spot Default vs `[2]` Stock Default (`_DEF`)**: The flash script asks you to pick a variant—**for modern UEFI-capable GPUs, choose `[1]` (Sweet-Spot Default)**, which disables CSM and enables Above 4G/ReBAR plus stability tuning by default; if you use a **legacy GPU / non-GOP display card that shows no output with CSM disabled**, choose **`[2]` (Stock Default `8D3ZH_DEF_8M.bin` / `8D3ZH_DEF.ROM`)**, which preserves all modded features and unlocked menus while keeping stock default switches (CSM Enabled, Above 4G/ReBAR Disabled).
> 3. **Prefer the 8 MB BIOS-Only Flash Script ([`FLASH_WINDOWS_8D3_BIOS_ONLY.bat`](FLASH_WINDOWS_8D3_BIOS_ONLY.bat))**: Writes only the upper 8 MB BIOS region without touching the stock lower 8 MB IFD/ME region—lowest risk and automatically backs up your current firmware; extract the entire kit to a **short ASCII-only path** (e.g. `D:\8D3\`) before running, and never cut power during flashing.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Flash the Firmware
- **Windows Primary (8 MB BIOS Region Only)**: Place the folder in a short ASCII-only path (e.g. `D:\8D3\`), right-click [`FLASH_WINDOWS_8D3_BIOS_ONLY.bat`](FLASH_WINDOWS_8D3_BIOS_ONLY.bat) → **Run as Administrator**. Choose `[1]` Sweet-Spot Default (or `[2]` Stock Default for legacy GPUs) when prompted; the script automatically backs up your current BIOS to `BACKUP_BIOS_PRE_8D3.BIN` and writes `8D3ZH_8M.bin`—press `Y` when FPT asks to proceed.
- **Windows Full-Chip Flash (16 MB Fallback)**: Only if a full-chip overwrite is explicitly required and ME/IFD is unlocked, run [`FLASH_WINDOWS_8D3_FULL.bat`](FLASH_WINDOWS_8D3_FULL.bat) to flash `8D3ZH.ROM`.
- **DOS Method**: Copy the files to a FreeDOS bootable USB drive, boot into DOS, run [`X_8D3.bat`](X_8D3.bat), and press `Y`.

### Step 2: Clear CMOS & Tune Undervolting / Ratios as Needed
1. After flashing, power off, unplug AC, and clear CMOS (remove battery or short jumper), or boot into BIOS, press **`F3`** to Load Optimized Defaults, and press **`F4`** to Save & Exit.
2. On first boot, the turbo unlock master switch, native ReBAR, pure UEFI, and C2 droop protection are all active by default, **starting safely at `0 mV` undervolt** so you can verify dual-socket boot stability first.
3. Enter **`IntelRCSetup` (`Intel 平台设置 → 超频设置`)** in BIOS to fine-tune core/ring undervolting and ratios as needed:

| BIOS Menu Path | Default in This Build | Plain-English Notes & Recommended Range |
| :--- | :--- | :--- |
| `OverClocking Feature` (`超频功能总开关`) | **Enabled (`启用`)** | Master switch for `A134C001` & dual-socket `J8d3MpAll`; set to `Disabled` to bypass turbo unlock & voltage tuning during troubleshooting |
| `Core Voltage Offset` (`核心电压偏移`) | `0` (`-` prefix) | Start stress testing around `40`–`50` (`-40` to `-50 mV`); good samples may reach `-5` to `-110 mV` |
| `CLR Voltage Offset` (`环形总线/缓存电压偏移`) | `0` (`-` prefix) | Controls L3 cache & ring bus voltage; `-30` to `-45 mV` recommended to avoid WHEA errors |
| `Uncore / SA Voltage Offset` (`非核心/系统代理电压偏移`) | `0` (`-` prefix) | `0` to `-30 mV` recommended (`5–110 mV`); probes `0x80000310` before applying and safely skips if stepping-locked |
| `Package C State limit` (`封装 C 状态限制`) | **C2 state** | Balances idle power saving and dual-socket load-transition stability under undervolting |
| `CPU C3 / C6 report` | **Disabled (`禁用`)** | Prevents deep-sleep voltage-droop reboots or freezes on dual-socket setups at light load |
| `Above 4G Decoding` / `Re-Size BAR Support` | **Enabled (`启用`)** | Native `PciBus` support for large-VRAM GPUs & ReBAR out of the box |
| `CSM Support` (`兼容性支持模块`) | **Disabled (`禁用`)** | Pure UEFI boot, preventing CSM conflicts that disable ReBAR |

> [!WARNING]
> **Must-Read Before Undervolting: `偏移符号` (Prefix) MUST be set to `[-]` (negative)!** Leaving it at default or selecting `[+]` will not apply an undervolt; always verify the prefix is `[-]` when tuning `Core` or `CLR` voltage offsets.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Windows 11 Microcode Bypass & Verify
- **Windows 11 Users**: Right-click [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) → Run as Administrator, and press `Y` to enable the Microsoft-signed microcode bypass (prevents Windows Update from hot-loading Haswell-EP `0x306F2` microcode and disabling turbo unlock; **NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**).
- **ReBAR Note**: This build uses native `PciBus` Resizable BAR—**no need to run `ReBarState.exe`**. Verify `Resizable BAR` shows `Enabled` in GPU-Z inside Windows.

---

## ❓ FAQ & Rollback

- **Q: Black screen / no display after flashing (especially on older GPUs)?**
  - If you use a non-GOP legacy GPU and flashed `[1]` Sweet-Spot Default, disabling CSM by default may prevent display output. Clear CMOS first and swap in a modern UEFI GPU to enable `CSM Support` in BIOS, or re-run the flash script in a working display setup / use a programmer to flash **`[2]` Stock Default (`8D3ZH_DEF_8M.bin`)**.
  - If excessive undervolting (e.g. beyond `-90 mV`) prevents POST, simply **clear CMOS** to reset to `0 mV`.

- **Q: GPU-Z shows `Resizable BAR: Disabled` in Windows?**
  - Enter BIOS and confirm both `Above 4G Decoding` and `Re-Size BAR Support` under `Advanced / PCI Subsystem` are `Enabled`, and `CSM Support` under `Boot / CSM Configuration` is `Disabled`.
  - Also ensure Windows boots in pure UEFI mode on a GPT partition, and that your GPU supports ReBAR with updated drivers installed.

- **Q: How to quickly troubleshoot suspected turbo-unlock or dual-socket driver compatibility issues?**
  - Set `OverClocking Feature` to `Disabled` directly in BIOS so `J8d3MpAll` and `A134C001` skip writes immediately; advanced users can also inspect EFI variables `J8d3Dig` / `J8d3Log` (GUID `{425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E}`) for boot-time dual-socket MSR status.

- **Q: How do I roll back to my pre-flash backup or the official stock base BIOS?**
  - **Restore pre-flash backup**: Run `fptw64.exe -f BACKUP_BIOS_PRE_8D3.BIN -bios` in an Administrator terminal to restore the 8 MB BIOS region saved before flashing.
  - **Restore official stock base image**: Copy [`bak/J9984301.bin`](bak/J9984301.bin) to the current directory and run `fptw64.exe -f J9984301.bin` (or flash the upper 8 MB with `-bios`), or run `fpt.exe -f bak\J9984301.bin` under DOS for a full-chip restore; if unable to POST, flash the 16 MB [`bak/J9984301.bin`](bak/J9984301.bin) via a CH341A or similar SPI programmer.
  - **Restore Win11 stock microcode**: Run [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) as Administrator again and press `R`.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Mod Technical Details</summary>

1. **Dual-Socket All-Core Turbo Unlock + Independent 3-Rail Undervolt (`A134C001` v5 + `J8d3MpAll` v5)**
   - Ported and recompiled `A134C001` v5 and dual-socket Socket 1 sync companion driver [`src/J8d3MpAll.efi`](src/J8d3MpAll.efi) with offsets matched to `J9984301` (`IntelSetup` length `0x17C5`, `OverClocking Feature` offset `0x1619`, `PL1/PL2` offsets `0x13B0/0x13B7`, Core offsets `0x163F`/`0x1641`, CLR offsets `0x167A`/`0x167C`, SA offsets `0x167F`/`0x1681`; see [`src/README.md`](src/README.md), keeping stock `PpmInitialize` untouched).
   - Synchronizes Socket 0 / Socket 1 MSR `0x610` (PL1/PL2), dual-socket PCU CSR `0x0A0040E8/EC`, `0x1AD..0x1AF` (ratio limits), `0x620` (Ring ratio), `0x194`, and Core/CLR/SA OC Mailbox negative offsets (`5` to `110 mV`, Domain 3 probed via `0x80000310` first) over the firmware's `EFI_MP_SERVICES_PROTOCOL` GUID `{3FDDA605-A76E-4F46-AD29-12F4531B3D08}` (with fallback to `…3C08`).
   - **Removed `0x000306F2` (Haswell-EP) microcode and updated the FIT table** (preserving `0x406F1 rev 0x0B00002E`, `0x406F0`, `0x306F1`, `0x306F0`); Windows 11 users can pair with [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) to block OS runtime microcode loading.
   - Diagnostic EFI variables: `J8d3Dig` / `J8d3Log` (GUID `{425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E}`).
2. **Native Resizable BAR + Pure UEFI Out of the Box (Tool-Free)**
   - Disassembly confirmed that stock `PciBus` (`3C1DE39F`) natively includes PCIe Ext Cap `0x15` (reading `Setup+0x34` Above 4G and `Setup+0x35` Re-Size BAR Support), requiring no extra `ReBarDxe` injection or OS-side tools.
   - 4-store defaults synchronized (`FV_NVRAM` + `StdDefaults/9221315B` + `AMITSE $SPF` + `Setup`/`Platform` IFR): **Above 4G Decoding = Enabled**, **Re-Size BAR Support = Enabled**, **CSM Support = Disabled**.
3. **Chinese–English Reference & Annotation Menu + SimSun 16px Font**
   - Fully localized `AMITSE` (150 strings), `Setup` (836 strings), and `Platform` (5,852 strings), preserving and translating JGINYUE X99-8D3/2.5G board-specific menu entries (NCT5532D Super IO SmartFan, New Boot Option Policy, RTC Wake, PCH Restore AC Power Loss, Dual 2.5G Onboard LAN 1/2 controls, etc.).
   - Injected the merged repo-wide SimSun 16px bitmap font (103 narrow + 802 wide glyphs, 0 missing glyphs across all strings) into `AMITSE`, updating `.rsrc` and `.reloc` PE sections accordingly.
4. **Hidden Menus Unlocked & Power/Stability Defaults Tuned**
   - Removed 3 `SUPPRESS_IF` hidden restrictions in `Platform`: **OverClocking REF**, **Page Policy & Memory Training**, and **XE Ratio Limit**.
   - Default power/OC policy: **Package C State limit = C2**, **CPU C3 report = Disabled**, **CPU C6 report = Disabled**, **Overclocking Lock = Disabled (unlocked)**, **OverClocking Feature = Enabled**.
5. **Zero Modification to Lower 8 MB Stock Structure**
   - The lower 8 MB (IFD / ME region `0x000000..0x7FFFFF`) of `8D3ZH.ROM` is byte-for-byte identical to [`bak/J9984301.bin`](bak/J9984301.bin).

</details>

<details>
<summary>📦 Click to expand: Directory File List & MD5 / SHA-256 Checksums</summary>

```text
Jingyue-X99-8D3-2.5G/
├─ 8D3ZH_8M.bin                       # Upper 8 MB pure BIOS region image (recommended for Windows -bios)
├─ 8D3ZH_DEF_8M.bin                   # Stock-default 8MB pure BIOS region (keeps stock defaults, legacy/non-GOP GPU compatible)
├─ 8D3ZH.ROM                          # Full 16 MB modded image (programmer / DOS full-chip flash)
├─ 8D3ZH_DEF.ROM                      # Stock-default 16MB full image (keeps stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_8D3_BIOS_ONLY.bat    # Windows Admin recommended: backup + flash 8MB BIOS region only
├─ FLASH_WINDOWS_8D3_FULL.bat         # Windows fallback: full 16MB flash
├─ X_8D3.bat / X_8D3_NOBACKUP.bat     # DOS / FreeDOS full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat          # Windows 11 one-click disable/restore for OS-level mcupdate_GenuineIntel.dll
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                          # Chinese documentation
├─ src/                               # Dual-socket companion driver source and build/pack scripts
│  ├─ J8d3MpAll.efi                   # Dual-socket Socket 1 sync driver (PE CheckSum 0x0000708D)
│  ├─ J8d3MpAll.c / chkstk.asm / pack_ffs.py / README.md
└─ bak/
   └─ J9984301.bin                    # JGINYUE stock J9984301 (2024-09-20) backup image (16MB)
```

| File | Size (Bytes) | MD5 | SHA-256 | Description |
| :--- | ---: | :--- | :--- | :--- |
| [`8D3ZH.ROM`](8D3ZH.ROM) | `16,777,216` | `da2ef6c2cad7a251c7979dee456033a4` | `8fc9ec720c8f8e032e6ebb66e3bc2b42efcd679b1724a1950a423271bf53ac6f` | Full 16 MB modded image (programmer / DOS full-chip flash) |
| [`8D3ZH_DEF.ROM`](8D3ZH_DEF.ROM) | `16,777,216` | `2770a541fad6407e0d14013a1d5dd272` | `bb6e8738127fdbf4f5d0c097c1ddba3b7dc16220bc66de8ccf1f7b51b2696758` | Stock-default 16MB full image (lower 8MB stock IFD/ME, stock defaults kept, legacy GPU compatible) |
| [`8D3ZH_8M.bin`](8D3ZH_8M.bin) | `8,388,608` | `892d32bfd5c26a6982738b6ad062cb79` | `2f58c116402eb76342539a419d349069867b7a8877cd729226f9ccf7f91c9137` | Upper 8 MB pure BIOS region image (recommended for Windows `-bios`) |
| [`8D3ZH_DEF_8M.bin`](8D3ZH_DEF_8M.bin) | `8,388,608` | `86003eec4e3bbf2c594f1cf25d4d2806` | `b9053691d215284ea3e95c393c720aa67a6300e9a6f56e600091c88276d6eea4` | Stock-default 8MB pure BIOS region (stock defaults kept, legacy/non-GOP GPU compatible) |
| [`bak/J9984301.bin`](bak/J9984301.bin) | `16,777,216` | `e824f4e33f5718364b96df0311179707` | `8ec1eb8f3868b6058e61ad06cf05fde2f40a7adde92aa0b84d4a8757d8f5a07e` | JGINYUE stock `J9984301` (2024-09-20) backup image |
| [`src/J8d3MpAll.efi`](src/J8d3MpAll.efi) | `7,680` | `4db194ba165200d679225c51da476f2a` | `7711455a6376ab7e4e3bfcfa613d212500a2d9b68632198c58bdefa1fb30eaed` | Dual-socket Socket 1 sync driver (PE CheckSum `0x0000708D`) |

**Bundled Scripts & Tools**:
- [`FLASH_WINDOWS_8D3_BIOS_ONLY.bat`](FLASH_WINDOWS_8D3_BIOS_ONLY.bat): **Windows Admin recommended** (backs up stock BIOS to `BACKUP_BIOS_PRE_8D3.BIN`, then flashes `8D3ZH_8M.bin` or `8D3ZH_DEF_8M.bin` only via `fptw64.exe -bios`, without touching ME/IFD).
- [`FLASH_WINDOWS_8D3_FULL.bat`](FLASH_WINDOWS_8D3_FULL.bat): Flashes the full 16 MB `8D3ZH.ROM` / `8D3ZH_DEF.ROM` under Windows (only applicable when ME/IFD is unlocked; prefer `_BIOS_ONLY` in general).
- [`X_8D3.bat`](X_8D3.bat) / [`X_8D3_NOBACKUP.bat`](X_8D3_NOBACKUP.bat): Flashes the 16 MB image under DOS / FreeDOS using JGINYUE's bundled `fpt.exe` + `fparts.txt`.
- [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat): One-click disable/restore for Windows 11 system-level `mcupdate_GenuineIntel.dll` (for `0x306F2` Haswell-EP turbo unlock use).

</details>
