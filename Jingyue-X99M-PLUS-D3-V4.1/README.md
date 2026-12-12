# 精粤 JGINYUE X99M-PLUS D3 V4.1/V4.2（定制版 BIOS）

> **适用主板**：精粤 X99M-PLUS D3 V4.1 / V4.2（`$FID = X9MP2009`，2024-07-03 套件，单路 LGA2011-3 DDR3，16 MB SPI Flash）
>
> **验证状态**：`✅ 社区已实测`（社区 V4.2 实机反馈一键开启原生 ReBAR 正常；同时已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、`$SPF` 偏移重定位、四重默认存储同步、原生 `PciBus` 重定位及原厂 IFD/ME 逐字节一致性校验）
>
> **快速入口**：[📦 下载一键刷写套件 (`X99M-PLUS-D3-flash-kit.zip`)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99M-PLUS-D3-flash-kit.zip)

基于精粤官网 **2024-07-03 版 `X99M PLUS D3(V4.1)` 主板套件原厂未鸡血底包** [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) 深度定制的开箱即用中英对照与批注菜单的全动态鸡血 BIOS。支持在中文菜单直接调节核心与缓存负压、倍频与内存时序，并移植了原生 Resizable BAR（与`大于 4G 地址解码`单开关联动，免运行工具）。

---

## ✨ 刷完能带来什么？

- **全动态鸡血 + IA / CLR 两路独立降压**：用 `A134C001` 动态引擎取代官方固定不可调的 `Ser8989_DXETurboHack`，直接在菜单里分别对 **IA（CPU 核心）** 与 **CLR（环形总线/缓存）** 设置 `20–110 mV` 独立负压降压（默认 `0 mV` 起步），并自动放宽功耗墙；插 E5 v4 时自动跳过倍频解锁并保留降压功能。
- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；嵌入 `SimSun 16px` 点阵字库（0 缺字、0 空白点阵）。
- **移植原生 Resizable BAR，单开关开箱即用（免 `ReBarState.exe`）**：移植同源 `X9MP2014` 原生 `PciBus` ReBAR 引擎并与 **`大于 4G 地址解码`** 绑定联动（默认启用并禁用 `CSM`），清 CMOS 后进系统直接生效，**BIOS 里没有独立 ReBAR 选项属正常设计**。
- **解锁隐藏超频与内存时序菜单 + 稳定性调优**：解除 `超频功能总开关`、`页面策略`、`内存训练`、`XE 倍频限制` 的隐藏限制，并直接在内存配置内开放 **`内存时序与电压手动调节`**；默认开启 `C2` 封装状态并禁用 `C3/C6` 与多余 PCIe 节能，降低大幅降压轻载掉压冻屏概率。
- **保留原厂底层 + 配套 Win11 微码旁路脚本**：前 8 MB（IFD/ME）与官方底包逐字节一致，完整保留原厂备份 NVRAM 分区、SmartFan 温控与板载网卡/Wi-Fi/声卡驱动；随附 `WIN11_MCUPDATE_TOGGLE.bat` 安全旁路系统微码更新。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **务必核对主板版本（V4.1/V4.2 vs V3.1/V4.0）**：本套件仅适配 **精粤 X99M-PLUS D3 V4.1 / V4.2（`$FID = X9MP2009`，`2024-07-03` 套件）**；如果您的主板是早期 **V3.1 / V4.0（`$FID = X9MP2004`，`2022-02-23`）**，请前往 [`Jingyue-X99M-PLUS-D3-V4.0/`](../Jingyue-X99M-PLUS-D3-V4.0/README.md)。虽然本版已有社区 V4.2 实机反馈通过，刷前仍请务必备份原片或准备编程器应急。
> 3. **优先使用 8 MB 纯 BIOS 区刷写脚本（[`FLASH_WINDOWS_X99MD3_BIOS_ONLY.bat`](FLASH_WINDOWS_X99MD3_BIOS_ONLY.bat)）**：仅刷写后 8 MB BIOS 区，不动主板原厂前 8 MB IFD/ME 区域，风险最低，且自带硬件预检、自动备份与回读校验；请将目录解压到**纯英文短路径**（如 `D:\X99MD3\`）再以管理员身份运行，刷写期间切勿断电。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 首选（仅刷 8 MB BIOS 区）**：将目录放到纯英文短路径下（如 `D:\X99MD3\`），右键 [`FLASH_WINDOWS_X99MD3_BIOS_ONLY.bat`](FLASH_WINDOWS_X99MD3_BIOS_ONLY.bat) → **以管理员身份运行**。按提示选 `[1]` 甜点默认版（或老显卡选 `[2]` 原版默认版），脚本会自动硬件预检、备份 `BACKUP_BIOS_PRE_X99MD3.BIN`、刷入 `X99MD3ZH_8M.bin` 并执行回读校验，FPT 提示时按 `Y`。
- **Windows 整片刷写（16 MB 备用）**：如需写入完整 16 MB 镜像，可运行 [`FLASH_WINDOWS_X99MD3_FULL.bat`](FLASH_WINDOWS_X99MD3_FULL.bat) 刷入 `X99MD3ZH.ROM`。
- **DOS 方式**：复制到 FreeDOS 启动 U 盘，引导进入 DOS 后运行 [`X_X99MD3.bat`](X_X99MD3.bat) 并按 `Y`。

### 第二步：清 CMOS 并按需调节降压与倍频
1. 刷写完成后重启并清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启；
2. 此时超频总开关、原生 Resizable BAR（随 `大于 4G 地址解码` 开启）、纯 UEFI、C2 封装限制与 ASPM 优化均已默认生效，**默认负压为 `0 mV` 零风险起步**；
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
| :--- | :--- | :--- |
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关；排障时设为 `禁用` 可一键旁路 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机（`5 mV` 步进，范围 `20–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA（`5 mV` 步进，范围 `20–110 mV`） |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压必看：`偏移符号` 必须选择 `[-]`（负压降压）！** 填 `[+]` 无效，调节 Core 或 CLR 电压偏移时请务必确认符号为 `[-]`。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Windows 11 微码安全旁路与验证 ReBAR
- 进入 Windows 后，右键以管理员身份运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 按 `Y` 启用微软签名微码旁路（再次运行可查看状态或按 `R` 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
- 本版已移植原生 `PciBus` Resizable BAR 并绑定至 **`大于 4G 地址解码`（默认启用）**，**无需运行 `ReBarState.exe`**，直接在 Windows 下打开 **GPU-Z** 检查主界面 `Resizable BAR` 显示为 **`Enabled`** 即可。

---

## ❓ 常见问题与回退

- **Q：为什么 BIOS 菜单里“大于 4G 地址解码”下面没有单独的 `ReBAR / Re-Size BAR` 选项？**
  - **不是漏加了 ReBAR，而是与 `大于 4G 地址解码` 单开关绑定联动**：精粤 X99M-PLUS D3 原厂底包（`JGINYUE_X99M.bin`，`X9MP2009`）的菜单与 `$SPF` 数据表中本身没有预留独立的 `Re-Size BAR Support` 控件，因此在 `高级 → PCI 子系统设置` 中，**`大于 4G 地址解码` 下方直接就是 `SR-IOV 虚拟化支持`，这是正常现象**。
  - 本固件已将 `大于 4G 地址解码` 默认设为 **`启用`**（同时 **`CSM 兼容支持`** 默认设为 **`禁用`**），清 CMOS 后自动开启原生 ReBAR；若个别老显卡/设备需要关闭 ReBAR，只需在 BIOS 中将 `大于 4G 地址解码` 改为 `禁用` 即可。

- **Q：进系统后 GPU-Z 显示 `Resizable BAR: Disabled` 怎么办？**
  - 请确认 BIOS 中 `大于 4G 地址解码` 为 `启用`、`CSM 兼容支持` 为 `禁用`，且系统盘为 GPT 分区、纯 UEFI 启动，显卡本身支持 ReBAR 并已安装最新驱动。

- **Q：刷完开机黑屏、老显卡无画面显示怎么办？**
  - 若使用无 GOP 支持的老显卡且刷入了 `[1]` 甜点默认版，默认关闭 CSM 可能导致无法显示。可先清 CMOS 后换现代亮机卡开启 `CSM 兼容支持`，或重新运行刷写脚本选择 **`[2]` 原版默认版（`X99MD3ZH_DEF_8M.bin`）**。
  - 若因降压过高无法自检开机，只需**清 CMOS** 即可恢复默认 `0 mV` 零偏移。

- **Q：怎么回退到刷机前或官方原厂底包？**
  - **退回刷机前备份**：使用刷机时自动生成的 `BACKUP_BIOS_PRE_X99MD3.BIN`，在管理员命令行中执行 `fptw64.exe -f BACKUP_BIOS_PRE_X99MD3.BIN -bios`。
  - **退回官方原厂底包**：将 [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) 复制到当前目录并执行 `fptw64.exe -f JGINYUE_X99M.bin`（或使用编程器烧录该 16 MB 原厂底包）。
  - **恢复 Win11 原版微码**：再次运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 按 `R` 即可无损还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - 来源：<https://www.jginyue.com.cn/index/Article/show/cat_id/48/id/69>，套件内目录 `x99 plus d3 v4.2`，原厂未鸡血底包 `JGINYUE_X99M.bin`，`$FID = X9MP2009`，SMBIOS `JGINYUE / X99M-PLUS D3 / V4.2 / MB-2023042532023`。
   - `X99MD3ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，Flash Descriptor / IFD + Intel ME）与官方 `JGINYUE_X99M.bin` 逐字节一致，完整保留原厂备份 NVRAM 分区 `FV[1]`（`0x840000–0x87FFFF`）；
   - 后 8 MB BIOS 区完整保留原厂 `DAF4BF89` SMBIOS 静态数据（`JGINYUE / X99M-PLUS D3 / V4.2 / MB-2023042532023`）、开机 Logo、NCT5532D SmartFan 智能温控、NVMe 协议栈、TPM 1.2/2.0 及原厂板载网卡 / Wi-Fi / 音频驱动，随附精粤官网 2024-07-03 套件原版 `fptw64.exe` 与 `fparts.txt`。
2. **中英对照与批注菜单 + 同源 SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE`（`B1DA0ADF`，167 条）、`Setup`（`899407D7`，991 条）与 `Platform`（`abbce13d`，5,722 条）三大核心交互模块，保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行置顶 `[Original English Name]` 对照并在超频、调压、C-State、Above 4G/ReBAR、CSM 与 ASPM 选项附 `[本固件]` 实效说明；
   - 在保留原厂 `AMITSE` 执行代码的前提下嵌入 `SimSun 16px` 1bpp `SimpleFont` 点阵字库（`103` 窄 + `821` 宽，共 `924` 字形，去重覆盖 `916` 码位），经校验**全固件 0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` 全动态菜单联动鸡血 + IA / CLR 独立负压引擎（取代官方固定静态 `Ser8989_DXETurboHack`）**
   - 针对本板 `Platform` `IntelSetup` 结构体（总长 **`0x17CB`** 字节：`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644 / Prefix = 0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F / Prefix = 0x1681`、`CLR Min Ratio = 0x17A7`）注入精准匹配的 `A134C001-0001-4C34-9A00-000000000001` 动态 DXE 驱动；
   - **总开关与独立调压**：`超频功能总开关`（`0x161E`）默认开启（设为禁用可一键跳过）；通过 `MSR 0x150` Plane 0 / Plane 2 独立下发 IA 核心与 CLR 环形总线负压（`20–110 mV`，`5 mV` 步进，默认 `0 mV` 零风险起步）；
   - **SDM 硬件微码门控 + 功耗墙放宽**：通过 `wrmsr(0x8B,0) → cpuid(1) → rdmsr(0x8B)` 自检，仅在 `CPUID == 0x306F2` 且无微码加载时执行 Haswell-EP 全核睿频解锁（插 E5 v4 时自动跳过倍频解锁），未锁定时自动放宽默认功耗墙至 `PL1 = 220 W / PL2 = 250 W` 并最终置位 `MSR 0x194[20]` (`OC_LOCK`)。
4. **解锁全部隐藏超频与内存时序菜单（`Platform` IFR）**
   - 解除 Xeon E5 处理器下对 **`超频功能总开关` (`OverClocking Feature`, `0x03F0`)**、**`页面策略` (`Page Policy`, `0x007D`)**、**`内存训练` (`Memory Training`, `0x007E`)** 及 **`至尊版 (XE) 倍频限制` (`XE Ratio Limit`, `0x0381`)** 的 `SUPPRESS_IF` 隐藏限制；
   - 在 `内存配置` (`0x0004`) 内直接插入 **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`, `0x0081`)** 入口，可直接调节命令率 (`1N/2N/3N`)、主时序 (`tCL/tRCD/tRP/tRAS`)、副时序与内存电压，并同步将 `$SPF` (`fe612b72`) 内全部 `2,110` 处后移的 `Platform` IFR 偏移精确平移 `+15` 字节。
   - **`SnowMod-X99MD3-V2` 修复记录**：同步修复 `$SPF + 0x7AB98` 处 `Platform` FormSet 包长度（`207019 → 207034`，`+15`）、活跃 NVRAM 尾节点同步与 `FV_MAIN` `17088572` 16 字节对齐。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，保留 `MPDT`）**
   - 从 `FV[3]` 微码区 `17088572`（`0xE8DCC8`）中移除 Haswell-EP **`0x000306F2 rev 0x3D`**（`0x8400` B），将 `0x000406F0` 与 **`0x000406F1 rev 0x0B000038`（Broadwell-EP E5 v4 正式版）** 前移对齐并同步更新 `FIT[2..4]`（`0xD90000`），**完整保留末尾 `MPDT` 结构（`0xEADCE0`）** 与 `0x000306F1` 微码。
6. **移植官方原生 `PciBus` Resizable BAR 引擎（与`大于 4G 地址解码`单开关联动，免 `ReBarDxe` 与 `ReBarState.exe`）**
   - 经对比，原厂 `X9MP2009` 的 `PciBus`（`3C1DE39F`）尚未集成 ReBAR；本固件移植同源精粤 `X9MP2014`（`Jingyue-X99M-PLUS-D4-V5.X`）原生 ReBAR `PciBus` 驱动并完成针对本板 `Setup` 结构体（`0x7E → 0x7D`、全部 `32` 处 `Setup[>= 0x49]` 偏移 `-1`）的指令级重定位；
   - 由于原厂 `X9MP2009` 菜单结构中未预留独立 `Re-Size BAR Support` 选项位，本固件将 `Re-Size BAR Support` 直接绑定至 **`大于 4G 地址解码`（`Setup[0x47]`）**——**BIOS 菜单里“大于 4G 地址解码”下方不会出现单独的 ReBAR 选项（紧接着是 `SR-IOV 虚拟化支持`），请勿误以为未集成**；
   - 现已默认启用 `Above 4G Decoding` 并禁用 `CSM`，**清 CMOS 后开箱自动开启原生 Resizable BAR，进系统用 GPU-Z 即可看到 `Resizable BAR: Enabled`，无需运行 `ReBarState.exe`**（若需关闭 ReBAR，将`大于 4G 地址解码`设为`禁用`即可）。
7. **四重默认存储全同步（`FV_NVRAM StdDefaults`、`9221315B`、`FE612B72 ($SPF)` 与 `Setup/Platform` IFR）**
   - `Above 4G Decoding = Enabled`（`0x0047 = 1`，联动开启原生 ReBAR）、`CSM Support = Disabled`（`0x0073 = 0`）
   - `OverClocking Feature = Enabled`（`0x161E = 1`）、`Overclocking Lock = Disable`（`0x13DC = 1`）
   - `CPU C State = Enable`（`0x0069 = 1`）、`Package C State limit = C2 state`（`0x006C = 1`）、`CPU C3 report = Disable`（`0x006D = 0`）、`CPU C6 report = Disable`（`0x006E = 0`）
   - `PCH DMI ASPM = Disabled`（`0x01B5 = 0`）、`PCIe Root Port 1~8 L1 Substates = Disabled`（`0x0281–0x0288 = 0`）、`ACPI Sleep State = Disabled`（`0x002A = 0`）、`MemTest = Disable`（`0x11EF = 0`）、`Command Timing = Auto`（`0x1245 = 0`）

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Jingyue-X99M-PLUS-D3-V4.1/
├─ X99MD3ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ X99MD3ZH_DEF_8M.bin                   # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ X99MD3ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ X99MD3ZH_DEF.ROM                      # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_X99MD3_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_X99MD3_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_X99MD3.bat / X_X99MD3_NOBACKUP.bat  # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat             # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                             # 本说明文档
└─ bak/
   └─ JGINYUE_X99M.bin                   # 精粤官方 2024-07-03 套件原厂未鸡血 16MB 底包备份
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`X99MD3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows 下 `-bios` 首选） | `58654f70ddb2d9a6a6d1f49f2e596065` | `6b3d25d00e3fc6598e9804b0be0e89b8020674ac8b7615aa4117995ad1c9a024` |
| **`X99MD3ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `b6fac0564daab8bfb6c8ba62534fc84c` | `c19645ff471da76ab46b03aa5c3fe5a8170d312a1e1d402495b932e85a76acd7` |
| **`X99MD3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `fb09d46f8ba8fa7ebca88bf3d9951af9` | `6c37f7c7bb0ea87b52f7a65b509409095bcfda90a1df8bb66146a51f2c59ef79` |
| **`X99MD3ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `69ff16757d4935a3997be9a39a3c0e0a` | `76302952246327c438f6b00c009a25e41c376afd4d7cb866f939a03d8627d246` |
| [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) | `16,777,216` | 官方原厂 16MB 底包（`X9MP2009`，2024-07-03 套件） | `a3be99fb46aaf7d32822b8fc7b7e89c8` | `f2608a749e1efbf34f296f34278513f3a8044e56f12b453eaa4bef34915d66d4` |

</details>
