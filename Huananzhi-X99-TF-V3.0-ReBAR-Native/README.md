# 华南金牌 X99-TF V3R（定制版 BIOS）

> **适用主板**：HUANANZHI X99-TF V3.0（同代早期 V1 / V2 通常兼容，16 MB SPI Flash；严禁刷入 V6.0 硬件批次）  
> **验证状态**：✅ 已实机验证  
> **快速入口**：[📦 下载 Release 刷写套件 (X99-TF-V3R-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/X99-TF-V3R-flash-kit.zip) ｜ [English](README_EN.md)

基于长期实机验证的 V3.0 稳定硬件底座深度定制，精确移植官方 V6.0 原生 Resizable BAR 引擎并升级为 **SnowMod v5** 动态鸡血与三路负压调节。刷完加载默认值即可开箱享受全核睿频、简体中文界面与免工具原生 ReBAR，彻底告别 `ReBarState.exe`。

---

## ✨ 刷完能带来什么？

- **E5 v3 全核动态鸡血（支持菜单随时限频）**：开机自动识别 CPU 并解锁全核最高睿频（保持 `0` 即满血，也可在 BIOS 内直接手动限频降温），智能放宽功耗墙；换插 E5 v4 时自动跳过倍频解锁，无需重刷固件。
- **三路独立负压调节（SnowMod v5）**：支持处理器核心（IA）、环形总线（CLR）与非核心/系统代理（SA）三路独立负压降压（`5–110 mV`，`5 mV` 步进），默认 `0 mV` 零风险起步且**`偏移符号` 已默认设为 `[-]`**。
- **移植 V6.0 原生 Resizable BAR（免工具）**：移除外挂 `ReBarDxe`，开机默认启用 `大于 4G 地址解码` 与 `显存智取支持 (ReBAR)` 并关闭 CSM；即使扣电池清 CMOS，进系统后也**无需再运行 `ReBarState.exe`**。
- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，显示锐利清晰、全固件 0 缺字。
- **V3.0 稳定硬件底座 + V6.0 稳定性优化**：完整保留 2021 版 Realtek 网卡驱动、NVMe 与 `NCT5532D` 温控风扇链路，同时默认关闭 `PCH DMI ASPM`、`PCIe L1 Substates` 与 `MemTest`，附带微软签名级 Win11 24H2/25H2 微码旁路脚本。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **严禁跨代刷入 V6.0 硬件批次**：本固件基于 `TFV30JX` 定制，已在 `X99-TF V3.0` 实机验证通过；按社区经验同代 `V1 / V2` 通常也可兼容，但**无论 V1 / V2 / V3 均严禁刷入 `V6.0` 主板**（供电 PWM、时钟芯片与分区布局不同，可能导致设备失效或无法点亮）。跨版本升级刷完后**务必**清 CMOS 或加载默认值以清除旧 NVRAM 残留。
> 2. **刷写时请在 `[1]` 甜点默认版 与 `[2]` 原版默认版（`_DEF`）之间选对版本**：
>    - **`[1]` 甜点默认版**（`TFZH_V3R_8M.bin` / `TFZH_V3R.ROM`，绝大多数用户首选）：默认开启鸡血总开关、C2 封装限制（关 C6）、纯 UEFI（关 CSM）与原生 ReBAR，适合近十年支持 UEFI GOP 的主流显卡。
>    - **`[2]` 原版默认版**（`TFZH_V3R_DEF_8M.bin` / `TFZH_V3R_DEF.ROM`，老显卡/无 GOP 亮机卡专用）：完整保留全部魔改功能，但恢复原厂默认设置（**默认开启 CSM、关闭 Above 4G/ReBAR**），避免老显卡刷完黑屏。
> 3. **强烈建议优先仅刷 8MB BIOS 区**：请优先使用 [`FLASH_WINDOWS_V3R_BIOS_ONLY.bat`](FLASH_WINDOWS_V3R_BIOS_ONLY.bat)，它会自动核对主板、备份当前 8MB BIOS（`BACKUP_BIOS_PRE_V3R.BIN`）并做回读校验，不动原厂 IFD/ME 区，最安全也最方便回退。

---

## 🚀 三步刷写与上手

### 第一步：备份并刷入固件

1. 将本套件解压到**纯英文短路径**（例如 `D:\TF_V3R\`）。
2. 右键 [`FLASH_WINDOWS_V3R_BIOS_ONLY.bat`](FLASH_WINDOWS_V3R_BIOS_ONLY.bat) → **以管理员身份运行**，按提示选择 `[1]`（甜点默认版）或 `[2]`（原版默认版），FPT 工具提示确认时按 `Y`。
   - 脚本会自动备份当前 8MB BIOS 至 `BACKUP_BIOS_PRE_V3R.BIN` 后写入 `TFZH_V3R_8M.bin`（或 `_DEF_8M.bin`）。
   - 如确需刷写完整 16MB 镜像，可使用 [`FLASH_WINDOWS_V3R_FULL.bat`](FLASH_WINDOWS_V3R_FULL.bat)（刷写 `TFZH_V3R.ROM`）。

### 第二步：清 CMOS 并按需调节参数

1. 刷写完成后关机断电清 CMOS，或进 BIOS 执行 **`Load Optimized Defaults`** 并保存重启，使原生 ReBAR 与新增稳定性默认项生效。
2. 开箱即为安全甜点状态（默认负压 `0 mV`），如需进一步降温提频，可进入 **`Intel 平台设置 → 超频设置`** 参考下表调节：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 推荐设置 | 作用说明（大白话） |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 全核鸡血与调压总开关；禁用可一键恢复全原厂调度 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁 CPU 最高睿频（如 E5-2696 v3 为 `38x`）；想更凉快静音可填 `36` |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步做烤机测试，甜点区间通常为 `-50 ~ -65 mV` |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` 或 `29`（默认 `0` = 自动） | 大容量多通道内存高负载下，退 1~2 档可显著提升稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 缓存与内存控制器不宜降压过猛，建议保持在 `-35 ~ -45 mV` |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 按需微调；若 CPU 步进屏蔽了 SA 调压域，引擎会自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C6 报告` | `C2 状态` / `禁用`（已默认） | 防止大幅降压后在待机或轻重负载切换瞬间掉压冻屏 |
| `电源与性能 → CPU 电源管理控制 → 长期功耗时间窗口` | `1`（默认）或 `56` | 控制 PL1/PL2 爆发时间窗口（`0–56 秒`）；145W 零售版至强设 `56` 可拉满短时突发功耗释放 |
| `电源与性能 → FIVR → SVID 调压通信支持` | `启用`（默认）或 `禁用` | 保持`启用`最稳妥；仅当散热与供电充足、需解除 `pcode` 145W 熔丝墙持续跑 `165W+` 时再设`禁用`（直发 `0x8000079A`） |
| `高级 → ACPI 设置 → ACPI 睡眠状态` | `S3 (挂起到内存)`（甜点版已默认） | 支持系统休眠唤醒后经 `A134S3Pei` 自动恢复全核睿频、降压与功耗墙 |

> [!WARNING]
> **调压务必确认符号：`偏移符号` 必须为 `[-]`（负压）！**  
> 本版 SnowMod v5 已将 IA / CLR / SA 的 `偏移符号` **默认设为 `[-]`**（支持 `5–110 mV`，`5 mV` 步进）。引擎禁止正压超压，若符号选为 `[+]` 将被直接跳过不生效。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Win11 微码安全旁路

1. 进入 Windows 后，运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 并按 `Y` 启用微软签名微码旁路（**切勿直接手动删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win11 24H2/25H2 会触发开机蓝屏修复循环）。
2. 本版已内置 V6.0 原生 ReBAR，**无需再运行 `ReBarState.exe`**。重启电脑后，用 GPU-Z、HWiNFO 或 FanControl 确认 ReBAR 显示 `Enabled` 及全核频率、温度风扇正常即可。

---

## ❓ 常见问题与回退

**Q：刷完后黑屏、进不了 BIOS 或老显卡无显示怎么办？**  
A：甜点版默认关闭了 CSM（纯 UEFI 模式）。如果你的显卡是不支持 UEFI GOP 的老旧亮机卡，刷写时请在脚本里选择 `[2]` 原版默认版（`TFZH_V3R_DEF_8M.bin`），或尝试更换支持 UEFI 的显卡 / DisplayPort 接口进入 BIOS 开启 CSM。

**Q：系统里 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次核对以下几点：
1. 刷完后是否执行了清 CMOS 或 **`Load Optimized Defaults`**（清除旧版 `ReBarDxe` 的 NVRAM 变量残留）；
2. BIOS 中 `高级 → PCI 子系统设置` 下的 `大于 4G 地址解码` 和 `显存智取支持 (ReBAR)` 是否均为启用，且 `CSM` 为禁用；
3. Windows 系统盘是否为 GPT 分区 + 纯 UEFI 启动（非 Legacy），以及显卡硬件与驱动本身是否支持 ReBAR。本版无需使用 `ReBarState.exe`。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
- **回退到刷机前的 BIOS**：以管理员身份在套件目录打开终端，执行以下命令刷回刷机前自动备份的 8MB 镜像：
  ```bat
  fptw64.exe -f BACKUP_BIOS_PRE_V3R.BIN -bios
  ```
- **回退到官方原厂底包**：使用本目录内官方原厂 16MB 底包 [TFV30JX.bin](bak/TFV30JX.bin)，将其复制到当前目录并执行：
  ```bat
  fptw64.exe -f TFV30JX.bin
  ```
- **还原 Windows 原版微码**：运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 并按 `R` 即可一键无损恢复。

---

## 📸 实机效果图

以下 8 张均为 **HUANANZHI X99-TF V3.0 + `V3R` 固件** 实机拍摄（BIOS 照片已按显示器黑框透视校正并缩放至 1920 px 宽，GPU-Z 为原图）。

![主菜单实机效果图](screenshots/01-main-menu.jpg)  
*主菜单实机参考图（初版实拍）：当前新版镜像已调整为 `项目版本` 显示 `V3.0-ReBAR-Native`、`固件版本` 显示 `V3R` 仓库建立日期 `2026-11-29`，并在菜单界面单独隐藏原厂 `构建日期和时间`（`06/06/2022 23:58:08`）以避免误解，右栏常驻 `[System Language]` 与 GitHub 项目地址*

<details>
<summary>📷 点击展开：更多 BIOS 设置与 GPU-Z 实机验证截图（共 7 张）</summary>

| | |
| :---: | :---: |
| ![PCI 子系统设置](screenshots/02-pci-subsystem-rebar.jpg)<br>**高级 → PCI 子系统设置**：`大于 4G 地址解码` 默认启用，其下新增独立开关 `显存智取支持 (ReBAR)`，右栏为 `[Re-Size BAR Support]` 说明 | ![Intel 平台设置](screenshots/03-intel-platform-setup.jpg)<br>**Intel 平台设置**：处理器、内存、IIO、PCH 等子菜单入口，光标停在 `超频功能总开关`（右栏 `[OverClocking Feature]`） |
| ![核心电压偏移](screenshots/04-core-voltage-offset.jpg)<br>**处理器核心 (Core)**：`核心电压偏移` 项，右栏 `[Core Voltage Offset]` 标注 `-20 ~ -110 mV`、`5 mV` 步进 | ![环形总线电压偏移](screenshots/05-clr-voltage-offset.jpg)<br>**环形总线 (CLR/Ring)**：`环形总线电压偏移` 项，右栏 `[CLR Voltage Offset]` 说明经 OC Mailbox 下发至 `MSR 0x150` Plane 2 |
| ![核心电压偏移已设 65 mV](screenshots/06-core-voltage-offset-65mv.jpg)<br>**核心电压偏移实测值**：偏移量填 `65`、符号 `[-]`，即 IA 负压 `-65 mV`（大内存稳定甜点区间） | ![环形总线最大倍频](screenshots/07-clr-max-oc-ratio.jpg)<br>**环形总线最大倍频**：默认 `0` 自动取硬件上限 `30x`，右栏 `[CLR Max OC Ratio]` 说明可填 `12–38` 手动限频与 `MSR 0x620` 下发 |

### 系统内验证：Resizable BAR 已生效

<img src="screenshots/08-gpuz-rebar-enabled.png" alt="GPU-Z Resizable BAR 已验证启用" width="470">

*GPU-Z（TechPowerUp GPU-Z 2.71.0，AMD Radeon RX 7900 XT）`PCI-Express Resizable BAR` 显示 **Enabled**；下方 `Resizable BAR Requirements` 各项前置条件全部为 **Yes**：`GPU Hardware Support` / `Above 4G Decode enabled in BIOS` / `Resizable BAR enabled in BIOS` / `CSM disabled` / `Boot from GPT` / `64-Bit Operating System` / `Windows running in UEFI Mode` / `Graphics Driver Support`，`BAR0` 已扩展至 `32768 MB`。这正是本版 `Above 4G` + `CSM Off` + 原生 ReBAR 默认项共同作用的结果，且全程**未运行 `ReBarState.exe`**。*

</details>

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **V3.0 稳定硬件底座全保留（零兼容性妥协）**
   - **只动 8MB BIOS 关键模块**：Flash Descriptor、ME（`0x000000..0x7FFFFF`）、DMI 机型信息、开机 LOGO 与微码卷 FV3（`0xDA0000..0x1000000`）均与官方原片逐字节一致（原生不含 `0x306F2` 微码，POST 阶段天然保持 `MSR 0x8B = 0`；同时保留较新的 E5 v4 `0x406F1 rev 0x0B000038` 微码）；
   - **2021 版 Realtek UEFI UNDI 网卡驱动（`8D59EBC8`）**：在开启 `Above 4G Decoding` + `Resizable BAR` + 纯 UEFI（`CSM Disabled`）环境下，插着网线冷启动/重启直进系统，彻底杜绝跨代旧版驱动卡 POST `9A` 的问题；
   - **完整 `NCT5532D` 监控与全栈 NVMe**：完整保留 `NCT5532DPeiInit` / `SioDxeInit` / `SBPEI` 传感器链路与 `Nvme` / `NvmeSmm` / `NvmeDynamicSetup` 模块组，BIOS、LibreHardwareMonitor、FanControl 均可准确读取主板温度与 PWM 风扇转速。
2. **移植 V6.0 原生 Resizable BAR 引擎（彻底告别外挂工具）**
   - **内核级 `PciBus` 原生驱动**：从官方 V6.0（`TFV60.bin`）提取原生 `PciBus`（`3C1DE39F`）模块并完成针对 V3.0 变量结构的二进制重定位，直接移除外挂 `ReBarDxe`；
   - **清 CMOS 免工具自动生效**：将 `ResizeBarSupport` 与菜单中的 `Above 4G Decoding`（默认 `Enabled`）深度绑定，**即使扣电池清 CMOS 或恢复出厂默认设置，也无需再进系统运行 `ReBarState.exe`**，开机即自动激活大显存智取。
3. **专业术语精修中英对照与批注 UI + 全量 Help 精校**
   - **左栏精简硬件级中文**：基于原厂英文逐项精译，严格区分 `环形总线 (CLR/Ring)` 与 `非核心/系统代理 (Uncore)`，统一将 `IntelRCSetup` 规范译为 `Intel 平台设置`，标准总线/协议缩写保持简洁不折行；
   - **右栏 Help 英文对照 + 实效批注**：全量精译帮助说明并在首行置顶 `[Original English Name]` 便于随时对照原厂术语，在超频、调压、功耗墙与 C-State 等关键项补充 `[本固件]` 实际生效边界提示；
   - **内置 `SimSun 16px` 1bpp 点阵字库**：完整收录 `958` 个窄/宽字形，覆盖全部设置项、帮助说明与快捷键提示，实机显示锐利清晰、全固件 **0 缺字**。
4. **`A134C001` v5 全动态鸡血与三路调压引擎 + `PpmInitialize` 防覆写**
   - **总闸门可控**：绑定 `超频功能总开关`（`OverClocking Feature`，默认 `启用`），设为 `禁用` 时一键跳过全部倍频与电压写入；
   - **IA / CLR / SA 三路独立负压调节**：独立读取核心（Plane 0 `0x80000011`）、环形总线（Plane 2 `0x80000211`）与非核心/系统代理（Plane 3 `0x80000310` 探测后写 `0x80000311`）电压偏移，支持 **`5–110 mV`**（`5 mV` 步进），写前后轮询 `MSR 0x150[63] RUN_BUSY`，默认 `0 mV` 零风险起步且 **`偏移符号` 默认已是 `[-]`**；
   - **SDM 标准自检 + 免重刷动态倍频**：严格按 `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` 识别 Haswell-EP（`0x306F2`）并自动读取熔丝最高睿频（如 E5-2696 v3 满血 `38x` 核心 / `30x` 环形总线），菜单保持 `0` 即自动满血，也可随时在 BIOS 内手动限频（如核心 `36x`、CLR `28/29x`）而无需反复改固件重刷；
   - **IFR 功耗墙优先 + `Tau` 时间窗口 + `SVID` 通信直控 + `PpmInitialize` 防覆写**：解锁 `Form 0x3C0`（PL1/PL2/`Tau`）与 `CPU C State` 菜单；`MSR 0x610` 采用 `IFR 用户优先（钳位 300W/350W）+ 205W/230W 兜底`，在 `PL1 手动指定=启用` 且 `长期功耗时间窗口 (0x13B8) > 0` 时按 Intel 指数表编码并写入 `MSR 0x610[23:17]` 与 PCU CSR `0x0A0040E8[23:17]`（`1–56 s`）；并新增 `SVID 调压通信支持 (0x168D)` 直控逻辑（即使非 XE 至强导致原厂 `OcInit` 在 `0x03DC` 提前退出，当设为`禁用`时仍由 `A134C001` 直发 OC Mailbox `0x13` 写入 `0x8000079A` 屏蔽 SVID IMON 上报以解除 `pcode` 145W 功耗墙）；配合 `PpmInitialize (3FFCAE95)` 三点补丁跳过覆写与锁定，最后置位 `MSR 0x194[20]` (`OC_LOCK`) 并记录 UEFI 诊断变量 `TFV3RA134Dg`（`SnowModBrandDxe` 更新为 `SnowMod-TF-V3R-v5.1`）。
   - **S3 睡眠唤醒全状态恢复（`A134S3Pei`）**：在 `FV[2]` 末尾空闲 `PAD` 槽位（`0xE93710`，紧邻 `VTF` 之前，按 XIP 基址重定位并保持 `17088572` 微码与 `VTF` 偏移不变）注入 32 位 PEI 驱动 `A134S3Pei`（`A134C001-0002-...`）。当 `BootMode == BOOT_ON_S3_RESUME (0x11)` 时，在 `DxeIpl → S3Resume2Pei` 执行 BootScript 与 `PiSmmCpuDxeSmm` 锁定 `MSR 0x194[20]` 前读取 `IntelSetup`，自动恢复 `MSR 0x1AD/1AE/1AF`、`MSR 0x620`、`MSR 0x150` 三路负压与 SVID 状态，以及 `MSR 0x610` / PCU PCI `Dev 30 Fun 0` `0xE8/0xEC` 功耗墙与 `Tau`。
5. **四路默认库同步 + V6.0 稳定性调优（开箱即用）**
   - 同步写入 `FV0 NVAR`、`9221315B`、`FE612B72`（`$SPF`）与 `ABBCE13D`/`Setup` IFR 四套默认存储，清 CMOS 后即自动加载全套甜点配置：
   - **超频与低负载稳压预设**：默认开启 `OverClocking Feature`、`Overclocking Lock = Disable`、`CPU C State = Enable`、`Package C State limit = C2 state`（防止大幅负压下轻重负载切换掉压冻屏）、`CPU C6 report = Disable`、`CSM Support = Disabled`、`Above 4G Decoding = Enabled`、`ACPI Sleep State = S3 (挂起到内存)`（甜点版；`_DEF` 保持禁用挂起）；
   - **同步 V6.0 PCIe / 内存稳定性默认项**：默认关闭 `PCH DMI ASPM` 与 `PCIe Root Port 1~8 L1 Substates`（降低独显与 NVMe 节能状态切换延迟及掉卡风险），默认设置 `MemTest = Disable` 与 `Command Timing = Auto`（加快大容量多通道内存自检启动并提升兼容性）。
6. **配套 Win11 24H2 / 25H2 微软签名级微码旁路脚本**
   - 附带 `WIN11_MCUPDATE_TOGGLE.bat`，采用系统同目录微软 WHQL 内核签名的 `mcupdate_AuthenticAMD.dll` 原位覆盖 `mcupdate_GenuineIntel.dll`（自动双备份并恢复 `TrustedInstaller` 权限），彻底规避 Win11 新版系统直接删改微码 DLL 导致的开机蓝屏修复循环。
7. **实机诊断结果**
   - 已在 HUANANZHI X99-TF V3.0 实机刷入并验证通过——开机自动开启 Resizable BAR，无需运行 `ReBarState.exe`；V3.0 网卡、NVMe、NCT5532D 风扇/温度监控全部正常；**SnowMod v5** 实机诊断 `TFV3RA134Dg = 0x000013BE`（IA/CLR/SA 三路负压、`MSR 0x610` + PCU CSR `0x0A0040E8/EC` 同步、全核睿频与 `OC_LOCK` 全部命中且无锁定标志）。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Huananzhi-X99-TF-V3.0-ReBAR-Native/
├─ TFZH_V3R.ROM                     # 16MB 完整镜像（V3.0 稳定基底 + 原生 ReBAR + 稳定性默认项）
├─ TFZH_V3R_DEF.ROM                 # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ TFZH_V3R_8M.bin                  # 对应 8MB BIOS 区镜像（推荐仅刷此区）
├─ TFZH_V3R_DEF_8M.bin              # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_V3R_BIOS_ONLY.bat  # Windows 推荐：备份并仅刷写 8MB BIOS 区
├─ FLASH_WINDOWS_V3R_FULL.bat       # Windows 整片：备份并刷写 16MB 完整镜像
├─ WIN11_MCUPDATE_TOGGLE.bat        # Windows 11 24H2/25H2 微软签名微码安全旁路脚本
├─ fpt.exe / fptw64.exe / ...       # 官方 FPT 9.1 刷写工具链
├─ screenshots/                      # 实机 BIOS 界面效果图（8 张）
├─ README.md / README_EN.md         # 中英文说明文档
├─ bak/
│  └─ TFV30JX.bin                   # 官方原厂 V3.0 16MB 底包备份
└─ （免工具）                        # 已移植原生 ReBAR，不再需要 ReBarState.exe
```

| 文件 | 大小 (Bytes) | MD5 |
|---|---:|---|
| **`TFZH_V3R.ROM`** | 16,777,216 | `a27b8ed9705f50157a422a3093bcb20c` |
| **`TFZH_V3R_DEF.ROM`** | 16,777,216 | `14be54d00f932a62c340ec1b5e9b7bf2` |
| **`TFZH_V3R_8M.bin`** | 8,388,608 | `b842e0f1c748731f87780b54110a76ea` |
| **`TFZH_V3R_DEF_8M.bin`** | 8,388,608 | `e814e81857dbd569f0c193b162a593cd` |
| [`bak/TFV30JX.bin`](bak/TFV30JX.bin) | 16,777,216 | `e874c4531a47c5202b715ea670d763e2` |

* `TFZH_V3R.ROM` SHA-256：`c282029ade0c80df08a2df6a4176f379be8a95c26f92d415ed9f41dd4b9d4e83`
* `TFZH_V3R_8M.bin` SHA-256：`de042f6a740f883a3012fa6a836ef9b5b37d4c75cf3619c357e605788e98a3be`
* `TFZH_V3R_DEF_8M.bin` SHA-256：`f16f6f9d82ce206cb0ec67dab702a26cb7635ed03de865d5cefbd6d221e92d72`
* `TFZH_V3R_DEF.ROM` SHA-256：`6ad83f3e76e81bc0c7a17b09c2c434390476f4f48d224afefcd884c459680d9e`
* [`bak/TFV30JX.bin`](bak/TFV30JX.bin) SHA-256：`8a83a33eb4ec383c0a5c2342b1851638e137b5935679630c7e03e18a9d96e4d5`

</details>
