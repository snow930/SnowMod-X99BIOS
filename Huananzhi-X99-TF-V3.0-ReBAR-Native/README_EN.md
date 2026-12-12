# HUANANZHI X99-TF V3R (V3.0 Stable Base + Native V6.0 ReBAR + Stability Defaults)

> 中文说明: [README.md](README.md)  
> **Naming**: this directory `Huananzhi-X99-TF-V3.0-ReBAR-Native/` is **`V3R`** (V3 + ReBAR Native); image files are `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`.

> [!IMPORTANT]
> **Scope: port only V6's most useful Native ReBAR, leave everything else (relative to this repo's modded `V3.0`) untouched**  
> The original plan was to build a version on the V6.0 base compatible with legacy V3.0 TF boards, but testing showed far too many pitfalls and a much larger change surface than expected, with poor return on investment, so **that route was dropped**.  
> This build therefore **ports only V6's most useful feature, Native ReBAR**, and keeps the long-term hardware-proven `V3.0` base intact. The goal is **out-of-the-box operation**: after flashing, `Load Optimized Defaults` turns ReBAR on automatically with **no `ReBarState.exe`**, and afterwards you **only adjust voltage offsets as needed** — everything else stays at default. Here the `V3.0` base means **this repository's Chinese–English reference-and-annotation modded `V3.0`** (already carrying localization / all-core OC unlock / IA·CLR voltage offsets / ReBAR), not the factory original.

> [!WARNING]
> **Mind the offset sign: `Offset Prefix` must be `-` (negative); positive values do nothing**  
> Now upgraded to **SnowMod v5**: IA / CLR / SA `Offset Prefix` **defaults to `[-]`** (`5–110 mV`, `5 mV` steps; positive `+` values are ignored by the engine so no undervolt is applied).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

**`V3R`** builds directly on top of the hardware-proven classic V3.0 modded BIOS: it keeps V3.0's rock-solid LAN, NVMe, and NCT5532D Super I/O fan/temperature stack completely intact, while transplanting **V6.0's Native Resizable BAR `PciBus` engine** and **PCIe/memory stability defaults**, and removing the external `ReBarDxe` module so **`ReBarState.exe` is no longer needed even after clearing CMOS**.

> [!CAUTION]
> **Flashing Risk: Strictly for `HUANANZHI X99-TF V3.0` (and legacy `V1` / `V2` per community practice, 16 MB SPI Flash) — Do NOT cross-flash onto `V6.0` hardware or other models**
> - **Verify PCB Revision**: Built on `TFV30JX` and hardware-verified on `X99-TF V3.0`. Per established community practice, legacy `X99-TF V1` and `V2` boards can also flash V3-series BIOS images (including `V3R`), whereas **none of V1 / V2 / V3 can flash `V6.0` BIOS**. Flashing even the 8 MB `-bios` region onto a newer `V6.0` board or a different X99 model can cause LAN/sensor loss or a no-POST brick due to VRM PWM, clock generator, or IFD layout differences.
> - **Clear CMOS After Cross-Version Flashing**: If upgrading from an older modded BIOS (especially legacy builds with external `ReBarDxe`), you **must** clear CMOS or press `F9` (`Load Optimized Defaults`) in BIOS after flashing to purge stale NVRAM variables, or Native ReBAR and voltage offsets may misbehave.
> - **Prefer 8 MB Region Flash**: Use [`FLASH_WINDOWS_V3R_BIOS_ONLY.bat`](FLASH_WINDOWS_V3R_BIOS_ONLY.bat) (includes SMBIOS board pre-check, 8 MB partition size guard, and read-back verification). To roll back to the stock BIOS at any time, copy [`bak/TFV30JX.bin`](bak/TFV30JX.bin) to the kit root and run `fptw64.exe -f TFV30JX.bin`.


> **Stock-Defaults Variant (`TFZH_V3R_DEF_8M.bin` / `TFZH_V3R_DEF.ROM`)**: Keeps 100% of modded features (Chinese–English reference & annotation UI + SimSun 16px font, `A134C001` turbo/undervolt, `0x306F2` microcode cleanup, native ReBAR, hidden menu unlocks) while **restoring all 4 default storages to stock `bak/` defaults** (CSM Enabled, Above 4G/ReBAR Disabled, etc.). Use this if an older GPU without UEFI GOP fails to display with CSM disabled. Both Windows and DOS flash scripts offer interactive variant selection.

---

## Real-Hardware Screenshots

All 8 shots below were taken on a real **HUANANZHI X99-TF V3.0** running the **`V3R`** image: the BIOS photos were auto-located to the panel's inner black-bezel edge and perspective-corrected (then downscaled to 1920 px wide), while the GPU-Z capture is kept at native size so the small text stays legible.

![Main Menu](screenshots/01-main-menu.jpg)
*Main page (initial hardware capture): in the current build, `项目版本` shows `V3.0-ReBAR-Native`, `固件版本` shows the `V3R` repository creation date `2026-11-29`, and the stock `构建日期和时间` row (`06/06/2022 23:58:08`) is individually hidden via `SUPPRESS_IF` to avoid confusion; `[System Language]` and the GitHub URL stay pinned in the right pane*

| | |
| :---: | :---: |
| ![PCI Subsystem Settings](screenshots/02-pci-subsystem-rebar.jpg)<br>**Advanced → PCI Subsystem Settings**: `大于 4G 地址解码` enabled by default, with the new dedicated `显存智取支持 (ReBAR)` switch right below it (`[Re-Size BAR Support]` help on the right) | ![Intel Platform Setup](screenshots/03-intel-platform-setup.jpg)<br>**Intel Platform Setup (`IntelRCSetup`)**: Processor / Memory / IIO / PCH entries, cursor resting on `超频功能总开关` (`[OverClocking Feature]`) |
| ![Core Voltage Offset](screenshots/04-core-voltage-offset.jpg)<br>**Processor Core (Core)**: the `核心电压偏移` item, with `[Core Voltage Offset]` help stating the `-20 ~ -110 mV` range and `5 mV` step | ![CLR Voltage Offset](screenshots/05-clr-voltage-offset.jpg)<br>**CLR / Ring**: the `环形总线电压偏移` item; `[CLR Voltage Offset]` help notes it is issued via OC Mailbox to `MSR 0x150` Plane 2 |
| ![Core Voltage Offset set to 65 mV](screenshots/06-core-voltage-offset-65mv.jpg)<br>**Core offset in practice**: offset `65` with sign `[-]` = `-65 mV` on the IA plane (the sweet spot for 4-channel 128 GB kits) | ![CLR Max OC Ratio](screenshots/07-clr-max-oc-ratio.jpg)<br>**CLR Max OC Ratio**: `0` auto-tracks the fuse ceiling (`30x`); the help explains manual `12–38` capping and the `MSR 0x620` write |

### Verified in Windows: Resizable BAR is active

<img src="screenshots/08-gpuz-rebar-enabled.png" alt="GPU-Z confirms Resizable BAR is enabled" width="470">

*GPU-Z (TechPowerUp GPU-Z 2.71.0, AMD Radeon RX 7900 XT) reports `PCI-Express Resizable BAR` as **Enabled**, with every `Resizable BAR Requirements` row at **Yes**: `GPU Hardware Support`, `Above 4G Decode enabled in BIOS`, `Resizable BAR enabled in BIOS`, `CSM disabled`, `Boot from GPT`, `64-Bit Operating System`, `Windows running in UEFI Mode`, and `Graphics Driver Support`; `BAR0` is expanded to `32768 MB`. This is exactly what the `Above 4G` + `CSM Off` + native ReBAR defaults deliver — and **`ReBarState.exe` was never run**.

## 1. What Changed vs. Classic V3.0

1. **Untouched Proven V3.0 Hardware Stack**:
   - Identical V3.0 IFD + ME (`0x000000..0x7FFFFF`) and `FV_BB` (`0xD90000..0x1000000`);
   - Keeps **2021/04/30 Realtek UEFI UNDI (`8D59EBC8`)** (boots cleanly with Ethernet cable plugged in + Above 4G + ReBAR + CSM Off);
   - Keeps **`NCT5532D` Super I/O telemetry** (`NCT5532DPeiInit` / `SioDxeInit` / `SBPEI`, full temperature & FanControl PWM support);
   - Keeps full **NVMe stack** (`Nvme` + `NvmeSmm` + `NvmeDynamicSetup`), newer E5 v4 microcode (`0x406F1 rev 0x0B000038`), **SnowMod v5.1 `A134C001` + PEI S3 Restorer `A134S3Pei`** (IA/CLR/SA 3-domain `5–110 mV` undervolt with `[-]` default prefix, IFR PL1/PL2 priority + `205W/230W` fallback + **PL1 `Tau` time window `0–56 s` (`0x13B8`)** + **direct `SVID Support` (`0x168D`) OC Mailbox `0x13` control** + PCU CSR `0x0A0040E8/EC` sync + `PpmInitialize` 3-site bypass + **XIP 32-bit `A134S3Pei` in `FV[2]` restoring turbo/undervolt/PL/SVID on S3 resume before `OC_LOCK`**; `SnowModBrandDxe` updated to `SnowMod-TF-V3R-v5.1`; `ACPI Sleep State` enabled as `S3` out-of-the-box on sweetspot), and the Chinese–English reference & annotation UI + `SimSun 16px` font (0 missing glyphs).
2. **Transplanted V6.0 Native Resizable BAR (`PciBus` `3C1DE39F`) + Dedicated BIOS Switch**:
   - Extracted from stock `TFV60.bin` and relocated to V3.0's `IntelSetup` (`6091 B`) and `Setup` (`83 B`) layouts;
   - **New independent BIOS switch `显存智取支持 (ReBAR)` / `Re-Size BAR Support`** under `Advanced → PCI Subsystem Settings`, placed directly below `大于 4G 地址解码` (`Above 4G Decoding`), default `Enabled`, stored at `Setup+0x20`. ReBAR only takes effect when `Above 4G Decoding` is also enabled;
   - The switch reuses the previously unused `BME DMA 缓解` (`BME DMA Mitigation`) item; `BME DMA` is now hardwired to disabled (identical to its previous default behaviour);
   - Removed `ReBarDxe` (`A8EE1777`): **no need to run `ReBarState.exe` after clearing CMOS**.
3. **4-Store Synced V6.0 Stability Defaults** (`FV0 NVAR`, `9221315B`, `FE612B72 $SPF`, `ABBCE13D IFR`):
   - `PCH DMI ASPM = Disabled` (`IntelSetup+0x01B5 = 0`)
   - `PCIe Root Port 1~8 L1 Substates = Disabled` (`IntelSetup+0x0281..0x0288 = 0`)
   - `MemTest = Disable` (`IntelSetup+0x11EF = 0`)
   - `Command Timing = Auto` (`IntelSetup+0x1245 = 0`)
   - All existing V3.0 OC/C-state/CSM/Above4G defaults remain preserved.
4. **Main-Page Identity Indicators**
   - `项目版本` (`0x0014`): `V3.0-ReBAR-Native` (17 chars; identifies the modded release);
   - `固件版本` (`0x0303`, dedicated HII token): `2026-11-29` (10 chars; `V3R` repository creation date, date-only);
   - `构建日期和时间` (`0x0015`): individually hidden in `Setup` IFR using `SUPPRESS_IF` + `TRUE` (`0a82 4602 ... 2902`, matching how `Core Version` and `Compliancy` are hidden), so the stock `06/06/2022 23:58:08` base date no longer conflicts visually with `固件版本: 2026-11-29` (while `$FID`/`$SGN$`/SMBIOS remain untouched);
   - `BIOS 厂商` value: left as the `Setup` runtime string `American Megatrends`;
   - Setup root form help: `BIOS 系统设置主界面。` + `GitHub 项目地址：github.com/snow930/X99-TF-Bilingual-Modded-BIOS`;
   - **Visible on the Main page**: `固件版本` uses the *same* native two-column static text control (`EFI_IFR_TEXT_OP`) as the stock rows, so alignment, font, and non-selectable behaviour are identical; the GitHub URL is moved into the right-hand help pane:

     | Position | Text | Note |
     |---|---|---|
     | `项目版本` | `V3.0-ReBAR-Native` | Token `0x0014` (not overwritten at runtime by `Setup`) |
     | Below `访问级别` | `固件版本` / `2026-11-29` | Native two-column text row using dedicated token `0x0303` |
     | Right help pane (`System Language` help) | `[System Language]` + `选择 BIOS 界面默认显示语言。` + `GitHub 项目地址：` + wrapped URL | Cursor defaults to `System Language` at boot, so this pane is always visible |

   - The URL is manually wrapped as `github.com/snow930/` + `X99-TF-Bilingual-Modded-BIOS` to match the help-pane width and avoid UEFI hard-wrapping mid-token;
   - All characters hit the `AMITSE` font (`958` glyphs, **0 missing glyphs**), no DMI/SMBIOS involvement, and the first 8 MB stays byte-identical to stock.

### Main-Page Runtime Behavior Notes

| Item | Behavior in `TFZH_V3R.ROM` |
|---|---|
| `BIOS 厂商` | `Setup` DXE runtime code overwrites token `0x000D` with `American Megatrends` |
| `构建日期和时间` | Suppressed in `Setup` IFR (`SUPPRESS_IF` + `TRUE`); underlying `$FID`/`$SGN$`/SMBIOS dates remain stock |
| `项目版本` | Bound to token `0x0014` (runtime overwrites `0x0013` instead), displaying `V3.0-ReBAR-Native` |
| `固件版本` | Bound to dedicated token `0x0303`, displaying `2026-11-29` |
| `访问级别` | `管理员` (as expected) |

---

> ✅ **Hardware-verified**: flashed and validated on a real HUANANZHI X99-TF V3.0 board — **Resizable BAR is enabled automatically at boot** with no `ReBarState.exe` required; V3.0 UNDI LAN, NVMe, and NCT5532D fan/temperature telemetry all work normally. **SnowMod v5** verified in Windows with diagnostic `TFV3RA134Dg = 0x000013BE` (IA/CLR/SA undervolt, `MSR 0x610` + PCU CSR `0x0A0040E8/EC` sync, all-core turbo, and `OC_LOCK` all active with no lock bit set).

---

## 2. Checksums

| File | Size (Bytes) | MD5 |
|---|---:|---|
| **`TFZH_V3R.ROM`** | 16,777,216 | `9f315313c3570bd8d7df3fa631a2766d` |
| **`TFZH_V3R_DEF.ROM`** | 16,777,216 | `0913341b9ef53db20fedb62332a811ff` |
| **`TFZH_V3R_8M.bin`** | 8,388,608 | `d90ce8f48082a1aad7d8c6a30fa548d2` |
| **`TFZH_V3R_DEF_8M.bin`** | 8,388,608 | `f4f1a92fe5a892ed73cbb072c813999e` |
| [`bak/TFV30JX.bin`](bak/TFV30JX.bin) | 16,777,216 | `e874c4531a47c5202b715ea670d763e2` |

- `TFZH_V3R.ROM` SHA-256: `867b4fe9906f91f56234d883e88083640dec62266b2dcdb69c6276a2db31f5ed`
- `TFZH_V3R_8M.bin` SHA-256: `9885daa11e6f1e8d5864ae29c5d3dc074c7c6701780fa762afccd52ca566ffc2`
- `TFZH_V3R_DEF_8M.bin` SHA-256: `0b36cce97f49756ea9706b5c0f4100e5e8217ac697e8e08dbdfab5ea4971229e`
- `TFZH_V3R_DEF.ROM` SHA-256: `965bde4e06030f5d77f3ffb0dbde81c57c677cca7cf4e4e3c19988d21405123e`
- [`bak/TFV30JX.bin`](bak/TFV30JX.bin) SHA-256: `8a83a33eb4ec383c0a5c2342b1851638e137b5935679630c7e03e18a9d96e4d5`

---

## 3. Quick Start

1. **Flash 8 MB BIOS Region**: Right-click [`FLASH_WINDOWS_V3R_BIOS_ONLY.bat`](FLASH_WINDOWS_V3R_BIOS_ONLY.bat) → **Run as administrator** (backs up current BIOS region to `BACKUP_BIOS_PRE_V3R.BIN` and flashes `TFZH_V3R_8M.bin`; press `Y` when prompted).
2. **Clear CMOS / Load Defaults**: Clear CMOS or load optimized defaults in BIOS, then re-apply your preferred IA/CLR voltage offsets and ratios under `Intel 平台设置` (**`Offset Prefix` must be `-`: positive values are ignored**; e.g. IA `-50 ~ -65 mV`, CLR `-35 ~ -45 mV`, `5 mV` steps).
3. **Win11 Bypass & Verify**: Run [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) if not already enabled; **do not run `ReBarState.exe`** — reboot and verify Native Resizable BAR (`Enabled` in GPU-Z) and full fan/temperature sensors.
