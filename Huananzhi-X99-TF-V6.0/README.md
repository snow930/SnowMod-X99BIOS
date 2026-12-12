# 华南金牌 X99-TF V6.0（定制版 BIOS）

> **适用主板**：HUANANZHI X99-TF V6.0（Intel C612，16 MB SPI Flash，`$FID = HN368001`）  
> **验证状态**：⚠️ 暂未实机测试  
> **快速入口**：[📦 下载 Release 刷写套件 (X99-TF-V60-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/X99-TF-V60-flash-kit.zip) ｜ [固件库主板页](https://snow930.github.io/boards/huananzhi-x99-tf-v6-0/)

基于华南金牌 **X99-TF V6.0** 官方 BIOS `TFV60.bin`（2026-04-17，`$FID = HN368001`）深度定制。保留 V6.0 原厂全部硬件特性与原生 ReBAR，加入中英对照与批注菜单、动态 E5 v3 全核鸡血、IA/CLR/SA 三路负压（`A134C001` v5）以及隐藏超频与内存菜单解锁。

---

## ✨ 刷完能带来什么？

- **E5 v3 全核动态鸡血 + E5 v4 直插兼容**：精准清理 `0x306F2` 微码并保留 `0x406F1`（rev `0x0B00002E`，Broadwell-EP E5 v4 正式版），开机自动解锁全核睿频（默认 `0` 自动满血，也可在菜单手动限频）并放宽功耗墙，插 E5 v4 自动跳过倍频解锁。
- **三路独立负压调节 + 隐藏菜单解锁**：内置 `A134C001` v5 引擎（配合 `PpmInitialize` 3 点补丁解除功耗墙锁定，与 `X99-T8 V6.0` 一致），支持核心（IA）、环形总线（CLR）与非核心/系统代理（SA）独立负压调节（`-5 ~ -110 mV`，`5 mV` 步进，默认 `0 mV` 起步），并解锁 Xeon E5 被隐藏的 `超频功能总开关`、`页面策略 / 内存训练` 与 `XE 倍频限制` 菜单。
- **V6.0 官方原生 Resizable BAR（免工具）**：启用 V6.0 `PciBus` 原生 ReBAR 引擎（`Setup[0x42] Above 4G` / `Setup[0x43] Re-Size BAR`），甜点版（`TFZH_V60`）默认开启 `Above 4G` 与 `Re-Size BAR 显存智取`、关闭 CSM，并把 **`Storage / Video / Other PCI OpROM` 全部设为 `UEFI`**，清 CMOS 后开箱生效，**无需运行 `ReBarState.exe`**。
- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置同源 `SimSun 16px` 点阵字库，全固件 **0 缺字**。
- **完整保留 V6.0 原厂特性 + Win11 旁路脚本**：原厂 `DAF4BF89` SMBIOS 静态数据（`HUANANZHI / X99-TF / V6.0 / HNZ-202604172026`）与主板 DMI 标识保持不变，TPM / SmartFan / RTC 定时开机 / NVMe 信息页等 V6.0 原厂功能模块全部保留，并附带微软签名级 Win11 24H2/25H2 微码安全旁路脚本 `WIN11_MCUPDATE_TOGGLE.bat`。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **⚠️ 严禁与 X99-TF V1/V2/V3 互刷！** 本固件仅限 **HUANANZHI X99-TF V6.0**（`$FID = HN368001`，Intel C612，16 MB SPI Flash）使用。**X99-TF V6.0 与 X99-TF V1.0 / V2.0 / V3.0 硬件设计不同，严禁互刷**（V6.0 不可刷 V1/V2/V3 固件，V1/V2/V3 亦不可刷本 V6.0 固件，含本目录的 `_DEF` 版），刷错会导致无法点亮或部分设备失灵。
> 2. **核对主板型号与未实机提醒**：当前处于 **⚠️ 暂未实机测试** 状态，虽已通过全部底层校验（前 8MB 与原厂逐字节一致、FV/FFS 校验和全 `PASS`、`0x306F2` 已清除且 `FIT` / `MPDT` 完好），仍请务必确认主板丝印为 `X99-TF V6.0`、SPI Flash 为 16 MB，并做好备份后再动手。
> 3. **刷写时请在 `[1]` 甜点默认版 与 `[2]` 原版默认版（`_DEF`）之间选对版本**：
>    - **`[1]` 甜点默认版**（`TFZH_V60_8M.bin` / `TFZH_V60.ROM`，绝大多数用户首选）：默认开启鸡血总开关、C2 封装限制（关 C3/C6）、纯 UEFI（关 CSM、`Storage / Video / Other PCI OpROM = UEFI`）与原生 ReBAR，适合近十年支持 UEFI GOP 的主流显卡。
>    - **`[2]` 原版默认版**（`TFZH_V60_DEF_8M.bin` / `TFZH_V60_DEF.ROM`，老显卡/无 GOP 亮机卡专用）：完整保留全部魔改功能，但恢复原厂默认设置（**默认开启 CSM、`Legacy` OpROM、关闭 Above 4G/ReBAR**），避免老显卡刷完黑屏。
> 4. **强烈建议优先仅刷 8MB BIOS 区**：请优先使用 [`FLASH_WINDOWS_TF_V60_BIOS_ONLY.bat`](FLASH_WINDOWS_TF_V60_BIOS_ONLY.bat)（仅刷后 8MB BIOS 区，不动原厂 IFD/ME，自带备份与 `fc /b` 回读校验），比整片刷写更安全也更方便回退；如确需写入完整 16MB 镜像再使用 [`FLASH_WINDOWS_TF_V60_FULL.bat`](FLASH_WINDOWS_TF_V60_FULL.bat)。

---

## 🚀 三步刷写与上手

### 第一步：备份并刷入固件

1. **Windows 方式（推荐仅刷 8MB）**：将 `Huananzhi-X99-TF-V6.0` 放到**纯英文短路径**（例如 `D:\TF_V60\`），右键 [`FLASH_WINDOWS_TF_V60_BIOS_ONLY.bat`](FLASH_WINDOWS_TF_V60_BIOS_ONLY.bat) → **以管理员身份运行**，按提示选择 `[1]`（甜点默认版）或 `[2]`（原版默认版），FPT 工具提示确认时按 `Y`。
   - 脚本会自动备份当前 8MB BIOS 为 `BACKUP_BIOS_PRE_TFV60.BIN` 后刷入 `TFZH_V60_8M.bin`（或 `_DEF_8M.bin`）。
   - 如确需整片刷写 16MB，可运行 [`FLASH_WINDOWS_TF_V60_FULL.bat`](FLASH_WINDOWS_TF_V60_FULL.bat)（刷入 `TFZH_V60.ROM`，备份为 `BACKUP_PRE_TFV60.BIN`）；DOS 下可引导至 FreeDOS 运行 [`X_TF_V60.bat`](X_TF_V60.bat) 并按 `Y`。
2. **FPT 报错提示**：若出现 `Error 280`（ME/描述符区域被锁定），属正常硬件保护，请改用 `*_BIOS_ONLY.bat` 仅刷 8MB BIOS 区；若出现 `PCH 0x...` 读失败，请确认已关闭「BIOS 写保护跳线 / 写保护开关」并重试。

### 第二步：清 CMOS 并按需调节参数

1. 刷完关机拔电清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启。
2. 此时超频开关、`Above 4G`、`Re-Size BAR`、`CSM Off`、`OpROM = UEFI` 与 `C2` 封装限制均已默认生效（默认负压 `0 mV` 零风险）。如需进一步降压降温，请进入 **`Intel 平台设置 → 超频设置`** 参考下表调节（大容量 / 多通道内存尤其建议稳妥起步）：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 推荐设置 | 作用说明（大白话） |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关；关闭即一键恢复原厂调度 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；长时满载若想降温可手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机测试，逐步探底 |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` 或 `29`（默认 `0`=30） | 大内存高负载下退 1~2 档可提升缓存与内存控制器稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 建议适度留余量，避免降压过深报 WHEA |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 运行前自动探测 `0x80000310`，若零售步进屏蔽则安全跳过（`-5 ~ -110 mV`） |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C6 报告` | `C2 状态` / `禁用`（已默认） | 防止大幅负压下在轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压务必注意符号：`偏移符号` 必须选 `[-]`（负压降压）！**  
> 本版 `A134C001` v5 引擎支持 `-5 ~ -110 mV`（`5 mV` 步进），若 `偏移符号` 留在 `[+]`，对应的电压偏移将无效。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Win11 微码安全旁路

1. 进入 Windows 后，双击运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 并按 `Y` 启用微软签名微码旁路（**切勿直接手动删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win11 24H2/25H2 会触发开机修复循环）。
2. 本版采用 V6.0 原生 ReBAR，**无需运行 `ReBarState.exe`**。重启电脑后，用 HWiNFO / CPU-Z / GPU-Z 确认全核睿频、独立负压与 Resizable BAR 均已生效即可。

---

## ❓ 常见问题与回退

**Q：刷完后黑屏、进不了 BIOS 或老显卡无显示怎么办？**  
A：甜点版默认关闭了 CSM（纯 UEFI）。如果你使用的是不支持 UEFI GOP 的老旧亮机卡，请在刷写脚本中选择 `[2]` 原版默认版（`TFZH_V60_DEF_8M.bin`），或更换支持 UEFI 的显卡进入 BIOS 开启 CSM。

**Q：系统里 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或进 BIOS 按 `F3` 加载优化默认并按 `F4` 保存；
2. BIOS 中 `Above 4G Decoding`（`大于 4G 地址解码`）和 `Re-Size BAR Support`（`Re-Size BAR 显存智取`）是否均处于启用状态，`CSM` 是否关闭，`Storage / Video / Other PCI OpROM` 是否为 `UEFI`；
3. 系统是否为 GPT 分区 + UEFI 模式启动，以及显卡硬件和驱动是否支持 ReBAR。本版无需运行 `ReBarState.exe`。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
- **回退到刷机前的 BIOS**：以管理员身份在套件目录打开终端，执行以下命令刷回刷机前自动生成的 8MB 备份：
  ```bat
  fptw64.exe -f BACKUP_BIOS_PRE_TFV60.BIN -bios
  ```
- **回退到官方原厂底包**：将本目录下的官方原厂 16MB 镜像 [`bak/TFV60.bin`](bak/TFV60.bin) 复制到当前目录并执行：
  ```bat
  fptw64.exe -f TFV60.bin
  ```
- **还原 Windows 原版微码**：运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 并按 `R` 即可一键无损恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

按 [X99-TF V3R 魔改版](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) 体系，基于华南金牌 **X99-TF V6.0** 官方 BIOS `TFV60.bin`（2026-04-17，`$FID = HN368001`）深度定制：

1. **原厂基底 + 完整保留 `X99-TF V6.0` 硬件与 DMI 标识**：
   - `TFZH_V60.ROM` 前 8 MB（Flash Descriptor / IFD + Intel ME）与官网原版 `TFV60.bin` **逐字节一致**（已校验），`TFZH_V60_8M.bin` 严格等于 `TFZH_V60.ROM[0x800000:]`；
   - 后 8 MB BIOS 区完整保留官方 `DAF4BF89` SMBIOS 静态数据（`HUANANZHI / X99-TF / V6.0 / HNZ-202604172026`，实测模块内容与原厂逐字节一致），底层硬件描述严格以固件实测为准：**HUANANZHI / X99-TF / V6.0 / HN368001**，Intel **C612** 芯片组，**16 MB SPI Flash**；
   - 随附官网 X99-TF V6.0 版 `fparts.txt`（覆盖 `W25Q128`、`EN25QX128A`、`FM25W128`、`XM25QH128D`、`GD25Q128E` 等 16 MB SPI 芯片）。
2. **`A134C001` v5 全动态菜单联动鸡血与 IA/CLR/SA 三路独立负压引擎**：
   - 完整重定位适配 V6.0 `IntelSetup` 结构体（`DataSize = 0x17A4`、`OverClocking Feature = 0x15F8`、`Core Max OC Ratio = 0x161A`、`Core Voltage Offset = 0x161E/0x1620`、`CLR Max OC Ratio = 0x1655`、`CLR Voltage Offset = 0x1659/0x165B`、`CLR Min Ratio = 0x1780`、`Overclocking Lock = 0x13B6`）；
   - 已对 `PpmInitialize`（`sigB`）应用 3 点安全补丁并重算 PE `CheckSum`，解除 `ExitPmAuth` 功耗墙锁定与 CSR 覆写，使 `A134C001` v5 的 `MSR 0x610` RMW + PCU CSR `0x0A0040E8/EC` 设置稳定生效（⚠️ 暂未实机测试）；
   - **总闸门**：绑定 `超频功能总开关`（默认 `启用`），设为 `禁用` 即可一键跳过全部调压与鸡血修改；
   - **IA / CLR / SA 三路独立负压**：动态读取核心/环形总线/SA 偏移设置，独立写入 `MSR 0x150` Plane 0 / Plane 2 / Plane 3（Domain 3 先以 `0x80000310` 探测再写 `0x80000311`，支持 `-5 ~ -110 mV`，`5 mV` 步进，默认 `0 mV` 零风险）；
   - **SDM 标准硬件自检**：严格按 `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` 检测，仅当 `CPUID == 0x306F2` 且 `MSR 0x8B == 0` 时执行 Haswell-EP 全核睿频解锁；更换 E5 v4 等带微码 CPU 时自动跳过倍频解锁；
   - **IFR PL1/PL2 功耗墙同步**：读取 IFR 中设定的 PL1/PL2（未启用回退 `205W / 230W`，上限钳位并保证 `PL2 >= PL1`）写入 `MSR 0x610` 与 PCU CSR。
3. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插）**：
   - 从微码 FFS 与 FIT 表中彻底移除 `0x306F2`（Haswell-EP 正式版微码），完整保留 `0x306F1`、`0x406F0` 与 **`0x406F1` rev `0x0B00002E`（Broadwell-EP E5 v4 正式版）**，剩余条目前移对齐并同步更新 `FIT` Type `0x01` 指针，**`MPDT` 结构完整保留**；
   - `x99_rom_inspect.py verify` 全项 `PASS`：前 8 MB 逐字节一致、8M 切片一致、3 个顶级 FV 与全部 FFS 校验和合法、`FIT` 指针有效且 `0x306F2` 已清除。
4. **官方原生 Resizable BAR（免 `ReBarState.exe`）**：
   - 启用 V6.0 `PciBus` 内置 PCIe Extended Capability `0x15` 原生 ReBAR 引擎，`Setup` 变量 `Above 4G Decoding = 0x42`、`Re-Size BAR Support = 0x43`（均无 `SUPPRESS_IF` 门控）；
   - **甜点版 `TFZH_V60`**：默认开启 `Above 4G` 与 `Re-Size BAR`、关闭 `CSM Support`，并将 **`Storage / Video / Other PCI OpROM` 全部设为 `UEFI`**（纯 UEFI 引导链，避免 Legacy OpROM 抢占 ReBAR 资源）；
   - **原版默认版 `TFZH_V60_DEF`**：以上默认值全量回退为原厂设置（`CSM Enabled`、`Legacy OpROM`、`Above 4G / ReBAR Disabled`），便于无 GOP 老显卡点亮。
5. **`SnowMod-X99BIOS` 三层品牌印记（保留原厂 DMI 主体）**：
   - 注入 `SnowModBrandDxe`（GUID `5A90D301-99B1-4C53-A100-536E6F774D6F`，`ReadyToBoot` 期更新 Type 0 / 1 / 2 / 11）：实测固件字符串为 `SnowMod-X99BIOS (AMI)`、`SnowMod-TF-V60`、`X99-TF (SnowMod-X99BIOS)`、`V6.0 / SnowMod-TF` 与首条 OEM 串 `SnowMod-X99BIOS | Build: SnowMod-TF-V60 | https://github.com/snow930/SnowMod-X99BIOS`；
   - `AMITSE` 顶/底栏品牌串实测已替换为 `SnowMod-X99BIOS | Aptio V %x.%02x.%04x (C) %04x AMI` 与 `SnowMod-X99BIOS | Aptio Setup Utility (C) %04x AMI`（格式占位符完好）；
   - 原厂 `DAF4BF89` SMBIOS 静态数据模块（`size = 0x3F1`）**逐字节保留**，主板厂商 / 型号 DMI 主体不被覆盖。
6. **中英对照与批注菜单 + 同源 16px 点阵字库**：
   - 完整汉化 `Setup`、`PlatformSetup`（`IntelRCSetup`）与 `AMITSE`，右栏 Help 首行置顶 `[Original English Name]` 并附 `[本固件]` 生效说明；
   - 嵌入同源 `SimSun 16px` 1bpp 点阵字库，全固件 **0 缺字**（构建校验 `missing_glyphs == 0`）。
7. **四处开箱即用默认值全同步**（`FV_NVRAM`、`9221315B`、`FE612B72 ($SPF)` 及 `Setup`/`Platform` IFR）：
   - `OverClocking Feature = Enabled`、`Overclocking Lock = Disable`
   - `CPU C State = Enable`、`Package C State limit = C2 state`、`CPU C3/C6 report = Disable`
   - `Above 4G Decoding = Enabled`、`Re-Size BAR Support = Enabled`、`CSM Support = Disabled`、`Storage / Video / Other PCI OpROM = UEFI`（仅甜点版）
   - `ACPI Sleep State (S3) = Disabled`
   - 保留并默认关闭 `PCH DMI ASPM` 与 `PCIe Root Port 1~8 L1 Substates`，`MemTest = Disabled`。
8. **解锁隐藏超频与内存菜单（`Platform` IFR）**：
   - 解除 Xeon E5 非 K 处理器下对 **`超频功能总开关`（`OverClocking Feature`）** 的 `SUPPRESS_IF` 隐藏限制（`OverclockingSupport == 0 → 0xFF`），确保至强处理器在 `Intel 平台设置` 下可直接进入核心/环形总线倍频与调压菜单；
   - 同步解除 **`页面策略 / 内存训练`（`Page Policy / Memory Training`）** 与 **`XE 倍频限制`（`XE Ratio Limit`，Form `0x0381`）** 的隐藏限制，并开放 `内存时序与电压手动调节`（Form `0x0081`）。
9. **Windows 11 24H2 / 25H2 微软签名级微码安全旁路 (`WIN11_MCUPDATE_TOGGLE.bat`)**：
   - 原位使用微软原生 WHQL 签名的 `mcupdate_AuthenticAMD.dll` 占位替代 `mcupdate_GenuineIntel.dll`（自动双备份并恢复 `TrustedInstaller` 权限），避免直接删/改名导致的开机修复循环。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Huananzhi-X99-TF-V6.0/
├─ TFZH_V60_8M.bin                    # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ TFZH_V60_DEF_8M.bin                # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ TFZH_V60.ROM                       # 16MB 完整镜像（官方 TFV60 IFD/ME + 魔改 BIOS 区）
├─ TFZH_V60_DEF.ROM                   # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_TF_V60_BIOS_ONLY.bat # Windows 首选：自动提权 + 备份 + 仅刷 8MB BIOS 区 + fc /b 回读
├─ FLASH_WINDOWS_TF_V60_FULL.bat      # Windows 备用：自动提权 + 备份 + 16MB 整片刷写 + fc /b 回读
├─ X_TF_V60.bat / X_TF_V60_NOBACKUP.bat # DOS：16MB 整片刷写脚本（可选备份）
├─ WIN11_MCUPDATE_TOGGLE.bat          # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                          # 本说明文档
└─ bak/
   └─ TFV60.bin                       # 官方原厂 X99-TF V6.0 (2026-04-17) 默认 BIOS 备份
```

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`TFZH_V60.ROM`** | 16,777,216 | `ab538179df065bc746d2518f96856753` | `a0375bb56494347a21158abbb8c05e4a0951ee2f5837bbe64843a16abd9f81aa` |
| **`TFZH_V60_8M.bin`** | 8,388,608 | `1b6a29fcbd593807f2eaa3a2878e382e` | `1896c15d69813fcbb1d76f6f5c9568931b8e3bd248ee829aeb98a86abd55d1c3` |
| **`TFZH_V60_DEF.ROM`** | 16,777,216 | `7e2679b49cb789129717f95785284524` | `09e3002665450dbbb973bf8baf98785f7b16594b4c13661c9a3a1fee76cb7826` |
| **`TFZH_V60_DEF_8M.bin`** | 8,388,608 | `55ffd8d9fd18497cd7081b203d68cf49` | `ad7bc9aee28a07e2fb64397a4dd441a3c608bca237de3e754dae4b0377f3de21` |
| `bak/TFV60.bin` | 16,777,216 | `e2548f8e26887df3bce619cd26a44cf2` | `ed70ab6b5318c7c030ef6600974a3f5768cff0d344ee4f3b102f14126d36a6c2` |

> 校验方式（Windows PowerShell）：`Get-FileHash .\TFZH_V60_8M.bin -Algorithm SHA256`。刷写前建议先核对 `*_8M.bin` 的 MD5 / SHA-256 是否与上表一致。

</details>
