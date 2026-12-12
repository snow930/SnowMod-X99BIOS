# 更新记录（Changelog）

> English version: [CHANGELOG_EN.md](CHANGELOG_EN.md) ｜ 官网门户：[更新公告 ↗](https://snow930.github.io/changelog/) ｜ 固件基线：[全仓收敛审计矩阵](docs/CONVERGENCE_MATRIX.md)

由于本仓库各主板的一键刷写套件（`*-flash-kit.zip`）会在对应 Release Tag 下就地更新，本文件按时间倒序记录各阶段的**新增主板**、**核心固件修复与改进**、**验证状态变化**，以及**老用户是否需要重刷**的建议。

---

## 2026-12-12

### ⚡ 全仓 45 款主板统一升级 `v5.1`：S3 唤醒保活、PL1 `Tau` / `SVID` 控制、全系收敛 `v5.1` 与 `PL1/PL2 = Auto`
- **默认 `PL1 / PL2` 恢复与原厂一致的 `Auto`（按 CPU 出厂熔丝 TDP 运行）**：[`common/src/A134C001.c`](common/src/A134C001.c) 与 [`common/src/A134S3Pei.c`](common/src/A134S3Pei.c) 不再在 `Auto`（`0`）时强写 `205W / 230W`，改为读取 `MSR 0x614[14:0]` 按 CPU 出厂熔丝 TDP（`1.0x / 1.2x`）运行；仅当用户在 BIOS 中手动指定瓦数时写入并钳位（`≤300W / ≤350W` 且 `PL2 ≥ PL1`）。同步更新各板 `Platform` IFR 帮助文案与 `tools/SNOWMOD_DIAG.bat` 位掩码解码表（`0x0800=TAU610_WRITTEN` / `0x1000=SVID_DISABLED` / `0x2000=SVID_VR_OVERRIDE`）。
- **全仓 45 款主板收敛为单一 `v5.1`（移除 7 款经典板多版本分支）**：此前保留 Classic `A134C001` 与可选 `*_V5` 的 7 款已获社区验证主板（`X99-AD3`、`X99M-PLUS D3 V4.1`、`X99-TI D3/D4 PLUS`、`X99-XD3`、`X99-DD31 V1.1`、`X99-PF7`、`X99-QD4`）统一直接升级至 **`v5.1`** 并移除冗余 `*_V5` 变体及批处理菜单选项（其中 `X99-QD4` 与 `Koenao-X99D4M4` 保留原厂 `PpmInitialize` 以确保硬件兼容性）。
- **双路驱动 `X99MpAll.c` 补齐 `Tau` 镜像**：[`common/src/X99MpAll.c`](common/src/X99MpAll.c) 同步 Socket 1 的 `PCU CSR 0x0A0040E8` 时，连同 `MSR 0x610[23:17]` 的 `Tau` 位段一并镜像写入，避免双路第 2 颗 CPU CSR 丢失 PL1 时间窗口。
- **全仓 S3 唤醒全状态恢复（[`common/src/A134S3Pei.c`](common/src/A134S3Pei.c)）**：在全部 **45 款主板**（含 `_DEF` 伴随版）的 `FV[2]` 末尾空闲 `PAD` 槽位（`VTF` 之前，按 XIP 基址精确重定位且保持 `17088572` 微码、`FIT` 与 `VTF` 偏移零变动）注入 32 位 PEI 驱动 `A134S3Pei`（`A134C001-0002-...`）。当 `BootMode == BOOT_ON_S3_RESUME (0x11)` 时，在 `S3Resume2Pei` / SMM 锁定 `OC_LOCK` 前自动恢复 `MSR 0x1AD/1AE/1AF`、`MSR 0x620`、`MSR 0x150`（IA/CLR/SA 负压与 SVID）及 `MSR 0x610` / PCU CSR `0xE8/0xEC`；在所有 `Setup` IFR 原生提供 `S3 (挂起到内存)` 选项的甜点版同步四重存储默认开启 S3（原厂 IFR 仅含 `禁用挂起` 的主板保持原偏移零误改）。
- **恢复 `长期功耗时间窗口`（`PL1 Tau`）与 `SVID 调压通信支持` 直控**：`A134C001` 与 `A134S3Pei` 通过 `EncodeTau7()` 与 `ApplySvidConfig()` 覆盖全仓 5 套 `IntelSetup` 偏移模板（`0x17EC / 0x17CB / 0x17CA / 0x17C5 / 0x17A4`），已在 `X99-TF V3.0 + E5-2696 v3` 实机验证 S3 唤醒保活与 `56s` 窗口生效。
- **全仓统一品牌升级至 `-v5.1`（`12/12/2026`）**：全部 45 款主板 `SnowModBrandDxe` 统一升级至 `-v5.1` 与 `12/12/2026`，并同步刷新 `common/boards.json`、`docs/CONVERGENCE_MATRIX.md` 及全仓 README MD5/SHA-256 校验表。

> [!CAUTION]
> **供电安全警告**：`v5.1` 修复 PL1 时间窗口后，手动拉高 PL1/PL2 或拉长 PL1 时间（如 `56s`）可让 FPU/AVX2 满载频率显著提高、功耗大幅上升（如 E5-2696 v3 单烤 FPU 可达 ~237W 且升温极快）。**供电散热较弱、无风道或 MOS 管已老化的 X99 主板严禁盲目拉高功耗、拉长时间或关闭 SVID 长时间烤机，否则有烧供电风险**（建议风冷/老板保持默认 `Auto` / `1s` 窗口或手动限低功耗）。

---

## 2026-12-11

### 🔧 核心固件收敛与修复
- **修复 `A134C001` v5 的 `MSR 0x620` 动态北桥字节序缺陷**：全部 **38 款 `v5` 主镜像**、`_DEF` 伴随镜像及 **7 个可选 `*_V5` 镜像**统一升级为修复 `[6:0]=MAX_RATIO` / `[14:8]=MIN_RATIO` 后的 C 编译版 `v5-C`（含 `Soyo-X99E-D3` 独立 `SoyoA134Dig` 诊断变量，以及 6 款早期 `v5-early` 升级）。
- **统一 `PpmInitialize` 功耗墙解耦补丁与 PE 校验和**：全部 38 款 `v5` 主镜像与 7 个可选 `*_V5` 镜像统一应用 3 点防覆写补丁并重算 PE OptionalHeader `CheckSum`；7 款已验证 Classic 主镜像保持原厂 `PpmInitialize` 与经典 `A134C001`。
- **全系 45 款主板活跃 NVRAM 同步**：核对并同步全部活跃 `FV0/FV1` 的 `StdDefaults` 与 `Setup`/`IntelSetup` 尾节点，首刷即生效，降低清 CMOS 依赖；完整审计矩阵见 [docs/CONVERGENCE_MATRIX.md](docs/CONVERGENCE_MATRIX.md)。

### 🆕 新增主板、工具与文档
- 新增 **[华南金牌 X99-F8D V2.0 双路](Huananzhi-X99-F8D-V2.0/README.md)**（双路 `F8dv2MpAll` 同步 + 同源移植 `F8DV311` 原生 ReBAR，关联 [#14](https://github.com/snow930/SnowMod-X99BIOS/issues/14)）。
- 新增 **[科脑 ZX-99EV3 V2.0](Koenao-X99-EV3-V2.0/README.md)**（`$FID = 99EV3408`，原生 ReBAR + 全套 `SimSun 16px` 字库，关联 [#20](https://github.com/snow930/SnowMod-X99BIOS/issues/20)）。
- 新增 Windows 免 UEFI Shell 运行态诊断脚本 [`tools/SNOWMOD_DIAG.bat`](tools/SNOWMOD_DIAG.bat)，并补充科脑 `X99-EV3 V1.23` 诊断排查与昂迅 `X99-XD3` ReBAR 兼容性说明（关联 [#2](https://github.com/snow930/SnowMod-X99BIOS/issues/2)、[#11](https://github.com/snow930/SnowMod-X99BIOS/issues/11)）。
- 在 [README.md](README.md#power-limit-deep-dive) 新增「E5 熔丝功耗墙、动态北桥与社区“一键鸡血”对比」深度原理说明。

> [!IMPORTANT]
> **老用户是否需要重刷？**
> - **使用 `v5` 主镜像（38 款主板，含 `X99-TF V3R`、`AD3 V3.0` 及全部未实机测试主板）或可选 `*_V5` 镜像的用户**：**建议按需下载最新套件重刷 8MB BIOS 区（`*_BIOS_ONLY.bat`）**，以获取 `MSR 0x620` 动态北桥修复、`PpmInitialize` 统一补丁与活跃 NVRAM 同步。
> - **使用 7 款已验证 Classic 主镜像**（`X99-AD3`、`X99M-PLUS D3 V4.1`、`X99-TI D3/D4 PLUS`、`X99-XD3`、`X99-DD31 V1.1`、`X99-PF7`、`X99-QD4`）**且当前运行稳定的用户**：**无需重刷**。

---

## 2026-12-10

- 新增 **[科脑 ZX-X99D3 V2.0（`X99D3201`）](Koenao-ZX-X99D3-V2.0-X99D3201/README.md)**（关联 [#10](https://github.com/snow930/SnowMod-X99BIOS/issues/10)），并同步其活跃 `FV[1]` NVAR 尾节点升级至 `V11`。
- 新增 **[科脑 ZX-X99D3 V2.0](Koenao-ZX-X99D3-V2.0/README.md)** 与 **[昂迅 X99-A3 V1.2](Angxun-X99-A3-V1.2/README.md)**。
- 规范目录命名：`Kingbox-X99-Ultra-D3`。

---

## 2026-12-09

- 新增 **[科脑 X99-EV3 V1.23](Koenao-X99-EV3-V1.23/README.md)**（基于 `GHX99014` 基底），并修复 `FV_MAIN` PAD FFS 头与 Guided LZMA `ProcessingRequired` 标志。
- 标记 **[华南金牌 X99-AD3 V3.0](Huananzhi-X99-AD3-V3.0/README.md)** 为 `✅ 社区已实测`，补全 `X99-TF V6.0` 文件并同步全仓主板数量统计。

---

## 2026-12-08

- 批量新增 **12 款主板**：[华南 X99-CD4-GAMING](Huananzhi-X99-CD4-GAMING/README.md)、[华南 X99-AD3 V3.0](Huananzhi-X99-AD3-V3.0/README.md)、[华南 X99-T8 V2.0](Huananzhi-X99-T8-V2.0/README.md)、[精粤 X99M-PLUS D4 V4.1](Jingyue-X99M-PLUS-D4-V4.1/README.md)、[精粤 X99M-GAMING D4](Jingyue-X99M-GAMING-D4/README.md)、[精粤 X99M-H D3](Jingyue-X99M-H-D3/README.md)、[昂迅 X99-P3](Angxun-X99-P3/README.md)、[昂迅 X99M-DM3 V3.2](Angxun-X99M-DM3-V3.2/README.md)、[机械师 X99-K9](Juxieshi-X99-K9/README.md)、[机械师 F-X9D D4](Juxieshi-F-X9D-D4/README.md)、[爱国者 X99-D3MAX](Aigo-X99-D3MAX/README.md)、[劲鲨 X99 V1.0](Jingsha-X99-V1.0/README.md)。
- 将 10 款未实机测试主板升级至 `A134C001` v5，并为已验证主板额外提供可选 `*_V5` 镜像。
- 标记 **[华南 X99-AD3](Huananzhi-X99-AD3/README.md)** 与 **[精粤 X99M-PLUS D3 V4.1/V4.2](Jingyue-X99M-PLUS-D3-V4.1/README.md)** 为 `✅ 社区已实测`；补充 **[精粤 X99-TI D3 PLUS / TI D4 PLUS](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md)** D4 兼容性说明。
- 重构首页按品牌分表展示，接入玩家实测打卡入口、官网门户自动同步（`.github/workflows/notify-portal.yml`）与深浅自适应品牌 Logo，并归档早期非原生 ReBAR 版 `Huananzhi-X99-TF-V3.0`。

---

## 2026-12-07

- 全系新增 **`_DEF` 原版默认伴随版**（`*_DEF.ROM` / `*_DEF_8M.bin`），完整保留魔改功能但默认开启 CSM，解决无 UEFI GOP 老显卡黑屏问题；**[华南 X99-TF V3R](Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md)** 升级至 `SnowMod v5`。
- 新增 **[梅捷 Soyo X99E-D3](Soyo-X99E-D3/README.md)**（含 `_DEF` 变体）。
- **[华南 X99-QD4](Huananzhi-X99-QD4/README.md)** 切回原厂 `PpmInitialize` + 经典 `A134C001`（`SnowMod-QD4-12`）并标记为 `✅ 社区已实测`。
- 修复科脑 `X99-EV3` 四重存储 CSM / UEFI OpROM 默认值同步；全面升级 Windows 刷写与微码切换 `.bat` 脚本交互界面，并重构各主板文档。

---

## 2026-12-06

- 新增 **[华南 X99-F8 V5.0](Huananzhi-X99-F8-V5.0/README.md)**、**[Kingbox X99 Ultra D4](Kingbox-X99-Ultra-D4/README.md)** 与 **[Kingbox X99 Ultra D3](Kingbox-X99-Ultra-D3/README.md)**。
- 为 **[HSGM X99-PF7](HSGM-X99-PF7/README.md)** 新增原生 `PciBus` ReBAR 变体 `PF7ZH_NATIVE`。
- 全系优化中英对照翻译与校验值同步；修复 `X99-AD3` 内存时序菜单跳转（`FormId 0x0081`）、绑定 `X99-QD4` ReBAR 开关至 `Above 4G Decoding`，并同步 8 款主板 AMITSE `$SPF` 默认值。

---

## 2026-12-04 ～ 2026-12-05

- 新增 **[华南 X99-QD4 V1.0](Huananzhi-X99-QD4/README.md)**、**[精粤 X99M-PLUS D3 V3.1/V4.0](Jingyue-X99M-PLUS-D3-V4.0/README.md)**、**[昂迅 X99-DD41 V1.0（双路）](Angxun-X99-DD41-V1.0/README.md)**、**[昂迅 X99-P8D3](Angxun-X99-P8D3/README.md)**、**[华南 X99-BD3](Huananzhi-X99-BD3/README.md)**、**[科脑 X99-D3M4](Koenao-X99-D3M4/README.md)**、**[劲鲨 X99-8D3（双路）](Jingsha-X99-8D3/README.md)**、**[劲鲨 X99-D8I-PLUS](Jingsha-X99-D8I-PLUS/README.md)**。
- 修复 `D4M4`、`X99M-PLUS D4` 与 `8D3-2.5G` 固件的 LZMA 未压缩大小头字段。

---

## 2026-12-02 ～ 2026-12-03

- 仓库正式更名为 **Snow X99（SnowMod-X99BIOS）**，全系接入统一品牌标识、SMBIOS DXE 与开机 Logo；统一 `Envinda → KOENAO`（科脑）命名。
- 新增 **[精粤 X99M GAMING D3/ARGB](Jingyue-X99M-GAMING-D3-ARGB/README.md)**；强制统一所有 Windows `.bat` 与 `fparts.txt` 为 CRLF 换行。
