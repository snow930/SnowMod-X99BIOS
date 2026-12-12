# HUANANZHI X99-TF V6.0 (Custom BIOS)

> **Supported Motherboard**: HUANANZHI X99-TF V6.0 (Intel C612, 16 MB SPI Flash, `$FID = HN368001`)  
> **Verification Status**: ⚠️ Untested on real hardware  
> **Quick Entry**: [📦 Download Release Flash Kit (X99-TF-V60-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/X99-TF-V60-flash-kit.zip) ｜ [Board Portal Page](https://snow930.github.io/boards/huananzhi-x99-tf-v6-0/) ｜ [中文说明](README.md)

Deeply customized based on the official HUANANZHI **X99-TF V6.0** BIOS `TFV60.bin` (2026-04-17, `$FID = HN368001`). Retains all V6.0 stock hardware features and native ReBAR while adding Chinese–English reference & annotation menus, dynamic E5 v3 all-core turbo unlock, 3-rail IA/CLR/SA undervolting (`A134C001` v5), and hidden overclocking/memory menu unlocks.

---

## ✨ What You Get After Flashing

- **E5 v3 Dynamic All-Core Turbo Unlock + E5 v4 Drop-In Support**: Precisely cleans `0x306F2` microcode while retaining `0x406F1` (rev `0x0B00002E`, Broadwell-EP E5 v4 production), automatically unlocks all-core turbo at boot (`0` = auto full turbo by default, or manually cap in the menu) and relaxes power limits, while automatically skipping turbo-multiplier unlocking on E5 v4 CPUs.
- **3-Rail Independent Undervolting + Hidden Menu Unlocks**: Built-in `A134C001` v5 engine (paired with the 3-site `PpmInitialize` patch to remove power-limit locks, identical to `X99-T8 V6.0`), supports independent Core (IA), Ring/Cache (CLR), and Uncore/System Agent (SA) undervolting (`-5 ~ -110 mV`, `5 mV` steps, starting at `0 mV`), and unlocks the hidden Xeon E5 `超频功能总开关` (`OverClocking Feature`), `页面策略 / 内存训练` (`Page Policy / Memory Training`), and `XE 倍频限制` (`XE Ratio Limit`) menus.
- **V6.0 Official Native Resizable BAR (No Tool Needed)**: Enables V6.0 `PciBus`'s native ReBAR engine (`Setup[0x42] Above 4G` / `Setup[0x43] Re-Size BAR`); the Sweet-Spot build (`TFZH_V60`) enables `Above 4G` and `Re-Size BAR 显存智取` (`Re-Size BAR Support`), disables CSM, and sets **`Storage / Video / Other PCI OpROM` all to `UEFI`** by default — working out of the box after clearing CMOS, with **no need to run `ReBarState.exe`**.
- **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items; includes a built-in homologous `SimSun 16px` bitmap font with **0 missing glyphs** across the entire firmware.
- **Retains V6.0 Stock Features + Win11 Bypass Script**: Preserves stock `DAF4BF89` SMBIOS static data (`HUANANZHI / X99-TF / V6.0 / HNZ-202604172026`) and motherboard DMI identifiers, keeps all V6.0 stock feature modules (TPM / SmartFan / RTC scheduled power-on / NVMe info page), and includes the Microsoft-signed Win11 24H2/25H2 microcode bypass script `WIN11_MCUPDATE_TOGGLE.bat`.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **⚠️ NEVER cross-flash with X99-TF V1/V2/V3!** Strictly for **HUANANZHI X99-TF V6.0** (`$FID = HN368001`, Intel C612, 16 MB SPI Flash). **X99-TF V6.0 has different hardware design from X99-TF V1.0 / V2.0 / V3.0 and MUST NOT be cross-flashed** (V6.0 cannot flash V1/V2/V3 firmware, and V1/V2/V3 cannot flash this V6.0 firmware — including the `_DEF` variant in this folder); cross-flashing will cause no-POST or non-working devices.
> 2. **Verify Motherboard Model & Untested Notice**: Currently **⚠️ Untested on real hardware**; although all low-level checks have passed (first 8MB byte-for-byte identical to stock, all FV/FFS checksums `PASS`, `0x306F2` removed with `FIT` / `MPDT` intact), always verify your board silkscreen says `X99-TF V6.0` with a 16 MB SPI Flash and make a backup before flashing.
> 3. **Choose Carefully Between `[1]` Sweet-Spot Default and `[2]` Stock-Defaults (`_DEF`) When Flashing**:
>    - **`[1]` Sweet-Spot Default** (`TFZH_V60_8M.bin` / `TFZH_V60.ROM`, best for most users): Enables the OC master switch, C2 Package limit (C3/C6 disabled), pure UEFI (CSM off, `Storage / Video / Other PCI OpROM = UEFI`), and native ReBAR by default — ideal for mainstream GPUs with UEFI GOP support from the last decade.
>    - **`[2]` Stock-Defaults Variant** (`TFZH_V60_DEF_8M.bin` / `TFZH_V60_DEF.ROM`, for legacy/non-GOP display cards): Retains 100% of modded features while restoring stock default settings (**CSM enabled, `Legacy` OpROM, Above 4G/ReBAR disabled by default**), preventing black screens on older GPUs.
> 4. **Strongly Prefer Flashing Only the 8MB BIOS Region**: Use [`FLASH_WINDOWS_TF_V60_BIOS_ONLY.bat`](FLASH_WINDOWS_TF_V60_BIOS_ONLY.bat) first (flashes only the latter 8MB BIOS region, leaving stock IFD/ME untouched, with automatic backup and `fc /b` read-back verification) — safer and easier to roll back than a full-chip write; only use [`FLASH_WINDOWS_TF_V60_FULL.bat`](FLASH_WINDOWS_TF_V60_FULL.bat) if you specifically need a full 16MB write.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: Back Up & Flash Firmware

1. **Windows Method (8MB BIOS-only recommended)**: Place `Huananzhi-X99-TF-V6.0` in a **short ASCII-only path** (e.g., `D:\TF_V60\`), right-click [`FLASH_WINDOWS_TF_V60_BIOS_ONLY.bat`](FLASH_WINDOWS_TF_V60_BIOS_ONLY.bat) → **Run as administrator**, choose `[1]` (Sweet-Spot Default) or `[2]` (Stock-Defaults), and press `Y` when FPT prompts for confirmation.
   - The script automatically backs up the current 8MB BIOS as `BACKUP_BIOS_PRE_TFV60.BIN` and flashes `TFZH_V60_8M.bin` (or `_DEF_8M.bin`).
   - If a full 16MB flash is needed, run [`FLASH_WINDOWS_TF_V60_FULL.bat`](FLASH_WINDOWS_TF_V60_FULL.bat) (flashes `TFZH_V60.ROM`, backup saved as `BACKUP_PRE_TFV60.BIN`); under DOS, boot into FreeDOS and run [`X_TF_V60.bat`](X_TF_V60.bat), pressing `Y`.
2. **FPT Error Notes**: If `Error 280` appears (ME/descriptor region locked), that is normal hardware protection — use `*_BIOS_ONLY.bat` to flash only the 8MB BIOS region; if `PCH 0x...` read failure occurs, verify the "BIOS write-protect jumper / switch" is off and retry.

### Step 2: Clear CMOS & Tune Parameters as Needed

1. After flashing, power off, unplug power, and clear CMOS, or enter BIOS and press **`F3`** (Load Optimized Defaults) followed by **`F4`** (Save & Reboot).
2. The OC switch, `Above 4G`, `Re-Size BAR`, `CSM Off`, `OpROM = UEFI`, and `C2` Package limit are now active by default (voltage offsets start safely at `0 mV`). To undervolt and reduce temps further, go to **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and refer to the table below (start conservatively especially with high-capacity / multi-channel RAM):

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Setting | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Master switch for dynamic turbo unlock and voltage tuning; disable to restore stock behavior in one click |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or `36` | `0` automatically unlocks max all-core turbo; enter a manual cap to cool sustained full loads |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / `[-]` | Start stress-testing from `-50 mV` and step down gradually |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` or `29` (default `0`=30) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / `[-]` | Leave extra headroom to avoid WHEA errors from excessive undervolting |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Probes `0x80000310` before applying; safely skipped if fused/disabled on retail stepping (`-5 ~ -110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C6 报告` (`CPU C State Control → Package C State limit / CPU C6 report`) | `C2 状态` / `禁用` (`C2` / `Disabled`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **Check the offset sign carefully: `偏移符号` (`Offset Prefix`) MUST be `[-]` (negative undervolt)!**  
> This `A134C001` v5 engine supports `-5 ~ -110 mV` (`5 mV` steps); if `偏移符号` is left at `[+]`, that voltage offset has no effect.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Safe Bypass

1. Once in Windows, double-click [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) and press `Y` to enable the Microsoft-signed microcode bypass (**NEVER delete `System32\mcupdate_GenuineIntel.dll` directly**, or Win11 24H2/25H2 will trigger an automatic repair boot loop).
2. This build uses V6.0 native ReBAR, so **no need to run `ReBarState.exe`**. Reboot and verify all-core turbo, independent negative offsets, and Resizable BAR in HWiNFO / CPU-Z / GPU-Z.

---

## ❓ FAQ & Rollback

**Q: What if I get a black screen, cannot enter BIOS, or get no display on an older GPU after flashing?**  
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy display card without UEFI GOP support, choose `[2]` Stock-Defaults (`TFZH_V60_DEF_8M.bin`) in the flash script, or swap in a UEFI-capable GPU to enter BIOS and enable CSM.

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) in BIOS after flashing;
2. Whether `Above 4G Decoding` (`大于 4G 地址解码`) and `Re-Size BAR Support` (`Re-Size BAR 显存智取`) are `Enabled`, `CSM` is `Disabled`, and `Storage / Video / Other PCI OpROM` are set to `UEFI` in BIOS;
3. Whether your OS boots from a GPT partition in UEFI mode, and whether your GPU hardware and driver support ReBAR. This build requires no `ReBarState.exe`.

**Q: How do I roll back to my pre-flash BIOS or the stock factory image?**  
A:
- **Roll back to pre-flash BIOS**: Open an elevated terminal in the kit directory and run the following command to restore the auto-generated 8MB backup:
  ```bat
  fptw64.exe -f BACKUP_BIOS_PRE_TFV60.BIN -bios
  ```
- **Roll back to stock factory image**: Copy the official stock 16MB image [`bak/TFV60.bin`](bak/TFV60.bin) in this directory to the current directory and run:
  ```bat
  fptw64.exe -f TFV60.bin
  ```
- **Restore original Windows microcode**: Run [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) and press `R` to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized following the [X99-TF V3R Mod](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) architecture based on the official HUANANZHI **X99-TF V6.0** BIOS `TFV60.bin` (2026-04-17, `$FID = HN368001`):

1. **Stock Base + Full Preservation of `X99-TF V6.0` Hardware & DMI Identifiers**:
   - The first 8 MB (Flash Descriptor / IFD + Intel ME) of `TFZH_V60.ROM` is **byte-for-byte identical** to official stock `TFV60.bin` (verified), and `TFZH_V60_8M.bin` strictly equals `TFZH_V60.ROM[0x800000:]`;
   - The latter 8 MB BIOS region preserves official `DAF4BF89` SMBIOS static data (`HUANANZHI / X99-TF / V6.0 / HNZ-202604172026`, verified byte-for-byte identical to stock); low-level hardware identification per firmware inspection: **HUANANZHI / X99-TF / V6.0 / HN368001**, Intel **C612** chipset, **16 MB SPI Flash**;
   - Bundles the official X99-TF V6.0 `fparts.txt` (covering `W25Q128`, `EN25QX128A`, `FM25W128`, `XM25QH128D`, `GD25Q128E`, and other 16 MB SPI chips).
2. **`A134C001` v5 Fully Dynamic Menu-Linked Turbo Unlock & 3-Rail Independent Undervolt Engine**:
   - Fully relocated for V6.0's `IntelSetup` struct (`DataSize = 0x17A4`, `OverClocking Feature = 0x15F8`, `Core Max OC Ratio = 0x161A`, `Core Voltage Offset = 0x161E/0x1620`, `CLR Max OC Ratio = 0x1655`, `CLR Voltage Offset = 0x1659/0x165B`, `CLR Min Ratio = 0x1780`, `Overclocking Lock = 0x13B6`);
   - Applied the 3-site safety patch to `PpmInitialize` (`sigB`) with PE `CheckSum` recalculated, preventing `ExitPmAuth` power-limit lockouts and CSR overwrites so `A134C001` v5's `MSR 0x610` RMW + PCU CSR `0x0A0040E8/EC` settings take effect reliably (⚠️ untested on real hardware);
   - **Master Gate**: Bound to `超频功能总开关` (`OverClocking Feature`, default `启用`/`Enabled`); set to `禁用` (`Disabled`) to skip all voltage and turbo modifications in one click;
   - **3-Rail Independent Undervolt (IA / CLR / SA)**: Dynamically reads Core / Ring / SA offset settings and writes independently to `MSR 0x150` Plane 0 / Plane 2 / Plane 3 (Domain 3 probes `0x80000310` before writing `0x80000311`, supporting `-5 ~ -110 mV`, `5 mV` steps, safe `0 mV` default);
   - **SDM-Standard Hardware Check**: Strictly follows `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)`, executing Haswell-EP all-core turbo unlock only when `CPUID == 0x306F2` and `MSR 0x8B == 0`; automatically skips multiplier unlock on E5 v4 or microcode-loaded CPUs;
   - **IFR PL1/PL2 Power Limit Sync**: Reads IFR-configured PL1/PL2 (disabled falls back to `205W / 230W`, upper-clamped with `PL2 >= PL1` enforced) and writes to `MSR 0x610` and PCU CSR.
3. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In)**:
   - Completely removes `0x306F2` (Haswell-EP production microcode) from the microcode FFS and FIT table while fully retaining `0x306F1`, `0x406F0`, and **`0x406F1` rev `0x0B00002E` (Broadwell-EP E5 v4 production)**; remaining entries are compacted forward with `FIT` Type `0x01` pointers updated in sync, and **`MPDT` is fully preserved**;
   - `x99_rom_inspect.py verify` all checks `PASS`: first 8 MB byte-for-byte parity, 8M slice parity, 3 top-level FVs & all FFS checksums valid, `FIT` pointers valid, and `0x306F2` removed.
4. **Official Native Resizable BAR (No `ReBarState.exe`)**:
   - Enables V6.0 `PciBus`'s built-in PCIe Extended Capability `0x15` native ReBAR engine, with `Setup` variables `Above 4G Decoding = 0x42` and `Re-Size BAR Support = 0x43` (neither has `SUPPRESS_IF` gating);
   - **Sweet-Spot `TFZH_V60`**: Enables `Above 4G` and `Re-Size BAR`, disables `CSM Support`, and sets **`Storage / Video / Other PCI OpROM` all to `UEFI`** (pure UEFI boot chain to avoid Legacy OpROMs occupying ReBAR resources);
   - **Stock-Defaults `TFZH_V60_DEF`**: Restores all defaults above back to stock (`CSM Enabled`, `Legacy OpROM`, `Above 4G / ReBAR Disabled`) so legacy non-GOP GPUs can display.
5. **`SnowMod-X99BIOS` 3-Layer Branding (Preserves Stock DMI Base)**:
   - Injected `SnowModBrandDxe` (GUID `5A90D301-99B1-4C53-A100-536E6F774D6F`, updates Type 0 / 1 / 2 / 11 at `ReadyToBoot`): verified firmware strings are `SnowMod-X99BIOS (AMI)`, `SnowMod-TF-V60`, `X99-TF (SnowMod-X99BIOS)`, `V6.0 / SnowMod-TF`, and first OEM string `SnowMod-X99BIOS | Build: SnowMod-TF-V60 | https://github.com/snow930/SnowMod-X99BIOS`;
   - Verified `AMITSE` top/bottom header strings replaced with `SnowMod-X99BIOS | Aptio V %x.%02x.%04x (C) %04x AMI` and `SnowMod-X99BIOS | Aptio Setup Utility (C) %04x AMI` (format placeholders intact);
   - Stock `DAF4BF89` SMBIOS static data module (`size = 0x3F1`) is **preserved byte-for-byte**, leaving the board vendor/model DMI base untouched.
6. **Chinese–English Reference & Annotation Menus + Homologous 16px Bitmap Font**:
   - Fully localized `Setup`, `PlatformSetup` (`IntelRCSetup`), and `AMITSE`, with `[Original English Name]` pinned on the first line of the right-pane Help plus `[本固件]` effective behavior notes;
   - Embeds the homologous `SimSun 16px` 1bpp bitmap font with **0 missing glyphs** across the entire firmware (build check `missing_glyphs == 0`).
7. **Full 4-Store Out-of-the-Box Default Sync** (`FV_NVRAM`, `9221315B`, `FE612B72 ($SPF)`, and `Setup`/`Platform` IFR):
   - `OverClocking Feature = Enabled`, `Overclocking Lock = Disable`
   - `CPU C State = Enable`, `Package C State limit = C2 state`, `CPU C3/C6 report = Disable`
   - `Above 4G Decoding = Enabled`, `Re-Size BAR Support = Enabled`, `CSM Support = Disabled`, `Storage / Video / Other PCI OpROM = UEFI` (Sweet-Spot only)
   - `ACPI Sleep State (S3) = Disabled`
   - Retains and defaults `PCH DMI ASPM = Disabled`, `PCIe Root Port 1~8 L1 Substates = Disabled`, and `MemTest = Disabled`.
8. **Hidden OC & Memory Menu Unlocks (`Platform` IFR)**:
   - Removes `SUPPRESS_IF` hiding restriction under non-K Xeon E5 CPUs for **`超频功能总开关` (`OverClocking Feature`)** (`OverclockingSupport == 0 → 0xFF`), ensuring Xeon CPUs can directly access Core/Ring multiplier and voltage menus under `Intel 平台设置`;
   - Also removes hiding restrictions for **`页面策略 / 内存训练` (`Page Policy / Memory Training`)** and **`XE 倍频限制` (`XE Ratio Limit`, Form `0x0381`)**, and opens `内存时序与电压手动调节` (`Memory Timings & Voltage Override`, Form `0x0081`).
9. **Windows 11 24H2 / 25H2 Microsoft-Signed Microcode Safe Bypass (`WIN11_MCUPDATE_TOGGLE.bat`)**:
   - Replaces `mcupdate_GenuineIntel.dll` in place with Microsoft's native WHQL-signed `mcupdate_AuthenticAMD.dll` (with automatic dual backup and `TrustedInstaller` ACL restoration), avoiding the automatic repair loop caused by deleting or renaming directly.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
Huananzhi-X99-TF-V6.0/
├─ TFZH_V60_8M.bin                    # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ TFZH_V60_DEF_8M.bin                # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ TFZH_V60.ROM                       # 16MB full image (official TFV60 IFD/ME + modded BIOS region)
├─ TFZH_V60_DEF.ROM                   # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ FLASH_WINDOWS_TF_V60_BIOS_ONLY.bat # Windows primary: auto UAC elevation + backup + 8MB BIOS-only flash + fc /b verify
├─ FLASH_WINDOWS_TF_V60_FULL.bat      # Windows alternative: auto UAC elevation + backup + full 16MB flash + fc /b verify
├─ X_TF_V60.bat / X_TF_V60_NOBACKUP.bat # DOS: full 16MB flash scripts (optional backup)
├─ WIN11_MCUPDATE_TOGGLE.bat          # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                          # Chinese documentation
└─ bak/
   └─ TFV60.bin                       # Official stock X99-TF V6.0 (2026-04-17) default BIOS backup
```

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`TFZH_V60.ROM`** | 16,777,216 | `ab538179df065bc746d2518f96856753` | `a0375bb56494347a21158abbb8c05e4a0951ee2f5837bbe64843a16abd9f81aa` |
| **`TFZH_V60_8M.bin`** | 8,388,608 | `1b6a29fcbd593807f2eaa3a2878e382e` | `1896c15d69813fcbb1d76f6f5c9568931b8e3bd248ee829aeb98a86abd55d1c3` |
| **`TFZH_V60_DEF.ROM`** | 16,777,216 | `7e2679b49cb789129717f95785284524` | `09e3002665450dbbb973bf8baf98785f7b16594b4c13661c9a3a1fee76cb7826` |
| **`TFZH_V60_DEF_8M.bin`** | 8,388,608 | `55ffd8d9fd18497cd7081b203d68cf49` | `ad7bc9aee28a07e2fb64397a4dd441a3c608bca237de3e754dae4b0377f3de21` |
| `bak/TFV60.bin` | 16,777,216 | `e2548f8e26887df3bce619cd26a44cf2` | `ed70ab6b5318c7c030ef6600974a3f5768cff0d344ee4f3b102f14126d36a6c2` |

> Verification command (Windows PowerShell): `Get-FileHash .\TFZH_V60_8M.bin -Algorithm SHA256`. Verify that the MD5 / SHA-256 of `*_8M.bin` matches the table above before flashing.

</details>
