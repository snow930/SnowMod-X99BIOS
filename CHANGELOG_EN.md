# Changelog

> 中文更新记录: [CHANGELOG.md](CHANGELOG.md) ｜ Portal: [Release Changelog ↗](https://snow930.github.io/changelog/) ｜ Convergence Matrix: [docs/CONVERGENCE_MATRIX.md](docs/CONVERGENCE_MATRIX.md)

Because each motherboard's one-click flash kit (`*-flash-kit.zip`) is updated in-place under its Release tag, this file tracks **new board additions**, **core firmware fixes & improvements**, **verification status updates**, and **whether existing users need to re-flash** in reverse chronological order.

---

## 2026-12-12

### ⚡ Full 45-Board `v5.1` Upgrade: S3 Resume Persistence, PL1 `Tau` / `SVID` Control, Unified `v5.1` & `PL1/PL2 = Auto`
- **Restored stock-matching `Auto` for `PL1 / PL2` (CPU factory fused TDP)**: [`common/src/A134C001.c`](common/src/A134C001.c) and [`common/src/A134S3Pei.c`](common/src/A134S3Pei.c) no longer override `Auto` (`0`) with `205W / 230W`; instead, they read `MSR 0x614[14:0]` and run at the CPU's factory fused TDP (`1.0x / 1.2x`), only applying and clamping (`≤300W / ≤350W`, `PL2 >= PL1`) when manually specified in BIOS. Updated `Platform` IFR help strings across boards and `tools/SNOWMOD_DIAG.bat` bitmask decoding (`0x0800=TAU610_WRITTEN` / `0x1000=SVID_DISABLED` / `0x2000=SVID_VR_OVERRIDE`).
- **Unified all 45 boards onto `v5.1` (removed Classic / `*_V5` split)**: The 7 previously Classic-primary community-verified boards (`X99-AD3`, `X99M-PLUS D3 V4.1`, `X99-TI D3/D4 PLUS`, `X99-XD3`, `X99-DD31 V1.1`, `X99-PF7`, `X99-QD4`) are now unified directly onto **`v5.1`** with redundant `*_V5` variants and flash-script menu entries removed (`X99-QD4` and `Koenao-X99D4M4` retain stock `PpmInitialize` for hardware compatibility).
- **Dual-socket `X99MpAll.c` `Tau` mirroring**: Updated [`common/src/X99MpAll.c`](common/src/X99MpAll.c) so Socket-1 `PCU CSR 0x0A0040E8` mirrors `MSR 0x610[23:17]` (`Tau`) alongside the low-16-bit PL1 wattage.
- **Repo-wide S3 sleep/wake state restoration ([`common/src/A134S3Pei.c`](common/src/A134S3Pei.c))**: Injected XIP 32-bit PEIM `A134S3Pei` (`A134C001-0002-...`) into `FV[2]` (splitting the `PAD` right before `VTF` with zero movement to `17088572` microcode, `FIT`, or `VTF`) across all **45 boards** (including `_DEF` variants). On `BOOT_ON_S3_RESUME (0x11)`, it restores `MSR 0x1AD/1AE/1AF`, `MSR 0x620`, `MSR 0x150` (IA/CLR/SA + SVID), and `MSR 0x610` / PCU CSR `0xE8/0xEC` before `S3Resume2Pei` / SMM lock `OC_LOCK`. Enabled `ACPI Sleep State = S3` across all 4 default stores on S3-capable sweetspot builds, while leaving boards without an S3 IFR option untouched.
- **Restored `PL1 Tau` (`1–56 s`) & direct `SVID Support` OC Mailbox control**: Covers all 5 verified `IntelSetup` offset profiles (`0x17EC / 0x17CB / 0x17CA / 0x17C5 / 0x17A4`); hardware-validated on `X99-TF V3.0 + E5-2696 v3` for S3 resume persistence and `56 s` Tau window.
- **Unified `-v5.1` (`12/12/2026`) branding**: Rebuilt `SnowModBrandDxe` across all 45 boards and synced `common/boards.json`, `docs/CONVERGENCE_MATRIX.md`, and all board README MD5/SHA-256 tables.

> [!CAUTION]
> **VRM & Power Delivery Safety Warning**: With `v5.1` fixing the `PL1 Time Window (Tau)`, manually raising PL1/PL2 or extending PL1 Tau (e.g., to `56 s`) significantly increases FPU/AVX2 clocks and power draw (e.g., ~237W on E5-2696 v3 with rapid heating). **On X99 boards with weak VRM cooling, no airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for long stress tests — risk of VRM burnout!** Keep the default `Auto` / `1 s` window (or manually cap wattage lower) on air-cooled/older boards.

---

## 2026-12-11

### 🔧 Core Firmware Convergence & Fixes
- **Fixed `MSR 0x620` Dynamic Uncore bitfield order in `A134C001` v5**: All **38 `v5` primary images**, companion `_DEF` variants, and **7 optional `*_V5` images** were rebuilt with the C-compiled `v5-C` driver fixing `[6:0]=MAX_RATIO` / `[14:8]=MIN_RATIO` (including `Soyo-X99E-D3` with dedicated `SoyoA134Dig` diagnostics and 6 earlier `v5-early` upgrades).
- **Unified `PpmInitialize` power-limit unlock patches & PE CheckSum**: Applied the 3-site overwrite-bypass patch and recomputed PE OptionalHeader `CheckSum` across all 38 `v5` primary images and 7 optional `*_V5` images; the 7 community-verified Classic primary builds intentionally retain stock `PpmInitialize` and classic `A134C001`.
- **Synced active NVRAM across all 45 boards**: Verified and converged active `FV0/FV1` `StdDefaults` and `Setup`/`IntelSetup` tail nodes across all 45 motherboards so defaults apply on first flash without relying on a CMOS clear; see [docs/CONVERGENCE_MATRIX.md](docs/CONVERGENCE_MATRIX.md).

### 🆕 New Boards, Tools & Docs
- Added **[HUANANZHI X99-F8D V2.0 Dual-Socket](Huananzhi-X99-F8D-V2.0/README.md)** (`F8dv2MpAll` dual-socket sync + native ReBAR ported from `F8DV311`, ref [#14](https://github.com/snow930/SnowMod-X99BIOS/issues/14)).
- Added **[KOENAO ZX-99EV3 V2.0](Koenao-X99-EV3-V2.0/README.md)** (`$FID = 99EV3408`, native ReBAR + full `SimSun 16px` font, ref [#20](https://github.com/snow930/SnowMod-X99BIOS/issues/20)).
- Added Windows runtime diagnostic script [`tools/SNOWMOD_DIAG.bat`](tools/SNOWMOD_DIAG.bat) (no UEFI Shell required), plus diagnostics/ReBAR documentation updates for `Koenao X99-EV3 V1.23` and `Angxun X99-XD3` (refs [#2](https://github.com/snow930/SnowMod-X99BIOS/issues/2), [#11](https://github.com/snow930/SnowMod-X99BIOS/issues/11)).
- Added deep-dive technical comparison on E5 fused TDP limits, dynamic uncore, and turbo unlock mechanisms in [README.md](README.md#power-limit-deep-dive).

> [!IMPORTANT]
> **Do existing users need to re-flash?**
> - **Users on `v5` primary builds (38 boards, including `X99-TF V3R`, `AD3 V3.0`, and all untested boards) or optional `*_V5` builds**: **Recommended when convenient** — download the latest flash kit and re-flash the 8MB BIOS region (`*_BIOS_ONLY.bat`) to get the `MSR 0x620` dynamic uncore fix, unified `PpmInitialize` patch, and active NVRAM sync.
> - **Users on the 7 verified Classic primary builds** (`X99-AD3`, `X99M-PLUS D3 V4.1`, `X99-TI D3/D4 PLUS`, `X99-XD3`, `X99-DD31 V1.1`, `X99-PF7`, `X99-QD4`) **running stably**: **No re-flash needed**.

---

## 2026-12-10

- Added **[KOENAO ZX-X99D3 V2.0 (`X99D3201`)](Koenao-ZX-X99D3-V2.0-X99D3201/README.md)** (ref [#10](https://github.com/snow930/SnowMod-X99BIOS/issues/10)) and synced its active `FV[1]` NVAR tail nodes (`V11`).
- Added **[KOENAO ZX-X99D3 V2.0](Koenao-ZX-X99D3-V2.0/README.md)** and **[Angxun X99-A3 V1.2](Angxun-X99-A3-V1.2/README.md)**.
- Standardized directory naming to `Kingbox-X99-Ultra-D3`.

---

## 2026-12-09

- Added **[KOENAO X99-EV3 V1.23](Koenao-X99-EV3-V1.23/README.md)** (based on `GHX99014`), and fixed `FV_MAIN` PAD FFS headers and Guided LZMA `ProcessingRequired` flags.
- Marked **[HUANANZHI X99-AD3 V3.0](Huananzhi-X99-AD3-V3.0/README.md)** as `✅ Community-tested`, added missing `X99-TF V6.0` files, and synced board counts.

---

## 2026-12-08

- Added **12 motherboards**: [Huananzhi X99-CD4-GAMING](Huananzhi-X99-CD4-GAMING/README.md), [Huananzhi X99-AD3 V3.0](Huananzhi-X99-AD3-V3.0/README.md), [Huananzhi X99-T8 V2.0](Huananzhi-X99-T8-V2.0/README.md), [Jingyue X99M-PLUS D4 V4.1](Jingyue-X99M-PLUS-D4-V4.1/README.md), [Jingyue X99M-GAMING D4](Jingyue-X99M-GAMING-D4/README.md), [Jingyue X99M-H D3](Jingyue-X99M-H-D3/README.md), [Angxun X99-P3](Angxun-X99-P3/README.md), [Angxun X99M-DM3 V3.2](Angxun-X99M-DM3-V3.2/README.md), [Juxieshi X99-K9](Juxieshi-X99-K9/README.md), [Juxieshi F-X9D D4](Juxieshi-F-X9D-D4/README.md), [Aigo X99-D3MAX](Aigo-X99-D3MAX/README.md), and [Jingsha X99 V1.0](Jingsha-X99-V1.0/README.md).
- Upgraded 10 untested boards to `A134C001` v5 and added optional `*_V5` builds for 7 verified boards.
- Marked **[Huananzhi X99-AD3](Huananzhi-X99-AD3/README.md)** and **[Jingyue X99M-PLUS D3 V4.1/V4.2](Jingyue-X99M-PLUS-D3-V4.1/README.md)** as `✅ Community-tested`; documented D4 compatibility for **[Jingyue X99-TI D3 PLUS / TI D4 PLUS](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md)**.
- Reorganized the root README tables by brand, integrated community check-in links, adaptive logos, and portal auto-dispatch (`.github/workflows/notify-portal.yml`), and archived legacy non-native-ReBAR `Huananzhi-X99-TF-V3.0`.

---

## 2026-12-07

- Added **`_DEF` stock-defaults companion variants** (`*_DEF.ROM` / `*_DEF_8M.bin`) across all boards (preserving modded features while keeping CSM Enabled for legacy GPUs without UEFI GOP); updated **[Huananzhi X99-TF V3R](Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md)** to `SnowMod v5`.
- Added **[Soyo X99E-D3](Soyo-X99E-D3/README.md)** (with `_DEF` variant).
- Promoted **[Huananzhi X99-QD4](Huananzhi-X99-QD4/README.md)** (`SnowMod-QD4-12` with stock `PpmInitialize` + classic `A134C001`) and marked it `✅ Community-tested`.
- Synced CSM and UEFI OpROM defaults across four storages on `Koenao X99-EV3`; upgraded Windows flash and microcode toggle `.bat` scripts with PowerShell colored UI and restructured board READMEs.

---

## 2026-12-06

- Added **[Huananzhi X99-F8 V5.0](Huananzhi-X99-F8-V5.0/README.md)**, **[Kingbox X99 Ultra D4](Kingbox-X99-Ultra-D4/README.md)**, and **[Kingbox X99 Ultra D3](Kingbox-X99-Ultra-D3/README.md)**.
- Added native `PciBus` ReBAR variant `PF7ZH_NATIVE` for **[HSGM X99-PF7](HSGM-X99-PF7/README.md)**.
- Refined Chinese localization and synced checksums across all boards; fixed `X99-AD3` Memory Timings `EFI_IFR_REF` target (`FormId 0x0081`), bound `X99-QD4` ReBAR policy byte to `Above 4G Decoding`, and synced AMITSE `$SPF` defaults across 8 boards.

---

## 2026-12-04 – 2026-12-05

- Added **[Huananzhi X99-QD4 V1.0](Huananzhi-X99-QD4/README.md)**, **[Jingyue X99M-PLUS D3 V3.1/V4.0](Jingyue-X99M-PLUS-D3-V4.0/README.md)**, **[Angxun X99-DD41 V1.0 Dual-Socket](Angxun-X99-DD41-V1.0/README.md)**, **[Angxun X99-P8D3](Angxun-X99-P8D3/README.md)**, **[Huananzhi X99-BD3](Huananzhi-X99-BD3/README.md)**, **[Koenao X99-D3M4](Koenao-X99-D3M4/README.md)**, **[Jingsha X99-8D3 Dual-Socket](Jingsha-X99-8D3/README.md)**, and **[Jingsha X99-D8I-PLUS](Jingsha-X99-D8I-PLUS/README.md)**.
- Patched LZMA unknown uncompressed size headers in `D4M4`, `X99M-PLUS D4`, and `8D3-2.5G` ROMs.

---

## 2026-12-02 – 2026-12-03

- Rebranded repository to **Snow X99 (`SnowMod-X99BIOS`)** with unified branding, SMBIOS DXE, and boot logo; standardized `Envinda → KOENAO` across directories, docs, scripts, and CI.
- Added **[Jingyue X99M GAMING D3/ARGB](Jingyue-X99M-GAMING-D3-ARGB/README.md)**; enforced CRLF line endings for Windows `.bat` scripts and `fparts.txt`.
