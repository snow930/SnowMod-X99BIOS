# 华南金牌 X99-AD3（定制版 BIOS）

> **适用主板**：HUANANZHI X99-AD3（10 相供电版，**V1 / V2 通用**，16 MB SPI Flash；**V3 / V4 需专用版本，不可混刷**）  
> **验证状态**：✅ 社区已实测（社区实机反馈超频/鸡血、原生 ReBAR 及内存时序手动调节均正常）  
> **快速入口**：[📦 下载 Release 刷写套件 (X99-AD3-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip)

基于华南金牌官网 **X99-AD3 V4.4（2023-03-01）** 原厂镜像 `AD3V44.bin`（`$FID = X9AD3008`）深度定制。集成了全动态 E5 v3 鸡血、IA/CLR 双路负压、隐藏超频与内存时序手动调节菜单、移植原生 Resizable BAR（直接与 `大于 4G 地址解码` 联动，免 `ReBarState.exe`）以及中英对照与批注菜单。

---

## ✨ 刷完能带来什么？

- **E5 v3 全核动态鸡血 + E5 v4 直插兼容**：精准清理 `0x306F2` 微码并保留 E5 v4 微码与 `MPDT`，支持菜单自由限频、未锁定时放宽功耗墙，插 E5 v4 自动跳过倍频解锁。
- **两路独立负压 + 内存时序与电压手动调节**：支持核心（IA）与环形总线（CLR）独立负压（`20–110 mV`，`5 mV` 步进），并在 `内存配置` 中新增 **`内存时序与电压手动调节`** 菜单（进入后将 `DIMM 配置文件` 设为 `手动` 即可调节命令率、主副时序与电压）。
- **移植原生 Resizable BAR（单开关联动，免 `ReBarState.exe`）**：直接绑定至 **`大于 4G 地址解码`**（默认启用、CSM 默认关闭），清 CMOS 后进系统自动开启 ReBAR；**BIOS 菜单里不另设单独的 ReBAR 选项属正常设计**。
- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 字库，全固件 0 缺字。
- **Win11 微码安全旁路**：附带 `WIN11_MCUPDATE_TOGGLE.bat`，微软官方签名替换方案规避 Win11 24H2/25H2 删微码蓝屏修复循环。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **严禁跨硬件版本混刷**：本固件仅适用于华南金牌 **X99-AD3（10 相供电版，V1 / V2 通用**，16 MB SPI Flash）；**V3 / V4 需使用专用版本，切勿强刷本版！** 本版已有社区实机反馈通过（超频/鸡血、原生 ReBAR 及压时序均正常），刷前仍请务必确认硬件版本并保留好原厂备份。
> 2. **刷写时请在 `[1]` 甜点默认版 与 `[2]` 原版默认版（`_DEF`）之间选对版本**：
>    - **`[1]` 甜点默认版**（`AD3ZH_8M.bin` / `AD3ZH.ROM`，绝大多数用户首选）：默认开启鸡血总开关、C2 封装限制（关 C3/C6）、纯 UEFI（关 CSM）与原生 ReBAR（通过 `Above 4G` 开启），适合近十年支持 UEFI GOP 的主流显卡。
>    - **`[2]` 原版默认版**（`AD3ZH_DEF_8M.bin` / `AD3ZH_DEF.ROM`，老显卡/无 GOP 亮机卡专用）：完整保留全部魔改功能，但恢复原厂默认设置（**默认开启 CSM、关闭 Above 4G/ReBAR**），避免老显卡刷完黑屏。
> 3. **强烈建议优先仅刷 8MB BIOS 区**：请优先使用 [`FLASH_WINDOWS_AD3_BIOS_ONLY.bat`](FLASH_WINDOWS_AD3_BIOS_ONLY.bat)（仅刷后 8MB BIOS 区，不动原厂 IFD/ME，自带硬件预检、备份与回读校验），最安全也最方便回退；如确需写入完整 16MB 镜像再使用 [`FLASH_WINDOWS_AD3_FULL.bat`](FLASH_WINDOWS_AD3_FULL.bat)。

---

## 🚀 三步刷写与上手

### 第一步：备份并刷入固件

1. **Windows 方式（推荐仅刷 8MB）**：将 `Huananzhi-X99-AD3` 放到**纯英文短路径**（例如 `D:\X99AD3\`），右键 [`FLASH_WINDOWS_AD3_BIOS_ONLY.bat`](FLASH_WINDOWS_AD3_BIOS_ONLY.bat) → **以管理员身份运行**，按提示选择 `[1]`（甜点默认版）或 `[2]`（原版默认版），FPT 工具提示确认时按 `Y`。
   - 脚本会自动备份当前 8MB BIOS 为 `BACKUP_BIOS_PRE_AD3.BIN` 后刷入 `AD3ZH_8M.bin`（或 `_DEF_8M.bin`）并执行回读校验。
   - 如确需刷写完整 16MB 镜像，可运行 [`FLASH_WINDOWS_AD3_FULL.bat`](FLASH_WINDOWS_AD3_FULL.bat)（刷入 `AD3ZH.ROM`）；DOS 下可引导至 FreeDOS 运行 `X_AD3.bat` 并按 `Y`。

### 第二步：清 CMOS 并按需调节参数

1. 刷写完成后重启并清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启。
2. 此时鸡血总开关、原生 Resizable BAR（随 `Above 4G Decoding` 开启）、纯 UEFI、C2 封装限制与 ASPM 优化均已默认生效，默认负压 `0 mV` 零风险起步。如需进一步调压或限频，可进入 **`Intel 平台设置 → 超频设置`** 参考下表调节：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 推荐设置 | 作用说明（大白话） |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机测试（`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA（`5 mV` 步进） |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下在轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压务必确认符号：`偏移符号` 必须选 `[-]`（负压降压）！**  
> 若 `偏移符号` 选为 `[+]`（正压），引擎将不生效；调节范围支持 `20–110 mV`（`5 mV` 步进）。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Win11 微码安全旁路并验证 ReBAR

1. 进入 Windows 后，右键以管理员身份运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 并按 `Y` 启用微软签名微码旁路（**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win11 24H2/25H2 会进入开机蓝屏修复循环）。
2. 本版已移植原生 `PciBus` Resizable BAR 并直接绑定至`大于 4G 地址解码`（默认启用），**无需运行 `ReBarState.exe`**，重启进系统后直接打开 **GPU-Z** 查看 `Resizable BAR` 显示 `Enabled` 即可。

---

## ❓ 常见问题与回退

**Q：为什么 BIOS 菜单里“大于 4G 地址解码”下面没有单独的 `Re-Size BAR` 选项？**  
A：这是**正常设计**，不是漏加！华南 X99-AD3 原厂底包菜单结构中没有预留独立的 ReBAR 控件，因此在 `高级 → PCI 子系统设置` 中，`大于 4G 地址解码` 下方直接就是 `SR-IOV 虚拟化支持`。本固件已将原生 ReBAR 直接绑定到 **`大于 4G 地址解码`**（默认已开启，右侧帮助栏也有说明）：保持启用即自动开启 ReBAR；如果个别老设备需要关闭 ReBAR，直接将 `大于 4G 地址解码` 设为 `禁用` 即可。

**Q：刷完后黑屏、进不了 BIOS 或老显卡无显示怎么办？**  
A：甜点版默认关闭了 CSM（纯 UEFI）。如果你使用的是不支持 UEFI GOP 的老旧显卡，请在刷写脚本中选择 `[2]` 原版默认版（`AD3ZH_DEF_8M.bin`），或更换支持 UEFI 的显卡进入 BIOS 开启 CSM。

**Q：系统里 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `大于 4G 地址解码` 是否为启用、`CSM` 是否为禁用（本版无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
- **回退到刷机前的 BIOS**：以管理员身份在套件目录打开终端，执行以下命令刷回刷机前自动生成的 8MB 备份：
  ```bat
  fptw64.exe -f BACKUP_BIOS_PRE_AD3.BIN -bios
  ```
- **回退到官方原厂底包**：将本目录下的官方原厂 16MB 镜像 [`bak/AD3V44.bin`](bak/AD3V44.bin) 复制到当前目录并执行：
  ```bat
  fptw64.exe -f AD3V44.bin
  ```
- **还原 Windows 原版微码**：运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 并按 `R` 即可一键无损恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于华南金牌官网 **X99-AD3 V4.4（2023-03-01）** 官方 BIOS 压缩包 [`X99-AD3V4.423-03-01.rar`](https://www.huananzhi.com/attach/Drive/X99-AD3Drive/X99-AD3V4.423-03-01.rar) 内原厂镜像 **`AD3V44.bin`**（`$FID = X9AD3008`，SMBIOS `HUANANZHI / X99-AD3 / V4.4 / HNZ-202303012023`，单路 LGA2011-3 DDR3，10 相供电版，V1/V2 通用）深度定制（已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、`$SPF` 偏移重定位、四重默认存储同步、原生 `PciBus` 重定位及原厂 IFD/ME 逐字节一致性校验）：

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - `AD3ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，Flash Descriptor / IFD + Intel ME）与官方 `AD3V44.bin` 逐字节一致；
   - 后 8 MB BIOS 区完整保留原厂 `DAF4BF89` SMBIOS 静态数据（`HUANANZHI / X99-AD3 / V4.4 / HNZ-202303012023`）、开机 Logo、`NCT5532D` SmartFan 智能温控、NVMe 协议栈、TPM 1.2/2.0、`RtkUndiDxe`（`32d4b2dd`）板载千兆网卡及原厂声卡/USB 驱动。
2. **中英对照与批注菜单 + 同源 SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE`（`B1DA0ADF`，161 条）、`Setup`（`899407D7`，左栏 679 条 / 帮助 153 条）与 `Platform`（`ABBCE13D`，左栏 4,314 条 / 帮助 863 条）三大核心交互模块，保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行置顶 `[Original English Name]` 对照并在超频、调压、C-State、Above 4G/ReBAR、CSM 与 ASPM 选项附 `[本固件]` 实效说明；
   - 在保留原厂 `AMITSE` 执行代码的前提下嵌入 `SimSun 16px` 1bpp `SimpleFont` 点阵字库（`103` 窄 + `814` 宽，共 `917` 字形），经校验**全固件 0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` 全动态菜单联动鸡血与 IA / CLR 独立负压引擎**
   - 精准匹配本板 `Platform` `IntelSetup` 结构体（总长 **`0x17CB`** 字节：`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644 / Prefix = 0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F / Prefix = 0x1681`、`CLR Min Ratio = 0x17A7`），向 `FV[1]` 注入 `A134C001-0001-4C34-9A00-000000000001` 动态 DXE 驱动；
   - **总开关与独立调压**：`超频功能总开关`（`0x161E`）默认开启（设为禁用可一键跳过）；通过 `MSR 0x150` Plane 0 / Plane 2 独立下发 IA 核心与 CLR 环形总线负压（`20–110 mV`，`5 mV` 步进，默认 `0 mV` 零风险起步）；
   - **SDM 硬件微码门控 + 功耗墙放宽**：通过 `wrmsr(0x8B,0) → cpuid(1) → rdmsr(0x8B)` 自检，仅在 `CPUID == 0x306F2` 且无微码加载时执行 Haswell-EP 全核睿频解锁（插 E5 v4 时自动跳过倍频解锁），未锁定时自动放宽默认功耗墙至 `PL1 = 220 W / PL2 = 250 W` 并最终置位 `MSR 0x194[20]` (`OC_LOCK`)。
4. **解锁全部隐藏超频与内存时序菜单（`Platform` IFR）**
   - 解除 Xeon E5 处理器下对 **`超频功能总开关` (`OverClocking Feature`, `0x03F0`)**（`OverclockingSupport == 0 → 0xFF`）、**`页面策略` (`Page Policy`, `0x007D`)**、**`内存训练` (`Memory Training`, `0x007E`)** 及 **`至尊版 (XE) 倍频限制` (`XE Ratio Limit`, `0x0381`)** 的 `SUPPRESS_IF` 隐藏限制；
   - 在 `内存配置` (`0x0004`) 内直接插入 **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`, `0x0081`)** 入口，可直接调节命令率 (`1N/2N/3N`)、主时序 (`tCL/tRCD/tRP/tRAS`)、副时序与内存电压（进入该菜单后需先将 **`DIMM 配置文件`** 从 `禁用` 改为 `手动` 才会展开各项时序与电压选项），并同步将 `$SPF` (`fe612b72`) 内全部 `2,113` 处后移的 `Platform` IFR 偏移精确平移 `+15` 字节。
   - **`SnowMod-AD3-V2` 修复记录**：同步修复 `$SPF + 0x7A4F0` 处 `Platform` FormSet 包长度（`207106 → 207121`，`+15`）及精准 LZMA 解压长度。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，保留 `MPDT`）**
   - 从 `FV[2]` 微码区 `17088572`（`0xE91118`）中移除 Haswell-EP **`0x000306F2 rev 0x3D`**（`0x8400` B），将 `0x000406F0`（`0xE99930`）与 **`0x000406F1 rev 0x0B000038`（`0xEA1530`，Broadwell-EP E5 v4 正式版）** 前移对齐并同步更新 `FIT[1..3]`（`0xD90000`），**完整保留末尾 `MPDT` 结构（`0xEB1130`）** 与 `0x000306F1` 微码。
6. **移植原生 `PciBus` Resizable BAR 引擎（与`大于 4G 地址解码`单开关联动，免 `ReBarState.exe`）**
   - 移植同源原生 ReBAR `PciBus`（`3C1DE39F`）驱动并重定位至本板 `Setup` 结构体（`DataSize = 0x7D`、`Above 4G Decoding = Setup[0x48]`，`0x49..0x6A` 偏移逐项对齐）；
   - 由于原厂 `AD3V44.bin` 菜单结构中未预留独立 `Re-Size BAR Support` 选项位，本固件将 `Re-Size BAR Support` 直接绑定至 **`大于 4G 地址解码`（`Setup[0x48]`）**——**BIOS 菜单里“大于 4G 地址解码”下方不会出现单独的 ReBAR 选项（紧接着是 `SR-IOV 虚拟化支持`），请勿误以为未集成**；
   - 现已默认启用 `Above 4G Decoding` 并禁用 `CSM`，**清 CMOS 后开箱自动开启原生 Resizable BAR，进系统用 GPU-Z 即可看到 `Resizable BAR: Enabled`，无需运行 `ReBarState.exe`**（若需关闭 ReBAR，将`大于 4G 地址解码`设为`禁用`即可）。
7. **四重默认存储全同步（`FV[0] StdDefaults`、`9221315B`、`FE612B72 ($SPF)` 与 `Setup/Platform` IFR）**
   - `Above 4G Decoding = Enabled`（`Setup[0x0048] = 1`，联动开启原生 ReBAR）、`CSM Support = Disabled`（`Setup[0x0074] = 0`）、`ACPI Sleep State = Suspend Disabled`（`Setup[0x002A] = 0`）
   - `OverClocking Feature = Enabled`（`0x161E = 1`）、`Overclocking Lock = Disable`（`0x13DC = 1`）
   - `CPU C State = Enable`（`0x0069 = 1`）、`Package C State limit = C2 state`（`0x006C = 1`）、`CPU C3 report = Disable`（`0x006D = 0`）、`CPU C6 report = Disable`（`0x006E = 0`）
   - `PCH DMI ASPM = Disabled`（`0x01B5 = 0`）、`PCIe Root Port 1~8 L1 Substates = Disabled`（`0x0281–0x0288 = 0`）、`MemTest = Disable`（`0x11EF = 0`）、`Command Timing = Auto`（`0x1245 = 0`）

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

> **`bak/` 文件夹说明**：本目录 `bak/` 内的 [`AD3V44.bin`](bak/AD3V44.bin) 即为对应 **华南金牌 X99-AD3（10相供电版 V1/V2 通用，V4.4 2023-03-01）** 用于本次魔改作为基底的官方原厂 16 MB 底包（同时用于前 8 MB 一致性对比与原厂回退）。

```text
Huananzhi-X99-AD3/
├─ AD3ZH_8M.bin                      # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ AD3ZH_DEF_8M.bin                  # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ AD3ZH.ROM                         # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ AD3ZH_DEF.ROM                     # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_AD3_BIOS_ONLY.bat   # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_AD3_FULL.bat        # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_AD3.bat / X_AD3_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat         # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                         # 本说明文档
└─ bak/
   └─ AD3V44.bin                     # 官方原厂 X99-AD3 V4.4 (2023-03-01, X9AD3008) 16MB 底包备份
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`AD3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows 下 `-bios` 首选） | `7c27d2d8804f45c3c65ba48925eef43a` | `d58b21bdd3aa22454ec076a96298d8a5daeb7ae5be02e7752430574f2011d57b` |
| **`AD3ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `8863bfb11e22f696fce22287a9c25963` | `cb308ec005109732481e1aabb1d4fbc42f9da3d69c5f943d139b502e380dd35e` |
| **`AD3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `de4fe12473aafb8d0b484c6502d6ca0e` | `80c29c17d3978aabdb5ef9049b720a4f147c27f1b54782762ce712ecd8621c8c` |
| **`AD3ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `90ea5e76b75f427b7e4bfd9e7aa46515` | `8c3217b1dd8f387f29dfaf8c775ba28785d0167c2a332ee959cb345a39319d06` |
| [`bak/AD3V44.bin`](bak/AD3V44.bin) | `16,777,216` | 官方原厂 16MB 底包（`X9AD3008`，2023-03-01） | `be755fc9775ca79f8f4ce800417c08f2` | `7df684454181f8fa439e59be0a57c95dc10f0fa78922988997c772cbab395fe6` |

</details>
