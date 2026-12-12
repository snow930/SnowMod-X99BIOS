# 精粤 JGINYUE X99M-PLUS D3 V3.1/V4.0（定制版 BIOS）

> **适用主板**：精粤 X99M-PLUS D3 V3.1 / V4.0（`$FID = X9MP2004`，2022-02-23，单路 LGA2011-3 DDR3，16 MB SPI Flash）
>
> **验证状态**：`⚠️ 暂未实机测试`（已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、`$SPF` 偏移重定位、四重默认存储同步、原生 `PciBus` 重定位、原厂 IFD/ME 逐字节一致性校验与 `capstone` 反汇编审计，尚待实机上电反馈）
>
> **快速入口**：[📦 下载一键刷写套件 (`X99M-PLUS-D3-V4.0-flash-kit.zip`)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99M-PLUS-D3-V4.0-flash-kit.zip)

基于精粤 **X99M-PLUS D3 V3.1 / V4.0** 原厂镜像 [`bak/X9D33104.bin`](bak/X9D33104.bin) 按 **SnowMod v5** 体系深度定制的开箱即用中英对照与批注菜单的全动态鸡血 BIOS。支持在中文菜单直接调节 **IA / CLR / SA 三路独立负压**，并移植了原生 Resizable BAR（与`大于 4G 地址解码`单开关联动，免运行工具）。

---

## ✨ 刷完能带来什么？

- **全动态鸡血 + IA / CLR / SA 三路独立降压（SnowMod v5）**：移除旧版静态固定负压驱动 `XFModE5-30Dxe`，改用 `A134C001` v5 动态引擎，直接在菜单调节 **IA（CPU 核心）**、**CLR（环形总线/缓存）** 与 **SA（非核心/系统代理）** 三路独立负压（`5–110 mV`，SA 自动探测芯片支持情况并安全跳过屏蔽步进），配合 PCU CSR RAPL 同步解除功耗墙锁定；插 E5 v4 时自动跳过倍频解锁并保留降压调节。
- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；嵌入 `SimSun 16px` 点阵字库（0 缺字、0 空白点阵）。
- **移植原生 Resizable BAR，单开关开箱即用（免 `ReBarState.exe`）**：移植同源 `X9MP2014` 原生 `PciBus` ReBAR 引擎并与 **`大于 4G 地址解码`** 绑定联动（默认启用并禁用 `CSM`），清 CMOS 后进系统直接生效，**BIOS 里没有独立 ReBAR 选项属正常设计**。
- **解锁隐藏菜单 + 修复原厂错位 `FIT` 表**：解除 `超频功能总开关`、`页面策略`、`内存训练`、`XE 倍频限制` 隐藏限制并直接插入 **`内存时序与电压手动调节`**；修复原厂错位的微码 `FIT` 指针，并默认启用 `C2` 封装状态、禁用 `C3/C6` 与多余 PCIe 节能，降低大幅降压轻载冻屏风险。
- **保留原厂底层 + 品牌印记 + Win11 微码安全旁路**：前 8 MB（IFD/ME）与原厂底包逐字节一致，保留板载网卡/声卡/温控与 SnowMod 三层品牌印记；随附 `WIN11_MCUPDATE_TOGGLE.bat` 一键旁路系统微码更新。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **务必区分硬件版本（V3.1/V4.0 vs V4.1/V4.2）且本版 `⚠️ 暂未实机测试`**：本套件仅适配 **精粤 X99M-PLUS D3 V3.1 / V4.0（`$FID = X9MP2004`，`2022-02-23`，仅含单 NVRAM 区）**；如果您的主板是后期的 **V4.1 / V4.2（`$FID = X9MP2009`，`2024-07-03`）**，请改用 [`Jingyue-X99M-PLUS-D3-V4.1/`](../Jingyue-X99M-PLUS-D3-V4.1/README.md)。当前版本尚待实机上电反馈，刷前请务必留存原厂备份或准备编程器应急。
> 2. **刷写脚本交互选择 `[1]` 甜点默认版 vs `[2]` 原版默认版（`_DEF`）**：运行刷写脚本时会提示选择版本——**现代支持 UEFI 的显卡请选 `[1]`（甜点默认版）**，默认关闭 CSM 并开启 Above 4G（联动 ReBAR）与鸡血能效优化；如果您使用的是**关闭 CSM 后无法显示的老显卡 / 无 GOP 亮机卡**，请选择 **`[2]`（原版默认版 `X99MD3ZH_V40_DEF_8M.bin` / `X99MD3ZH_V40_DEF.ROM`）**，它会完整保留 SimSun 16px 点阵字库、鸡血调压、菜单解锁等全部魔改功能，但恢复原厂默认开关（默认开启 CSM、关闭 Above 4G/ReBAR）。
> 3. **优先使用 8 MB 纯 BIOS 区刷写脚本（[`FLASH_WINDOWS_X99MD3_V40_BIOS_ONLY.bat`](FLASH_WINDOWS_X99MD3_V40_BIOS_ONLY.bat)）**：仅覆写后 8 MB BIOS 区，不动主板原厂前 8 MB IFD/ME 区域，风险最低，且自带硬件预检、自动备份、8 MB 大小拦截与 `fc /b` 回读校验；请将目录解压到**纯英文短路径**（如 `D:\X99MD3_V40\`）再以管理员身份运行，刷写期间切勿断电。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 首选（仅刷 8 MB BIOS 区）**：将目录放到纯英文短路径下（如 `D:\X99MD3_V40\`），右键 [`FLASH_WINDOWS_X99MD3_V40_BIOS_ONLY.bat`](FLASH_WINDOWS_X99MD3_V40_BIOS_ONLY.bat) → **以管理员身份运行**。按提示选 `[1]` 甜点默认版（或老显卡选 `[2]` 原版默认版），脚本会自动硬件预检、备份 `BACKUP_BIOS_PRE_X99MD3_V40.BIN`、刷入 `X99MD3ZH_V40_8M.bin` 并执行 `fc /b` 回读校验，FPT 提示时按 `Y`。
- **Windows 整片刷写（16 MB 备用）**：如需写入完整 16 MB 镜像，可运行 [`FLASH_WINDOWS_X99MD3_V40_FULL.bat`](FLASH_WINDOWS_X99MD3_V40_FULL.bat) 刷入 `X99MD3ZH_V40.ROM`。
- **DOS 方式**：复制到 FreeDOS 启动 U 盘，引导进入 DOS 后运行 [`X_X99MD3_V40.bat`](X_X99MD3_V40.bat) 并按 `Y`。

### 第二步：清 CMOS 并按需调节降压与倍频
1. 刷写完成后重启并清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启；
2. 此时超频总开关、原生 Resizable BAR（随 `大于 4G 地址解码` 开启）、纯 UEFI、C2 封装限制与 ASPM 优化均已默认生效，**默认负压为 `0 mV` 零风险起步**；
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
| :--- | :--- | :--- |
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关；排障时设为 `禁用` 可一键旁路 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机（`5 mV` 步进，范围 `5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA（`5 mV` 步进，范围 `5–110 mV`） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 运行前先探测 `0x80000310`，零售步进屏蔽 Domain 3 时自动安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压必看：`偏移符号` 必须选择 `[-]`（负压降压）！** 填 `[+]` 无效且禁止正压写入，调节 IA / CLR / SA 电压偏移时请务必确认符号设为 `[-]`。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Windows 11 微码安全旁路与验证 ReBAR
- 进入 Windows 后，右键以管理员身份运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 按 `Y` 启用微软签名微码旁路（再次运行可查看状态或按 `R` 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
- 本版已移植原生 `PciBus` Resizable BAR 并绑定至 **`大于 4G 地址解码`（默认启用）**，**无需运行 `ReBarState.exe`**，进系统直接用 **GPU-Z** 查看主界面 `Resizable BAR` 显示为 **`Enabled`** 即可。

---

## ❓ 常见问题与回退

- **Q：为什么 BIOS 菜单里“大于 4G 地址解码”下面没有单独的 `ReBAR / Re-Size BAR` 选项？**
  - **不是漏加了 ReBAR，而是与 `大于 4G 地址解码` 单开关绑定联动**：精粤 X99M-PLUS D3 原厂底包（`X9D33104.bin`，`X9MP2004`）的菜单与 `$SPF` 数据表中本身没有预留独立的 `Re-Size BAR Support` 控件，因此在 `高级 → PCI 子系统设置` 中，**`大于 4G 地址解码` 下方直接就是 `SR-IOV 虚拟化支持`，这是正常现象**。
  - 本固件已将该选项默认设为 **`启用`**（同时 **`CSM 兼容支持`** 默认设为 **`禁用`**），清 CMOS 后自动开启原生 ReBAR；若个别老显卡需要关闭 ReBAR，只需在 BIOS 中将 `大于 4G 地址解码` 改为 `禁用` 即可。

- **Q：进系统后 GPU-Z 显示 `Resizable BAR: Disabled` 怎么办？**
  - 请确认 BIOS 中 `大于 4G 地址解码` 为 `启用`、`CSM 兼容支持` 为 `禁用`，且系统盘为 GPT 分区、纯 UEFI 启动，显卡驱动为新版并支持 ReBAR。

- **Q：刷完开机黑屏、老显卡无显示怎么办？**
  - 若使用无 GOP 支持的老显卡且刷入了 `[1]` 甜点默认版，默认关闭 CSM 可能导致无法显示。可先清 CMOS 后换现代亮机卡开启 `CSM 兼容支持`，或重新运行刷写脚本选择 **`[2]` 原版默认版（`X99MD3ZH_V40_DEF_8M.bin`）**。
  - 若因降压过高导致无法自检，只需**清 CMOS** 即可恢复默认 `0 mV` 零偏移。

- **Q：怎么回退到刷机前或官方原厂底包？**
  - **退回刷机前备份**：使用刷机时自动生成的 `BACKUP_BIOS_PRE_X99MD3_V40.BIN`，在管理员命令行中执行 `fptw64.exe -f BACKUP_BIOS_PRE_X99MD3_V40.BIN -bios`。
  - **退回官方原厂底包**：将 [`bak/X9D33104.bin`](bak/X9D33104.bin) 复制到当前目录并执行 `fptw64.exe -f X9D33104.bin`（或使用编程器烧录该 16 MB 原厂底包）。
  - **恢复 Win11 原版微码**：再次运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 按 `R` 即可无损还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - 基于精粤 **X99M-PLUS D3 V3.1 / V4.0**（套件 `X99M-PLUS-D3 V3.1_004_H81_B85_Q85_Z87_2022-2-23`，原厂镜像 [`bak/X9D33104.bin`](bak/X9D33104.bin)，`$FID = X9MP2004`，BIOS 日期 `02/23/2022`，SMBIOS Type 2 保留原厂 `JGINYUE / X99M-PLUS D3`）。
   - `X99MD3ZH_V40.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，Flash Descriptor / IFD + Intel ME）与 [`bak/X9D33104.bin`](bak/X9D33104.bin) 逐字节一致；
   - 完整保留原厂 `DAF4BF89` SMBIOS 静态表（`JGINYUE / X99M-PLUS D3 / V3.1`）、NCT5532D SmartFan 智能温控、NVMe 协议栈、TPM 1.2/2.0 及原厂板载网卡 / 音频驱动；
   - 通过 `SnowModBrandDxe`（`5A90D301`，`ReadyToBoot`）、`AMITSE.efi` 顶底栏补丁与 `800×600 8bpp` SnowMod 开机 Logo 实现统一品牌印记，同时**严格保留 SMBIOS Type 2 原厂厂商与型号**（仅更新 Type 2 Version 为 `V3.1/V4.0 / SnowMod-V40`）。
2. **中英对照与批注菜单 + 同源 SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE`（`158` 条）、`Setup`（`693` 左侧 + `155` 帮助）与 `Platform`（`4,094` 左侧 + `860` 帮助），保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行置顶 `[Original English Name]` 对照并在超频、调压、功耗墙、C-State、Above 4G/ReBAR、CSM 与 ASPM 选项附 `[本固件]` 实效说明；
   - 在保留原厂 `AMITSE` 执行代码的前提下嵌入 `SimSun 16px` 1bpp `SimpleFont` 点阵字库（`103` 窄 + `815` 宽，共 `918` 字形），经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` v5 全动态鸡血 + IA/CLR/SA 三路负压 + PCU CSR RAPL 同步（取代旧版 `XFModE5-30Dxe`）**
   - 移除原包内静态固定负压驱动 `XFModE5-30Dxe`（`98171327`），针对本板 `Platform` `IntelSetup` 结构体（总长 **`0x17CB`** 字节：`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644 / Prefix = 0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F / Prefix = 0x1681`、`Uncore Voltage Offset = 0x1684 / Prefix = 0x1686`、`CLR Min Ratio = 0x17A7`、`Long Pwr Limit Ovrd / Val = 0x13B7 / 0x13B5`、`Short Dur Pwr Limit En / Val = 0x13BB / 0x13BC`）注入精准编译的 `A134C001` v5 驱动（8M 偏移 `0x3CE588`，`DEPEX = VariableWriteArch AND CpuCsrAccess`）；
   - **三路独立负压**：支持 IA（`0x80000011`）、CLR（`0x80000211`）、SA（`0x80000310` 探测 `DL == 0` 后写 `0x80000311`）三路独立 `[-]` 负压（`5–110 mV`，`5 mV` 步进，禁止 `[+]` 正压）；
   - **SDM 硬件微码门控 + PL1/PL2 IFR 优先 + `PpmInitialize` 3 补丁解耦**：仅当 `CPUID == 0x306F2` 且 `MSR 0x8B == 0` 时解锁全核睿频（插 E5 v4 自动跳过倍频解锁，仅保留动态调压）；`MSR 0x610` 与 PCU CSR `0x0A0040E8/EC` 采用「IFR 用户优先 + 205W/230W 兜底 + 300W/350W 钳位」同步 RMW（禁设 Lock），并对 `PpmInitialize (3FFCAE95)` 在 `0x1F98 / 0x2FFB / 0x32CA` 打 3 处补丁防止 BDS 阶段覆写或锁定 PCU功耗墙（零售 `E5-2696 v3` 等 `MSR 0xCE[29] == 0` 的 CPU 长时功耗仍受芯片 145W 熔丝上限约束）。
4. **解锁全部隐藏超频与内存时序菜单（`Platform` IFR）**
   - 解除 Xeon E5 处理器下对 **`超频功能总开关` (`OverClocking Feature`, `0x03F0`)**、**`页面策略` (`Page Policy`, `0x007D`)**、**`内存训练` (`Memory Training`, `0x007E`)** 及 **`至尊版 (XE) 倍频限制` (`XE Ratio Limit`, `0x0381`)** 的 `SUPPRESS_IF` 隐藏限制；
   - 在 `内存配置` (`0x0004`) 内直接插入 **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`, `0x0081`)** 入口，并同步将 `$SPF` (`fe612b72`) 内全部后移的 `Platform` IFR 偏移指针精确平移 `+15` 字节。
   - **`SnowMod-X99MD3-V40-V2` 修复记录**：同步修复 `$SPF + 0x7AB98` 处 `Platform` FormSet 包长度（`207019 → 207034`，`+15`）、`A134C001` 小端序 `DEPEX` 与 PAD GUID 规范化。
5. **修复原厂错位 `FIT` 指针（保留 `0x406F1` 与 `MPDT`）**
   - 原厂 `X9D33104.bin` 已移除 `0x000306F2`，但 `FIT[3..4]`（`0xD90000`）仍残存未更新的旧指针（指向 `0xFFE9E8C0` 与 `0xFFEA64C0`）；本固件已修复 `FIT[1..3]` 精确指向 `0x0306F1`（`0xFFE8DCC0`）、`0x0406F0`（`0xFFE964C0`）与 **`0x0406F1 rev 0x0B000038`（`0xFFE9E0C0`，E5 v4 正式版）** 并清空 `FIT[4]`，完整保留末尾 `MPDT` 结构（`0xEA58C4`）。
6. **移植官方原生 `PciBus` Resizable BAR 引擎（与`大于 4G 地址解码`单开关联动，免 `ReBarDxe` 与 `ReBarState.exe`）**
   - 原厂 `X9MP2004` 的 `PciBus`（`3C1DE39F`）尚未集成 ReBAR；本固件移植同源精粤 `X9MP2014` 原生 ReBAR `PciBus` 驱动（`Setup` `0x7E → 0x7D`、33 处 `Setup` 字段偏移重定位，将 `Re-Size BAR Support` 绑定至 `大于 4G 地址解码` `Setup[0x47]`）；
   - 默认已启用 `Above 4G Decoding` 并禁用 `CSM`，**清 CMOS 后开箱自动开启原生 Resizable BAR，无需运行 `ReBarState.exe`**。
7. **四重默认存储全同步（`FV[0] StdDefaults`、`9221315B`、`FE612B72 ($SPF)` 与 `Setup/Platform` IFR）**
   - `Above 4G Decoding = Enabled`（`0x0047 = 1`，联动开启原生 ReBAR）、`CSM Support = Disabled`（`0x0073 = 0`）
   - `OverClocking Feature = Enabled`（`0x161E = 1`）、`Overclocking Lock = Disable`（`0x13DC = 1`，反向逻辑）
   - `CPU C State = Enable`（`0x0069 = 1`）、`Package C State limit = C2 state`（`0x006C = 1`）、`CPU C3 report = Disable`（`0x006D = 0`）、`CPU C6 report = Disable`（`0x006E = 0`）
   - `PCH DMI ASPM = Disabled`（`0x01B5 = 0`）、`PCIe Root Port 1~8 L1 Substates = Disabled`（`0x0281–0x0288 = 0`）、`ACPI Sleep State = Disabled`（`0x002A = 0`）、`MemTest = Disable`（`0x11EF = 0`）、`Command Timing = Auto`（`0x1245 = 0`）

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Jingyue-X99M-PLUS-D3-V4.0/
├─ X99MD3ZH_V40_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ X99MD3ZH_V40_DEF_8M.bin                   # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ X99MD3ZH_V40.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ X99MD3ZH_V40_DEF.ROM                      # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_X99MD3_V40_BIOS_ONLY.bat    # Windows 首选：提权 + 硬件预检 + 备份 + 8MB 拦截 + 仅刷 BIOS 区 + fc /b 回读校验
├─ FLASH_WINDOWS_X99MD3_V40_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_X99MD3_V40.bat / X_X99MD3_V40_NOBACKUP.bat  # DOS/FreeDOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat                 # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                                 # 本说明文档
└─ bak/
   └─ X9D33104.bin                           # 原厂 X99M-PLUS D3 V3.1/V4.0 (X9MP2004) 16MB 底包备份
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`X99MD3ZH_V40_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `6f1134b13491ab7dda805d42c1aa70fb` | `a479d5c805646f5fad5a56856a60af9ae0ceb5149f8c23771ce5a12c1d2d72cf` |
| **`X99MD3ZH_V40_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `05f1662d5460c654926dd0ad4e12279e` | `96bf2f8a03459aea93b04f7bf039c1097518091304058acc5faebd9e467d913e` |
| **`X99MD3ZH_V40.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `328fb5dbf5405a374b7a3d13ec344a9b` | `3e1f9cb07e2df2a53a612081374fcc09c3b7af5a256023e8c1e1a11283266332` |
| **`X99MD3ZH_V40_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `e3e8630b915a609ea57665098e585d62` | `e07cc90bd55738e1e679e7d161c5cc8fdadc4ac264e178957b6f6167b98bc418` |
| [`bak/X9D33104.bin`](bak/X9D33104.bin) | `16,777,216` | 原厂 16MB 底包（`X9MP2004`，2022-02-23） | `ed8090667dff16c98bef003e1b4f59c8` | `d1f50deb2fe6ab199e957fcfaa001e2945b165de3738f2ea6d050806f330b308` |

</details>
