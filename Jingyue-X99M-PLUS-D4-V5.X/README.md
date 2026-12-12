# 精粤 JGINYUE X99M-PLUS D4 V5.X（定制版 BIOS）

> **适用主板**：精粤 X99M-PLUS D4 V5.X（`$FID = X9MP2014`，2024-06-14 套件，单路 LGA2011-3 DDR4，16 MB SPI Flash）
>
> **验证状态**：`⚠️ 暂未实机测试`（已完整验证全部 FV/FFS 校验、HII/IFR 结构、0 缺字点阵字库及四路默认存储同步，尚待实机上电反馈）
>
> **快速入口**：[📦 下载一键刷写套件 (`X99M-PLUS-D4-flash-kit.zip`)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip)

基于精粤官网 **2024-06-14 版 X99M PLUS D4 V5.X 原厂底包** [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) 深度定制的开箱即用中英对照与批注菜单的全动态鸡血 BIOS。刷入后摆脱官方鸡血包固定 `-30 mV` 不可调的限制，直接在中文 BIOS 菜单内调节核心、缓存与 SA 三路负压、倍频及功耗墙，并自带原生 Resizable BAR。

---

## ✨ 刷完能带来什么？

- **全动态鸡血 + IA / CLR / SA 三路独立降压**：用 `A134C001` v5 动态引擎替换官方固定 `-30 mV` 静态驱动 `Ser8989_DXETurboHack`（保留原厂未改动的 `PpmInitialize`），直接在菜单内分别调节 **IA（CPU 核心）**、**CLR（环形总线/缓存）** 与 **SA（非核心/系统代理）** 独立负压（`5–110 mV`，默认 `0 mV` 起步），同步 IFR PL1/PL2 与 PCU CSR 功耗墙；插 E5 v4 时自动跳过倍频解锁并保留降压功能。
- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；保留 `F3 / F4` 热键体系并嵌入 `SimSun 16px` 点阵字库（全固件 0 缺字）。
- **原生 Resizable BAR 开箱即用（免工具）**：主板原厂 `PciBus` 已原生内置 Resizable BAR 引擎，默认开启 `大于 4G 地址解码` 与 `Resizable BAR 支持` 并关闭 `CSM 兼容支持`，清 CMOS 后直接生效，**不需要运行 `ReBarState.exe`**。
- **解锁隐藏菜单 + 稳定性默认调优**：解除 `超频设置`、`页面策略 / 内存训练`、`XE 倍频限制` 的隐藏限制；默认开启 `C2` 封装状态并禁用 `C3/C6`、S3 休眠与多余 PCIe ASPM/L1 节能，降低大幅降压轻载冻屏与掉压风险。
- **保留原厂底层 + Win11 防蓝屏脚本**：前 8 MB（IFD/ME）与官网原版逐字节一致，完整保留 SmartFan 温控、NVMe/TPM 栈及原厂驱动；随附 `WIN11_MCUPDATE_TOGGLE.bat` 一键安全旁路系统微码更新。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **本版本当前为 `⚠️ 暂未实机测试`**：请务必在刷写前核对主板型号确认为 **精粤 X99M-PLUS D4 V5.X**（单路 LGA2011-3，DDR4，16 MB SPI Flash），切勿跨型号刷写；建议先备份原片或自备编程器应急。
> 2. **刷写脚本交互选择 `[1]` 甜点默认版 vs `[2]` 原版默认版（`_DEF`）**：运行刷写脚本时会提示选择版本——**现代支持 UEFI 的显卡请选 `[1]`（甜点默认版）**，默认关闭 CSM 并开启 Above 4G/ReBAR 与鸡血能效优化；如果您使用的是**关闭 CSM 后无法显示的老显卡 / 无 GOP 亮机卡**，请选择 **`[2]`（原版默认版 `X99MZH_DEF_8M.bin` / `X99MZH_DEF.ROM`）**，它会完整保留 SimSun 16px 点阵字库、鸡血调压、菜单解锁等全部魔改功能，但恢复原厂默认开关（默认开启 CSM、关闭 Above 4G/ReBAR）。
> 3. **优先使用 8 MB 纯 BIOS 区刷写脚本（[`FLASH_WINDOWS_X99M_BIOS_ONLY.bat`](FLASH_WINDOWS_X99M_BIOS_ONLY.bat)）**：仅刷写后 8 MB BIOS 区，不动主板原厂前 8 MB IFD/ME 区域，风险最低且自动备份并回读校验；请将目录置于**纯英文短路径**（如 `C:\X99M\`）再以管理员身份运行，刷写期间切勿断电。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 首选（仅刷 8 MB BIOS 区）**：将目录置于纯英文短路径下（如 `C:\X99M\`），右键 [`FLASH_WINDOWS_X99M_BIOS_ONLY.bat`](FLASH_WINDOWS_X99M_BIOS_ONLY.bat) → **以管理员身份运行**。按提示选 `[1]` 甜点默认版（或老显卡选 `[2]` 原版默认版），脚本会自动备份 `BACKUP_BIOS_PRE_X99M.BIN`、刷入 `X99MZH_8M.bin` 并执行回读比对校验，FPT 提示时按 `Y`。
- **Windows 整片刷写（16 MB 备用）**：如需完整写入 16 MB 镜像，可运行 [`FLASH_WINDOWS_X99M_FULL.bat`](FLASH_WINDOWS_X99M_FULL.bat) 刷入 `X99MZH.ROM`。
- **DOS 方式**：复制到 FreeDOS U 盘根目录启动，运行 [`X_X99M.bat`](X_X99M.bat) 并按 `Y`。

### 第二步：清 CMOS 并按需调节降压与倍频
1. 刷完关机拔电清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启；
2. 此时 `超频功能总开关`、`大于 4G 地址解码`、`Resizable BAR 支持`、`CSM 关闭`、`封装 C2 限制 / C3 关闭 / C6 关闭`、`PCH DMI ASPM 关闭 / PCIe L1 关闭` 均已默认生效，**默认负压为 `0 mV` 零风险起步**；
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
| :--- | :--- | :--- |
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关；排障时设为 `禁用` 可一键旁路 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步做烤机稳定性测试（`5 mV` 步进，范围 `5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` 或 `29`（默认 `0` = 自动上限） | 大内存高负载下退 1~2 档可显著提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA（`5 mV` 步进，范围 `5–110 mV`） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 运行前自动探测 `0x80000310`，若零售步进屏蔽则安全跳过（`5–110 mV`） |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压必看：`偏移符号` 必须选择 `[-]`（负压降压）！** 填 `[+]` 无效，调节 Core 或 CLR 电压偏移时请务必确认符号设为 `[-]`。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Windows 11 微码安全旁路与验证 ReBAR
- 进入 Windows 后，右键以管理员身份运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 按 `Y` 启用微软签名微码旁路（再次运行可查看状态或按 `R` 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
- 本版采用官方原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，重启系统后即可在 HWiNFO / CPU-Z / GPU-Z 确认全核鸡血、IA/CLR/SA 独立负压与 Resizable BAR 全部生效。

---

## ❓ 常见问题与回退

- **Q：刷完开机黑屏进不去系统，或老显卡无画面显示怎么办？**
  - 若使用无 GOP 支持的老显卡且刷入了 `[1]` 甜点默认版，默认关闭 CSM 可能导致无法点亮。可先尝试清 CMOS 后用现代亮机卡进 BIOS 开启 `CSM 兼容支持`，或重新运行刷写脚本选择 **`[2]` 原版默认版（`X99MZH_DEF_8M.bin`）**。
  - 若因降压过深导致无法自检开机，只需**清 CMOS** 即可恢复默认 `0 mV` 零偏移。

- **Q：进系统后 GPU-Z 显示 `Resizable BAR: Disabled` 怎么办？**
  - 请进 BIOS 确认 `大于 4G 地址解码` 与 `Resizable BAR 支持` 均为 `启用`，且 `CSM 兼容支持` 为 `禁用`。
  - 同时确认 Windows 系统盘为 GPT 分区、以纯 UEFI 模式启动，且显卡本身支持 ReBAR 并已更新驱动。

- **Q：怎么回退到刷机前或官方原厂底包？**
  - **退回刷机前备份**：使用刷写前自动生成的 `BACKUP_BIOS_PRE_X99M.BIN`，在管理员命令行中执行 `fptw64.exe -f BACKUP_BIOS_PRE_X99M.BIN -bios`。
  - **退回官方原厂底包**：将 [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) 复制至当前目录并执行 `fptw64.exe -f JGINYUE_X99M.bin`（或使用编程器烧录该 16 MB 原厂底包）。
  - **恢复 Win11 原版微码**：再次运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 按 `R` 即可一键恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂基底 + 完整保留硬件配置与 DMI/IFD/ME**
   - 来源：<https://jginyue.com.cn/index/Article/show/cat_id/48/id/76>，套件内原厂底包 `JGINYUE_X99M.bin`，`$FID = X9MP2014`，SMBIOS `JGINYUE / X99M-PLUS D4 / V5.3 / MB-202401172024`，并同步集成 `JX_BIOS.bin` 的 `0x306F2` 微码清理与 FIT 更新，按 [X99-TF V3R 魔改版](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) 体系深度定制。
   - `X99MZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，Flash Descriptor / IFD + Intel ME）与官网原版 `JGINYUE_X99M.bin` 逐字节一致；
   - 后 8 MB BIOS 区完整保留原厂 `DAF4BF89` SMBIOS 静态数据（`JGINYUE / X99M-PLUS D4 / V5.3 / MB-202401172024`）、`Logo.bmp`、NCT5532D SmartFan 温控、NVMe 配置栈、TPM 1.2/2.0 协议栈及全部原厂 UEFI 驱动，并随附精粤官网套件原版 `fparts.txt`（9,290 字节）。
2. **中英对照与批注菜单 + 同源 16px 点阵字库**
   - 基于原厂英文 `AMITSE`（169 条，保留 `F3 / F4` 热键体系）、`Setup`（993 条）与 `Platform`（5,722 条）完整汉化，右栏帮助首行置顶 `[Original English Name]` 英文原名对照，并在超频、调压、C-State、Above 4G、ReBAR、CSM 及 PCIe ASPM/L1 选项中补充 `[本固件]` 实际生效说明；
   - 在保留原厂 `AMITSE` 执行代码的前提下嵌入同源 `SimSun 16px` 1bpp 点阵字库（`103` 窄 + `811` 宽，共 `914` 字形），经校验覆盖全部 3 个模块全部 `908` 个去重字符，**全固件 0 缺字**。
3. **`A134C001` v5 全动态菜单联动鸡血与 IA/CLR/SA 三路独立负压引擎（替换原厂固定 -30 mV 静态驱动）**
   - 移除官方鸡血包中固定参数不可调的 `Ser8989_DXETurboHack`（`E7DF4CFA`），改用按 X99M-PLUS D4 `IntelSetup` 结构体（`DataSize = 0x17CB`、`OverClocking Feature = 0x161E`、`PL1/PL2 = 0x13B5/0x13BC`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644/0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F/0x1681`、`SA Voltage Offset = 0x1684/0x1686`、`CLR Min Ratio = 0x17A7`）精准匹配的 `A134C001` v5 动态引擎（GUID `A134C001-0001-4C34-9A00-000000000001`，完整保留原厂未改动的 `PpmInitialize`）；
   - **总闸门**：绑定 `超频功能总开关`（`OverClocking Feature`，`0x161E`，已默认 `启用`），设为 `禁用` 即可一键跳过全部调压与鸡血修改；
   - **IA / CLR / SA 三路独立负压**：动态读取核心、环形总线与 SA 偏移设置，独立写入 `MSR 0x150` Plane 0 / Plane 2 / Plane 3（Domain 3 先以 `0x80000310` 探测再写 `0x80000311`，仅处理 `[-]` 负偏移 `5–110 mV`，`5 mV` 步进，默认 `0 mV` 零风险起步）；
   - **SDM 标准硬件自检**：严格按 `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` 检测，仅当 `CPUID == 0x306F2` 且 `MSR 0x8B == 0` 时执行 Haswell-EP 全核睿频解锁；更换 E5 v4 等带微码 CPU 时自动跳过倍频解锁，仅保留动态调压；
   - **全核与 Ring 倍频联动 + IFR PL1/PL2 & PCU CSR 功耗墙同步 (`MSR 0x610` + `0x0A0040E8/EC`)**：自动识别硬件熔丝最高单核睿频与最大 Ring 倍频，支持 `Core Max OC Ratio` / `CLR Max OC Ratio` / `CLR Min Ratio` 动态联动；读取 IFR PL1/PL2（`0`/未启用回退 `205W / 230W`，上限钳位 `300W / 350W`）同步写入 `MSR 0x610` 与 PCU CSR `0x0A0040E8/EC`；最后置位 `MSR 0x194` bit 20 (`OC_LOCK`)。
4. **解锁隐藏超频与内存菜单（`Platform` IFR）**
   - 解除 Xeon E5 非 K 处理器下对 **`超频设置`（`OverClocking Feature`，Form `0x03F0`）** 的 `SUPPRESS_IF` 隐藏限制，确保至强处理器可直接进入核心/环形总线倍频与调压菜单；
   - 同步解除 **`页面策略 / 内存训练`（`Page Policy / Memory Training`）** 与 **`XE 倍频限制`（`XE Ratio Limit`）** 的隐藏限制。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插）**
   - 同步官方 `JX_BIOS.bin` 的微码与 FIT 表（`0xFFD90000`）清理方案：从 `FV_BB` 微码区（`17088572`）中**仅移除 `0x000306F2` rev `0x0000003D`**（Haswell-EP 正式版微码），完整保留 `0x000306F1`（`0x80000013`）、`0x000406F0`（`0x00000014`）与 **`0x000406F1` rev `0x0B000038`（Broadwell-EP E5 v4 正式版）**。
6. **官方原生 Resizable BAR（免 `ReBarDxe` 与 `ReBarState.exe`）**
   - 经反汇编核验，原厂 `PciBus`（`3C1DE39F`）原生内置 PCIe Extended Capability `0x15` Resizable BAR 引擎（联动 `Setup[0x0047] Above 4G Decoding` 与 `Setup[0x0048] Re-Size BAR Support`）；
   - 已将 `大于 4G 地址解码`、`Resizable BAR 支持` 默认设为 **`启用`**、`CSM 兼容支持` 默认设为 **`禁用`**，清 CMOS 后开箱生效，**无需再运行 `ReBarState.exe`**。
7. **四处开箱即用默认值全同步 + PCIe 稳定性优化**（`FV_NVRAM (StdDefaults)`、`9221315B`、`FE612B72 ($SPF)` 及 `Setup`/`Platform` IFR）
   - `OverClocking Feature = Enabled`（`0x161E = 1`）、`Overclocking Lock = Disable`（`0x13DC = 1`）
   - `CPU C State = Enable`（`0x0069 = 1`）、`Package C State limit = C2 state`（`0x006C = 1`）、`CPU C3 report = Disable`（`0x006D = 0`）、`CPU C6 report = Disable`（`0x006E = 0`）
   - `Above 4G Decoding = Enabled`（`0x0047 = 1`）、`Re-Size BAR Support = Enabled`（`0x0048 = 1`）、`CSM Support = Disabled`（`0x0074 = 0`）
   - `PCH DMI ASPM = Disabled`（`0x01B5 = 0`）、`PCIe Root Port 1~8 L1 Substates = Disabled`（`0x0281–0x0288 = 0`）
   - `ACPI Sleep State (S3) = Disabled`（`0x002A = 0`）、`MemTest = Disabled`（`0x11EF = 0`）、`Command Timing = Auto`（`0x1245 = 0`）
8. **Windows 11 24H2 / 25H2 微软签名级微码安全旁路 (`WIN11_MCUPDATE_TOGGLE.bat`)**
   - 原位使用微软原生 WHQL 签名的 `mcupdate_AuthenticAMD.dll` 占位替代 `mcupdate_GenuineIntel.dll`（自动双备份并恢复 `TrustedInstaller` 权限），避免直接删/改名导致的开机修复循环。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Jingyue-X99M-PLUS-D4-V5.X/
├─ X99MZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ X99MZH_DEF_8M.bin                   # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ X99MZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ X99MZH_DEF.ROM                      # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_X99M_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_X99M_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_X99M.bat / X_X99M_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # 本说明文档
└─ bak/
   └─ JGINYUE_X99M.bin                 # 精粤官方原厂 X99M-PLUS D4 (2024-06-14 套件) 底包备份（16MB）
```

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`X99MZH_8M.bin`** | 8,388,608 | `f0dca21ce7bd02b4fc5e1bc1f3f11787` | `6ef8db2fbb315c37fc68337167823d91822e72b5e8633e49b694b7f738e585a3` |
| **`X99MZH_DEF_8M.bin`** | 8,388,608 | `4034bd8495a56ecf5fb4f7af6c656f56` | `e3b9b6a18bcd6d179699f835205b75152f12caeb5cd6e13ca03c0d70e3eecf99` |
| **`X99MZH.ROM`** | 16,777,216 | `3e58121f57cbb5513f38f0ebf30dffaa` | `278f4224562a653f1ebb5d6222cee906bf6ee4d1a7f166d980a28fe752f151a9` |
| **`X99MZH_DEF.ROM`** | 16,777,216 | `1f07435690c06d44e2317af56349e671` | `240c4318ab42d36b53d169c4fa5063175c520fa6cea7785fd33829651cff70ac` |
| [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) | 16,777,216 | `79916934981eef6597807529f1531c5b` | `300f320a0422da118a3a4b888b9a0166465c3feab700b9b8c16a02ad31ec3526` |

</details>
