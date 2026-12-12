# Angxun X99-DD31 V1.1 Dual-Socket (Custom BIOS)

> **Supported Board**: Angxun X99-DD31 V1.1 Dual-Socket (16 MB SPI Flash) ｜ **Verification Status**: ✅ Community-tested  
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/X99-DD31-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from Angxun's official **X99-DD31 V1.1** "High-Benchmark Cross-Flash" BIOS [`bak/X9D31005.bin`](bak/X9D31005.bin) (`2026-01-23`) following the [X99-TF V3R Mod](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) architecture. Completely preserves factory IFD/ME, high-benchmark factory tuning parameters, boot LOGO, and TPM 1.2/2.0 stack. Community-verified on real hardware with **dual Xeon E5-2696 v3** CPUs (all-core 3.6 GHz + `-70 mV` undervolt stable on both sockets).

---

## ✨ What Does This Flash Bring?

- **Player-Focused Chinese–English Reference & Annotation UI**: Concise professional Chinese in the left pane; the right pane pins `[Original English Name]` on the top line, with practical `[本固件]` ("This Firmware") notes on key items. Embeds the same-lineage `SimSun 16px` bitmap font with 0 missing glyphs across the firmware.
- **Dual-Socket Full-Dynamic E5 v3 Turbo Unlock + Independent IA/CLR Undervolting**: Built-in `A134C001` main engine and `Dd31MpAll` dual-socket companion driver automatically sync core turbo, power limits, and independent IA/CLR negative voltage offsets (`20–110 mV`) across both CPUs when two CPUs are installed; automatically skips remote sync on single-CPU setups, and retains undervolting while skipping multiplier unlock on E5 v4 CPUs.
- **Official Native Resizable BAR**: Stock `PciBus` already supports ReBAR natively; the firmware enables `Above 4G` and `Resizable BAR` while disabling `CSM` by default. No `ReBarState.exe` needed, and it survives CMOS clears.
- **Out-of-the-Box Stability Tuning**: Master OC switch enabled and voltage offsets set to `0 mV` by default for zero-risk startup; Package C-State limited to `C2` with `C3/C6` disabled to prevent low-load droop freezes; hidden OC and memory menus unlocked. Includes a Stock-Defaults edition image for legacy GPUs without GOP.
- **Win11 24H2/25H2 Microcode Safe Bypass**: Bundled with `WIN11_MCUPDATE_TOGGLE.bat`, using a Microsoft WHQL-signed placeholder replacement to avoid Automatic Repair boot loops caused by deleting system files directly.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Hardware Specs**: Confirm your board is **Angxun X99-DD31 V1.1 Dual-Socket (16 MB SPI Flash)** before flashing. Never blind-flash across different board revisions.
> 3. **Prefer Flashing Only the 8 MB BIOS Region**: Preferentially run **`FLASH_WINDOWS_DD31_BIOS_ONLY.bat`** (automatically backs up the original BIOS to `BACKUP_BIOS_PRE_DD31.BIN`), leaving factory IFD/ME and NIC MAC untouched for lower risk and easy rollback.

---

## 🚀 3-Step Flashing & Setup

### Step 1: One-Click Flash (Windows)

1. Place the extracted `Angxun-X99-DD31-V1.1` folder in a **short ASCII-only path** (e.g., `D:\DD31\`).
2. Right-click **`FLASH_WINDOWS_DD31_BIOS_ONLY.bat`** → **Run as administrator** (the script automatically backs up `BACKUP_BIOS_PRE_DD31.BIN`).
3. Enter **`1`** (Sweet-Spot edition `DD31ZH_8M.bin`) or **`2`** (Stock-Defaults edition `DD31ZH_DEF_8M.bin`) when prompted, press **`Y`** when FPT asks for confirmation, and wait for completion.

> **Alternative Methods**: To flash the full 16 MB image, run **`FLASH_WINDOWS_DD31_FULL.bat`** to flash `DD31ZH.ROM`; in DOS, copy the files to the root of a FreeDOS USB drive, run **`X_DD31.bat`**, and press `Y`.

### Step 2: Clear CMOS & Tune Undervolt as Needed

1. After flashing, power off, disconnect AC power, and clear CMOS once — or reboot into BIOS, **Load Optimized Defaults**, and save & reboot.
2. At this point, `超频功能总开关` (`OverClocking Feature`), `大于 4G 地址解码` (`Above 4G Decoding`), `Resizable BAR 支持` (`Re-Size BAR Support`), `CSM` disabled, and `Package C2 limit / C3 disabled / C6 disabled` are already active, with voltage offsets at `0 mV` (safe to boot into Windows first before fine-tuning).
3. Enter **`Intel 平台设置 → 超频设置` (`Intel Platform Setup → OverClocking Feature`)** to adjust undervolting and multipliers as needed (on a dual-socket board you only configure it once in the menu; [`Dd31MpAll`](src/README.md) automatically syncs the same settings to both CPUs on every boot):

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended | Description |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for dynamic turbo and undervolting; set to `禁用` (`Disabled`) to bypass all modifications |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto max) or `36` | `0` automatically unlocks max all-core turbo; set a manual cap to reduce sustained full-load temps |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress testing from `-50 mV` (`20–110 mV` range, `5 mV` steps) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` or `29` (default `0` = auto ceiling) | Stepping down 1–2 bins significantly improves cache and IMC stability under heavy loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / **`[-]`** | Avoid undervolting cache too deeply to prevent WHEA errors (`20–110 mV` range, `5 mV` steps) |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2 state` / `Disable` / `Disable`, default) | Prevents voltage-droop freezes during rapid light/heavy load transitions under heavy undervolting |

> [!WARNING]
> **When adjusting voltages, `偏移符号` (`Offset Prefix`) MUST be set to `[-]`!** This firmware only applies negative offsets; selecting `[+]` is ignored (no overvoltage is applied).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Toggle (E5 v3 Turbo Unlock Only)

> If you are using **E5 v4 processors**, you do not need the microcode bypass script and can skip directly to verifying in Windows.

1. In Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → **Run as administrator**, and press **`Y`** to enable the Microsoft-signed microcode bypass (**NEVER delete `System32\mcupdate_GenuineIntel.dll` manually**).
2. Reboot and open **HWiNFO / CPU-Z / GPU-Z** to verify dual-socket all-core turbo, IA/CLR negative offsets, and Resizable BAR are active (no need to run `ReBarState.exe`).

---

## ❓ FAQ & Rollback

- **Q: Black screen, cannot boot into Windows, or stuck booting back into BIOS after flashing?**
  - Power off, disconnect power, and clear CMOS once.
  - If an older GPU / mining card / non-GOP GPU gives a black screen with CSM disabled, re-flash and select **`[2]` Stock-Defaults Edition** (`DD31ZH_DEF_8M.bin`), which keeps CSM enabled by default for safe display output.
  - If it loops back into BIOS instead of booting Windows, your OS drive is likely **MBR-partitioned** while the Sweet-Spot edition disables CSM by default: temporarily re-enable CSM in BIOS, or losslessly convert the OS drive to GPT.
- **Q: GPU-Z still shows Resizable BAR as `Disabled` in Windows?**
  - Confirm your GPU and driver support ReBAR (e.g., RTX 30/40, RX 6000/7000, Intel Arc, etc.) and that Windows boots in pure UEFI mode (`CSM` disabled, GPT OS drive).
  - Verify `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are both `启用` (`Enabled`) in BIOS. This build uses native ReBAR — do not run `ReBarState.exe`.
- **Q: How do I roll back to my pre-flash backup or the official factory BIOS?**
  - **Restore pre-flash backup (recommended)**: Open an Administrator Command Prompt in the kit directory and flash the auto-generated backup: `fptw64.exe -f BACKUP_BIOS_PRE_DD31.BIN -bios`.
  - **Restore official factory BIOS**: Copy [`bak/X9D31005.bin`](bak/X9D31005.bin) to the kit root directory and run `fptw64.exe -f X9D31005.bin`.
  - **Restore stock Win11 Intel microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** again and press **`R`** for one-click lossless restoration.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Details</summary>

Deeply customized from Angxun's official **X99-DD31 V1.1** "High-Benchmark Cross-Flash" BIOS `X9D31005.bin` (`X99DD31V1.1_005_高跑分互刷_2026-1-23`, `$FID = X9D31005`, SMBIOS `INTEL / X99-DD31 / V1.1 / MB-202601232026`, build date `01/23/2026`, source: <http://angxunmb.com/web/userfiles/download/X99DD31V1.1_005_-E9-AB-98-E8-B7-91-E5-88-86-E4-BA-92-E5-88-B7_2026-1-23.rar>) following the [X99-TF V3R Mod](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) architecture, completely preserving factory IFD/ME, SMBIOS/DMI, boot LOGO, high-benchmark factory tuning parameters, TPM 1.2/2.0 stack, and native `PciBus` Resizable BAR.

1. **Factory Base + Full High-Benchmark Hardware Config & DMI/IFD/ME Preservation**:
   - The first 8 MB (Flash Descriptor / IFD + Intel ME) of `DD31ZH.ROM` is byte-for-byte identical to the official `X9D31005.bin`;
   - The upper 8 MB BIOS region completely preserves factory `DAF4BF89` static SMBIOS data (`INTEL / X99-DD31 / V1.1 / MB-202601232026`), `Logo.bmp`, TPM 1.2 / 2.0 stack, stock high-benchmark memory/PCIe default parameters, and all stock UEFI drivers, bundled with the official `fparts.txt` (9,413 bytes).
2. **Chinese–English Reference & Annotation Menus + Same-Lineage 16px Bitmap Font**:
   - Fully localized from stock English `AMITSE` (169 entries, including `<F7>` boot menu hotkey prompt), `Setup` (975 entries), and `Platform` (5,721 entries); right-pane help pins `[Original English Name]` on line 1 and appends `[本固件]` effective behavior notes on key OC, voltage, C-State, Above 4G, ReBAR, and CSM items;
   - Preserves stock `AMITSE` executable code while embedding the same-lineage `SimSun 16px` 1bpp bitmap font (`103` narrow + `811` wide, `914` glyphs total), verified across all strings in all 3 modules with **0 missing glyphs**.
3. **`A134C001` + `Dd31MpAll` Dual-Socket Full-Dynamic Menu-Linked Turbo Unlock & IA/CLR Undervolt Engine**:
   - Precisely matches the X99-DD31 `IntelSetup` struct (`DataSize = 0x17EC`, `OverClocking Feature = 0x163F`, `Core Max OC Ratio = 0x1661`, `Core Voltage Offset = 0x1665/0x1667`, `CLR Max OC Ratio = 0x169C`, `CLR Voltage Offset = 0x16A0/0x16A2`, `CLR Min Ratio = 0x17C8`), with the main engine injected into `FV_MAIN` (GUID `A134C001-0001-4C34-9A00-000000000001`, 8M `0x3D4218`) and dual-socket sync companion driver `Dd31MpAll` (GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`, also in `FV_MAIN` at 8M `0x3D4E50`, featuring `0x13 DXE_DEPEX`, exact tail-pad-free `FFS.Size`, and low-base relocatable `PE32`; runs in DXE after `A134C001` and before `ExitPmAuth` lock, using `EFI_MP_SERVICES_PROTOCOL` to detect dual physical sockets, skipping single-socket setups, and syncing Socket 1 `MSR 0x150` FIVR undervolt mailbox commands plus all-core turbo/Ring/power limits/`OC_LOCK`); source at [`src/`](src/README.md);
   - **Note that this firmware's MP Services GUID differs from upstream EDK2**: This firmware uses `{3FDDA605-A76E-4F46-AD29-12F4531B3D08}` (depended on by `CpuDxe` DEPEX, 7 occurrences image-wide), rather than EDK2's `…3B3C08` (0 occurrences). The driver probes both GUIDs (`…3D08` first, falling back to `…3C08`); hardcoding only `…3C08` would cause `LocateProtocol` to return `EFI_NOT_FOUND` and exit silently;
   - **Diagnostic Variables**: On each boot the driver writes NV variables `Dd31Dig` (1 byte) and `Dd31Log` (96-byte hardware MSR before/after telemetry); `Dd31Dig = 0x11` indicates both sockets synced successfully (other status codes documented in [`src/README.md`](src/README.md));
   - **Master Gate**: Bound to `超频功能总开关` (`OverClocking Feature`, `0x163F`, enabled by default); setting it to `禁用` (`Disabled`) bypasses all voltage and turbo modifications;
   - **IA / CLR Independent Undervolt**: Dynamically reads Core and Ring offset settings and writes `MSR 0x150` Plane 0 / Plane 2 independently (accepts only negative offsets `20–110 mV`, `5 mV` steps, `0 mV` default for zero risk);
   - **SDM Standard Hardware Check**: Strictly executes `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` and unlocks Haswell-EP all-core turbo only when `CPUID == 0x306F2` and `MSR 0x8B == 0`; automatically skips multiplier unlock on microcode-loaded CPUs such as E5 v4 while preserving dynamic voltage tuning;
   - **All-Core & Ring Multiplier Linking + Smart Power-Limit Relaxation (`MSR 0x610`)**: Automatically detects fused max single-core turbo and max Ring ratio, supports dynamic `Core Max OC Ratio` / `CLR Max OC Ratio` / `CLR Min Ratio`, smoothly relaxes default TDP when unlocked to `PL1 = 220W / PL2 = 250W` (preserving higher user-set limits or active locks), and finally sets `MSR 0x194` bit 20 (`OC_LOCK`).
4. **Hidden Overclocking & Memory Menu Unlocks (`Platform` IFR)**:
   - Removes the `SUPPRESS_IF` restriction for non-K Xeon E5 CPUs on **`超频设置` (`OverClocking Feature`, Form `0x03F0`)** so Xeon CPUs can access core/ring multiplier and voltage menus directly;
   - Also removes hidden restrictions on **`页面策略 / 内存训练` (`Page Policy / Memory Training`)** and **`XE 倍频限制` (`XE Ratio Limit`)**.
5. **Precision Microcode Cleanup (E5 v3 Turbo Unlock & E5 v4 Drop-In Compatible)**:
   - Removes **only `0x000306F2` rev `0x0000003D`** (Haswell-EP production microcode) from the `FV_BB` microcode region (`17088572`) and FIT table (`0xFFD90000`), preserving `0x000306F1` (`0x80000013`), `0x000406F0` (`0x00000014`), **`0x000406F1` rev `0x0B000038` (Broadwell-EP E5 v4 production)**, and the trailing `MPDT` table.
6. **Official Native Resizable BAR (No `ReBarDxe` or `ReBarState.exe`)**:
   - Byte-for-byte comparison confirms stock `PciBus` (`3C1DE39F`, MD5 `ba7f04274d6e581953dca896c52339bb`) natively contains the PCIe Extended Capability `0x15` Resizable BAR engine (linked to `Setup[0x0048] Above 4G Decoding` and `Setup[0x0049] Re-Size BAR Support`);
   - `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) default to **`启用` (`Enabled`)** and `CSM 兼容支持` (`CSM Support`) defaults to **`禁用` (`Disabled`)**, active out of the box after clearing CMOS without running `ReBarState.exe`.
7. **4-Store Out-of-the-Box Default Synchronization** (`FV_NVRAM (StdDefaults)`, `9221315B`, `FE612B72 ($SPF)`, and `Setup`/`Platform` IFR):
   - `OverClocking Feature = Enabled` (`0x163F = 1`), `Overclocking Lock = Disable` (`0x13FD = 1`)
   - `CPU C State = Enable` (`0x0069 = 1`), `Package C State limit = C2 state` (`0x006C = 1`), `CPU C3 report = Disable` (`0x006D = 0`), `CPU C6 report = Disable` (`0x006E = 0`)
   - `Above 4G Decoding = Enabled` (`0x0048 = 1`), `Re-Size BAR Support = Enabled` (`0x0049 = 1`), `CSM Support = Disabled` (`0x0075 = 0`)
   - `ACPI Sleep State (S3) = Disabled` (`0x002A = 0`)
8. **Stock-Defaults Edition (`DD31ZH_DEF_8M.bin` / `DD31ZH_DEF.ROM`)**:
   - Preserves all modded features (Chinese–English reference & annotation UI + SimSun 16px font, `A134C001`/dual-socket undervolt, microcode cleanup, native ReBAR, hidden menu unlocks, and branding) while **restoring all 4 default stores to factory defaults** (CSM enabled, Above 4G/ReBAR disabled, etc.) for out-of-the-box compatibility with **legacy / non-GOP GPUs that fail to display when CSM is off**.
9. **Windows 11 24H2 / 25H2 Microsoft-Signed Microcode Safe Bypass (`WIN11_MCUPDATE_TOGGLE.bat`)**:
   - Replaces `mcupdate_GenuineIntel.dll` in-place with Microsoft's native WHQL-signed `mcupdate_AuthenticAMD.dll` (with automatic dual backup and `TrustedInstaller` ACL restoration), avoiding Automatic Repair loops caused by deleting or renaming the file directly.

### Community Real-Hardware Verification Case

Typical dual-socket setup and test results reported by a community user after flashing on real hardware (credit to Bilibili `@隔壁小点` for feedback and full re-testing):

| Item | Real-Hardware Result |
|---|---|
| Board & Image | Angxun **X99-DD31 V1.1**, `DD31ZH.ROM` / `DD31ZH_8M.bin` (`2bd3fe4` build of `Dd31MpAll`) |
| CPU Configuration | **Dual Intel Xeon E5-2696 v3**, 3 cores disabled in BIOS (15C/30T per CPU, 30C/60T total) |
| Undervolt Setting | `-70 mV` negative offset |
| OS & Workload | Proxmox VE, `stress-ng --cpu 30 --taskset 0-29 --timeout 20s` + `turbostat` |
| Firmware Diagnostic Status | `dmpstore -guid 425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E` → `Dd31Dig = 0x11` (both sockets synced) |
| **Socket 0 Measured** | CPUs 0–14 / 30–44 full-load `Bzy_MHz` approx. **`3,472–3,497 MHz`**, package temp `PkgTmp 58°C` |
| **Socket 1 Measured** | CPUs 15–29 / 45–59 full-load `Bzy_MHz` approx. **`3,549–3,599 MHz` (sustained full 3.6 GHz)**, package temp `PkgTmp 54°C` |

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Angxun-X99-DD31-V1.1/
├─ DD31ZH_8M.bin                       # 8MB BIOS region image (recommended, preserves factory IFD/ME)
├─ DD31ZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (stock defaults, legacy GPU compatible)
├─ DD31ZH.ROM                          # 16MB full image (factory IFD/ME + modded BIOS region)
├─ DD31ZH_DEF.ROM                      # Stock-defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_DD31_BIOS_ONLY.bat    # Windows preferred: auto-elevate + backup + 8MB BIOS-only flash
├─ FLASH_WINDOWS_DD31_FULL.bat         # Windows fallback: auto-elevate + backup + full 16MB flash
├─ X_DD31.bat / X_DD31_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # Chinese documentation
└─ bak/
   └─ X9D31005.bin                     # Official factory X99-DD31 V1.1 (2026-01-23) base backup (16MB)
```

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`DD31ZH_8M.bin`** | 8,388,608 | `c8fb430595995873e20914e0439d4601` | `53f8dd207d1bd0a0b9a80675e455b19bcf8b62198714ed9bbe04f127b361c8e7` |
| **`DD31ZH_DEF_8M.bin`** | 8,388,608 | `04d5480d900eb72d004f8c91c305c07e` | `805fc2e148c081b6fcbea7794f85331bf27eb0bda45aa4ae39473229e0e89772` |
| **`DD31ZH.ROM`** | 16,777,216 | `bba4337801189f190be9b9e161c24840` | `c14afd7b3468fc92657a770c52959419b2ece06379b5c5dbbb77d5f87982e90f` |
| **`DD31ZH_DEF.ROM`** | 16,777,216 | `16b894ee05d73cbc9131525964ba844d` | `33c6bbd882555e62eb33fa29e8facdce884835c4df5e4a04dca09a083e4e9bd7` |
| [`bak/X9D31005.bin`](bak/X9D31005.bin) | 16,777,216 | `5782d68006bc1cf2a19d79864dd55338` | `f1ce7916baea89fed55af963fe91571c1d1ab38e18a971051067e12c6498fa5b` |

</details>
