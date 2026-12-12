# HUANANZHI X99-F8D V2.0 Dual-Socket (Custom BIOS)

> **Supported Motherboard**: HUANANZHI X99-F8D V2.0 Dual-Socket (16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Untested on real hardware  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/Huananzhi-X99-F8D-V2.0-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the stock HUANANZHI **X99-F8D V2.0** base image [`bak/F8DV27.bin`](bak/F8DV27.bin) (`$FID = X9F8D006`, `2023-03-22`), fully preserving stock IFD/ME, SMBIOS/DMI hardware identifiers, Super I/O (`GenericSio` / `SioDxeInit`), and onboard dual Gigabit LAN DSDT/UNDI support; provides Chinese–English reference & annotation UI, dual-socket dynamic all-core turbo unlock, 3-rail undervolting, power-limit decoupling, and single-switch native Resizable BAR (transplanted from homologous `F8DV311` native `PciBus`).

---

## ✨ What You Get After Flashing

- **Player-Focused Chinese–English Reference & Annotation Menus**: Localized from stock English `AMITSE`, `Setup`, and `Platform`, with `[Original English Name]` and **`[本固件]`** practical notes pinned at the top of the right-pane help; embeds a homologous `SimSun 16px` bitmap font (`103` narrow + `813` wide, `916` glyphs total) with **0 missing glyphs** and no blank bitmaps.
- **Dual-Socket Dynamic E5 v3 Turbo Unlock + 3-Rail IA/CLR/SA Undervolt & Power-Limit Decoupling**: Integrates the `A134C001` v5 main engine and `F8dv2MpAll` dual-socket sync driver, supporting independent `5–110 mV` undervolting for Core (IA), Ring/Cache (CLR), and System Agent (SA), and decouples `PpmInitialize` overwrites so PL1/PL2 (default fallback `205W/230W`, clamped at `300W/350W`) take effect from the BIOS menu; automatically skips turbo multiplier unlock on E5 v4 while preserving voltage tuning.
- **Native Resizable BAR from Homologous `F8DV311`**: Transplanted native ReBAR `PciBus` (with PCIe ExtCap `0x15` enumeration) from HUANANZHI's newer homologous `F8DV311` (`$FID = X9F8D012`) and instruction-level relocated `GetPolicy` to match `F8DV27`'s actual `Setup` (`0x7D` bytes), bound to **`大于 4G 地址解码` (`Above 4G Decoding`)** — enabled out of the box with `CSM` disabled, no need to run `ReBarState.exe`.
- **Preserves Stock Super I/O / WOL / ACPI Stack & Unlocks Hidden Menus**: Retains `F8DV27`'s stock `GenericSio`, `SioDxeInit`, onboard Realtek dual-NIC (`RTLG`/`RTLA`) `_PRW`, and **`Lan Wake up Control = Enabled`** default; defaults OC On, Package `C2`, `C3`/`C6`/`DMI ASPM`/`PCIe RP L1 Substates`/`MemTest` Disabled, and unlocks `OverClocking Feature`, `Page Policy`, `Memory Training`, `XE Ratio Limit`, and the stock-omitted `Memory Timings & Voltage Override` (`Form 0x81`).
- **Win11 24H2/25H2 Microcode Safe Bypass**: Bundles `WIN11_MCUPDATE_TOGGLE.bat`, using a Microsoft WHQL-signed placeholder file to prevent the automatic repair boot loop caused by deleting the file directly.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Testing Status**: Confirm your board is **HUANANZHI X99-F8D V2.0 Dual-Socket (16 MB SPI Flash)** before flashing. All containers, PE checksums, relocations, IFR forms, and font coverage checks have passed, but this build is **untested on real X99-F8D V2.0 hardware** — always back up first.
> 2. **Choose `[1]` or `[2]` Based on Your GPU**:
>    - For modern UEFI GOP-capable GPUs + GPT OS drives (including ESXi/PVE UEFI hypervisor boots), choose **`[1]` Sweet-Spot Default** (`F8DV2ZH_8M.bin`, CSM off, Above 4G/native ReBAR on by default);
>    - For legacy GPUs, non-GOP display cards, legacy MBR boot, or if unsure of compatibility, choose **`[2]` Stock-Defaults Variant** (`F8DV2ZH_DEF_8M.bin`, keeps all modded features and menu unlocks while enabling CSM by default).
> 3. **Strongly Recommend Flashing Only the 8 MB BIOS Region**: Run **`FLASH_WINDOWS_F8DV2_BIOS_ONLY.bat`** first (auto-backs up to `BACKUP_BIOS_PRE_F8DV2.BIN`, enforces 8MB boundary guard, and runs `SHA256` read-back verification), leaving stock IFD and ME untouched.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Flash (Windows)

1. Place the extracted `Huananzhi-X99-F8D-V2.0` folder in a **short ASCII-only path** (e.g., `D:\F8DV2\`).
2. Right-click **`FLASH_WINDOWS_F8DV2_BIOS_ONLY.bat`** → **Run as administrator** (automatically backs up `BACKUP_BIOS_PRE_F8DV2.BIN` and verifies `8,388,608` bytes).
3. Enter **`1`** (Sweet-Spot `F8DV2ZH_8M.bin`) or **`2`** (Stock-Defaults `F8DV2ZH_DEF_8M.bin`), and press **`Y`** when FPT asks for confirmation.

> **Alternative Methods**: For a full 16 MB flash, run **`FLASH_WINDOWS_F8DV2_FULL.bat`**; under DOS/FreeDOS, run **`X_F8DV2.bat`**.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After flashing, power off and clear CMOS once, or enter BIOS, press `F3` to Load Optimized Defaults, and press `F4` to Save & Reboot.
2. If using **ESXi / Proxmox VE virtualization or Wake-on-LAN (WOL)**, pay special attention to the key `WOL` and high-latency troubleshooting notes below.
3. Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune as needed (only needs to be set once on dual-socket — [`F8dv2MpAll`](src/README.md) automatically syncs across both CPUs):

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Description |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default on Sweet-Spot) | Master switch for turbo unlock and voltage tuning; when disabled, the driver modifies no MSRs |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or `36` | `0` automatically unlocks max all-core turbo; manually cap ratio under heavy sustained loads |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stability testing at `-50 mV` (valid range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` or `29` (default `0` = Auto) | Stepping down 1–2 bins improves stability with large multi-channel memory under full load |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | Valid range `5–110 mV`; must select **`[-]`** |
| `非核心 (Uncore) → 非核心电压偏移 / 偏移符号` (`Uncore Voltage Offset` / `Offset Prefix`) | `0` ~ `30` / **`[-]`** | Safely skipped automatically if retail Xeon CPUs fuse off Domain 3 |
| `CPU C 状态控制 → 封装 C 状态 / C3 / C6` (`CPU C State Control → Package C State / C3 / C6`) | `C2 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`) | Reduces droop freeze risk on load swings and inter-core wakeup latency |
| `功耗限制 → 长时/短时功耗限制` (`Power Limit 1/2`) | `220` / `250` (clamped at `300` / `350`) | `0` falls back to `205W/230W`, ensuring `PL2 ≥ PL1` |

> [!WARNING]
> **`偏移符号` (`Offset Prefix`) MUST be set to `[-]` for all three voltage domains!** The driver only processes negative offsets; `[+]` positive offsets are ignored.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Win11 Microcode Toggle (Required Only for E5 v3 Turbo Unlock)

- Skip this step on **E5 v4** CPUs or **ESXi / Linux** hosts; Windows 11 (including 24H2/25H2) users should run **`WIN11_MCUPDATE_TOGGLE.bat`** as Administrator and press **`Y`** to enable the Microsoft-signed bypass.

---

## ❓ FAQ, ESXi WOL & High-Latency NIC Troubleshooting

- **Q: How do I troubleshoot Wake-on-LAN (WOL) failing after shutdown under ESXi / Linux?**
  1. **Verify BIOS Side**: Enter `Boot / 启动 → 板载网卡网络唤醒 (WOL)` (`Lan Wake up Control`, `Setup[0x73]`) and confirm it is `Enabled` (**enabled by default** on both Sweet-Spot and Stock-Defaults variants); under `Chipset / PCH → 断电恢复状态 (AC Power Loss)`, `Power Off` or `Last State` is recommended (setting `Power On` can affect S5 standby power switching on some revisions); optionally check `ErP / Deep Sx` under `Advanced → USB Configuration` (stock base keeps non-deep sleep by default).
  2. **Verify OS/Driver Side (Critical)**: Under ESXi, **`r8168` / Realtek drivers commonly do not configure the PHY for Magic Packet listening on graceful shutdown** (or clear PME Enable), whereas in-band shutdowns (Windows `Wake on Magic Packet = Enabled` / Linux `ethtool -s eth0 wol g`) succeed:
     - For ESXi S5 WOL, use a driver supporting `WakeOnMagicPacket` (`esxcli system module parameters set -m r8168 -p ...` or community `r8111`/`r8168` options), and verify via `esxcli network nic set` / before AC power loss that the NIC amber/green link LED **remains lit or blinking** in S5 shutdown. If the port LED goes completely dark after shutdown, the OS shutdown path cut PHY power (not a missing board `_PRW` — this board's `DSDT` already defines `RTLG` (`RP05`) and `RTLA` (`RP07`) `_PRW (0x0D, 0x04)` and `Lan Wake up Control`).
- **Q: How do I troubleshoot "periodic ~990ms extreme NIC latency / jitter" on ESXi / soft routers?**
  1. **PCIe ASPM / L1 Substates (Disabled by Default in Sweet-Spot)**: Realtek 8111/8168 NICs easily trigger nearly `1s` (~990ms) L1/CLKREQ link-recovery stalls in virtualized environments when `PCH DMI ASPM` / `PCIe L1 Substates` are enabled; Sweet-Spot disables `DMI ASPM` and all 8 `RP L1 Substates` by default.
  2. **Deep CPU C-States & C2/C6 (Capped at `C2` with `C3/C6` Off by Default in Sweet-Spot)**: In ESXi, also check `Power.CpuPolicy` (set to `High Performance`) and disable `USB/onboard serial idle power-saving` to prevent interrupt coalescing / DMA wakeup timeouts.
  3. **NIC EEE (Energy-Efficient Ethernet) & ESXi Driver Compatibility**: Check `ethtool --show-eee` (Linux) or whether your switch negotiated `EEE / Green Ethernet` with the onboard `RTL8111H`, and verify you are not running an older `vmklinux` `r8168` with known stalls (test disabling `tso`/`lro`, adjusting `InterruptThrottleRate`, or comparing with a passed-through discrete Intel NIC).
- **Q: Why wasn't `F8DV311` used directly as the base image?**
  - Per-module disassembly comparison showed that besides adding 4 Intel `SpsPei/SpsSmm/SpsDxe` modules, `F8DV311` (`2024-11-08`) differs from `F8DV27` in `GenericSio` (`27,872 → 28,064` B), `SioDxeInit` (`9,888 → 10,112` B), and IFD page `0x0`, likely corresponding to a different board hardware/SIO revision. Therefore, we kept the field-proven **`F8DV27`** base and safely transplanted only `F8DV311`'s native ReBAR `PciBus` (same vendor family, zero SIO coupling at the PE layer), combining stability with native ReBAR.
- **Q: How do I roll back to the stock BIOS?**
  - Roll back to pre-flash backup: `fptw64.exe -f BACKUP_BIOS_PRE_F8DV2.BIN -bios`; roll back to stock base image: `fptw64.exe -f bak\F8DV27.bin`.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & checksums</summary>

1. **Dual-Socket Driver Architecture (`A134C001` v5 + `F8dv2MpAll`)**:
   - `F8DV27` contains the AMI variant `EFI_MP_SERVICES_PROTOCOL` (`{3FDDA605-A76E-4F46-AD29-12F4531B3D08}`); `F8dv2MpAll` (GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`) supports probing and `RegisterProtocolNotify` for both `…3D08` and `…3C08`, syncing Socket 0 `MSR 0x150` (IA/CLR/SA undervolt), `0x1AD..0x1AF`, `0x620`, `0x610`, Socket 1 PCU CSR `0x0A0040E8/EC`, and `0x194[20]` to Socket 1 before `ExitPmAuth` lock; see [`src/README.md`](src/README.md) for details.
2. **3-Site `PpmInitialize` (`3FFCAE95`) Patch**:
   - `+0x1F98` (`72 08 → EB 08`): never set lock bit `0x0A0040EC[31]`;
   - `+0x2FFB` (`0F 83 → 90 E9`): skip `MSR 0x610` power-limit overwrite;
   - `+0x32CA` (`0F 83 → 90 E9`): skip PCU CSR `0x0A0040E8/EC` power-limit overwrite.
3. **Homologous Port of `F8DV311` Native `PciBus` (`3C1DE39F`)**:
   - `0xE5A4` read size `0x7E → 0x7D`; `0xE6DC` `Re-Size BAR Support` offset `0x49 → 0x48` (bound to `Above 4G Decoding`); all other 32 `[rsi+0x4A..0x6B]` field reads shifted `-1` to realign with `F8DV27`'s `Setup` layout; `Setup[0x73] Lan Wake up Control` remains completely unaffected.
4. **Precision Microcode Removal in `FV_BB`**:
   - Removed `0x306F2` rev `0x3D` (`0x8400` B) inside `17088572` (`0xE91118`), compacted `0x406F0` / `0x406F1` forward, kept `0x306F1`, `0x406F0`, `0x406F1` (E5 v4), and `MPDT` intact, and updated `FIT` (`0xD90000`) pointers in sync.
5. **Hidden Menu Unlocks & `$SPF` Sync**:
   - Unlocked `0x03F0 OverClocking Feature` (`12 06 DA 13 FF 00`), `0x007D Page Policy`, `0x007E Memory Training`, and `0x0381 XE Ratio Limit`; restored the stock-omitted `Form 0x81 Memory Timings & Voltage Override` entry inside `Form 0x4` (`0x38A4C`), with `2,114` IFR offsets in `FE612B72 ($SPF)` automatically shifted `+15`.
   - **`SnowMod-F8D-V2.1` Fix Note**: Restored missing `0x18` Freeform Subtype GUID and `0x15` UI section wrappers inside `$SPF` (`FE612B72`) with exact LZMA uncompressed length, and fixed `A134C001` little-endian `DEPEX`.

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`F8DV2ZH_8M.bin`** | 8,388,608 | `542ebe163b0ca6ee8dc36c788890faba` | `2b68a8ce3018141add6d916f5d401a5d090f0d0ead482d9fdf6d491f5ff37d32` |
| **`F8DV2ZH_DEF_8M.bin`** | 8,388,608 | `cf16b525e1563ae36f69d20996d0bf3d` | `0141fb6585e09d09ca903686c337dc9d1d935da3329290fdfd36827c83a33e8a` |
| **`F8DV2ZH.ROM`** | 16,777,216 | `a23119a9d47f6b153174df252423b55f` | `5ab7a91811acb1461d4020719bf29f7a2432bfd73033a86836907e2b4f95534a` |
| **`F8DV2ZH_DEF.ROM`** | 16,777,216 | `5be3cb083de3d231e77740dd2adea736` | `caef5a65325f94b1865501af8cbc960db7efef229804db915ba093b04fc6dfd5` |
| [`bak/F8DV27.bin`](bak/F8DV27.bin) | 16,777,216 | `ff1890bd5dd163b29a25ff2a17cff29b` | `b83be0b49c0bfc036a9fa4d5c4491375f190edb485be444ddc1f61bcd4395e30` |
| `src/A134C001.efi` | 11,776 | `632e0f33c10ff98f946116b00eeac7a9` | `6889c1d8af8a48c5dadd2e6c309e962935993607ac7564f35812c509bb1a67e9` |
| `src/F8dv2MpAll.efi` | 8,192 | `301af8a2e63945848b550edb09bde1fe` | `54811833e0f2e428451e35da2b03f3d81f96ad2606be50e86c850fa78682dfe1` |
| `src/SnowModBrandDxe.efi` | 4,096 | `dedb7162be0511c9bd2e3de6af54f584` | `df0b3232b25490ff7fc395da3d8b2b0a51917ce5b847ee5390ade8444550b4de` |
| `fparts.txt` | 9,857 | `98e6115a9af61d0e3ccbd4d92bad7177` | `85692f7cfe2488c15329660461bc79991288ca917df36703d08e972ac11cf9f` |
| `fpt.exe` | 688,816 | `ba1f937958ddf06165b5323332b86414` | `96f4785b1488b9b2dbe7a33aa32fcadceb79ef7f28d0296bb183355fc002598b` |
| `fptw64.exe` | 1,325,016 | `7ca20261da7995b382c11a15b2171553` | `b7e942e903f5f6bba84c3e9294edc8cc097c1173ca249a41a4cca1ab9e15a697` |
| `idrvdll32e.DLL` | 61,952 | `daf7e1330087bf1093bd307a4bffd36f` | `65a34921ede066338d9717ddfa134b54294bb81509d40061d2f4bc441fc392c5` |
| `pmxdll32e.DLL` | 114,176 | `1891b27af49e866e290a0441c7dc00e9` | `1882c65036142fee6b89042e2b7bf383aaa8e151b65942f5b74c03ab5cc4e5f9` |

</details>
