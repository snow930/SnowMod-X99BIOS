# 精粤 JGINYUE X99M GAMING D3/ARGB（定制版 BIOS）

> **适用主板**：精粤 X99M GAMING D3/ARGB（`$FID = X9MPS007`，2026-03-18，单路 LGA2011-3 DDR3，16 MB SPI Flash）
>
> **验证状态**：`⚠️ 暂未实机测试`（已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、四重默认存储同步及原厂 IFD/ME 逐字节一致性校验，尚待实机上电反馈）
>
> **快速入口**：[📦 下载一键刷写套件 (`X99M-GAMING-D3-ARGB-flash-kit.zip`)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/X99M-GAMING-D3-ARGB-flash-kit.zip)

基于精粤官网 **`X9MPS007` 版原厂未鸡血底包** [`bak/X9MPS007.bin`](bak/X9MPS007.bin) 深度定制的开箱即用中英对照与批注菜单的全动态鸡血 BIOS。相比官方固定参数不可调的鸡血包，本版支持直接在中文菜单调节核心、缓存与 SA 三路负压、倍频与时序，并默认启用原生 Resizable BAR。

---

## ✨ 刷完能带来什么？

- **全动态鸡血 + IA / CLR / SA 三路独立降压**：注入 `A134C001` v5 动态引擎替代官方固定不可调的 `Ser8989_DXETurboHack`（完整保留原厂未改动的 `PpmInitialize`），直接在菜单里分别调节 **IA（CPU 核心）**、**CLR（环形总线/缓存）** 与 **SA（非核心/系统代理）** 独立负压（`5–110 mV`，默认 `0 mV` 起步），并同步 IFR PL1/PL2 与 PCU CSR 功耗墙；插 E5 v4 时自动跳过倍频解锁并保留降压调节。
- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；嵌入 `SimSun 16px` 点阵字库（0 缺字、0 空白点阵）。
- **原生 Resizable BAR 开箱即用（免工具）**：主板原厂 `PciBus` 已原生内置 Resizable BAR 引擎，本版默认启用 `Above 4G Decoding` 与 `Re-Size BAR Support` 并禁用 `CSM`，清 CMOS 后直接生效，**无需运行 `ReBarState.exe`**。
- **解锁隐藏超频菜单 + 稳定性默认调优**：解除 `超频功能总开关` 与 `至尊版 (XE) 倍频限制` 的隐藏限制（并保留原厂已开放的内存时序调节菜单）；默认启用 `C2` 封装状态、禁用 `C3/C6` 与多余 PCIe 节能，减少大幅降压轻载掉压冻屏问题。
- **保留原厂底层 + Win11 微码安全旁路**：前 8 MB（IFD/ME）与官方底包逐字节一致，完整保留原厂 NVRAM、SmartFan 温控与板载网卡 / ARGB / 音频驱动；随附 `WIN11_MCUPDATE_TOGGLE.bat` 一键旁路系统微码热更新。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **本版本当前为 `⚠️ 暂未实机测试`**：刷写前请务必核对主板型号为 **精粤 X99M GAMING D3/ARGB**（单路 LGA2011-3 DDR3，16 MB SPI Flash），切勿跨型号刷写，建议保留原厂备份或自备编程器应急。
> 2. **刷写脚本交互选择 `[1]` 甜点默认版 vs `[2]` 原版默认版（`_DEF`）**：运行刷写脚本时会提示选择版本——**现代支持 UEFI 的显卡请选 `[1]`（甜点默认版）**，默认关闭 CSM 并开启 Above 4G/ReBAR 与鸡血能效优化；如果您使用的是**关闭 CSM 后无法显示的老显卡 / 无 GOP 亮机卡**，请选择 **`[2]`（原版默认版 `MGD3ZH_DEF_8M.bin` / `MGD3ZH_DEF.ROM`）**，它会完整保留 SimSun 16px 点阵字库、鸡血调压、菜单解锁等全部魔改功能，但恢复原厂默认开关（默认开启 CSM、关闭 Above 4G/ReBAR）。
> 3. **优先使用 8 MB 纯 BIOS 区刷写脚本（[`FLASH_WINDOWS_MGD3_BIOS_ONLY.bat`](FLASH_WINDOWS_MGD3_BIOS_ONLY.bat)）**：仅刷写后 8 MB BIOS 区，不动主板原厂前 8 MB IFD/ME 区域，风险最低，且自带硬件预检、自动备份与回读校验；请将目录解压到**纯英文短路径**（如 `D:\MGD3\`）再以管理员身份运行，刷写期间切勿断电。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 首选（仅刷 8 MB BIOS 区）**：将目录放到纯英文短路径下（如 `D:\MGD3\`），右键 [`FLASH_WINDOWS_MGD3_BIOS_ONLY.bat`](FLASH_WINDOWS_MGD3_BIOS_ONLY.bat) → **以管理员身份运行**。按提示选 `[1]` 甜点默认版（或老显卡选 `[2]` 原版默认版），脚本会自动硬件预检、备份 `BACKUP_BIOS_PRE_MGD3.BIN`、刷入 `MGD3ZH_8M.bin` 并执行回读校验，FPT 提示时按 `Y`。
- **Windows 整片刷写（16 MB 备用）**：如需写入完整 16 MB 镜像，可运行 [`FLASH_WINDOWS_MGD3_FULL.bat`](FLASH_WINDOWS_MGD3_FULL.bat) 刷入 `MGD3ZH.ROM`。
- **DOS 方式**：复制到 FreeDOS 启动 U 盘，引导进入 DOS 后运行 [`X_MGD3.bat`](X_MGD3.bat) 并按 `Y`。

### 第二步：清 CMOS 并按需调节降压与倍频
1. 刷写完成后重启并清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启；
2. 此时超频总开关、原生 Resizable BAR（`Above 4G` + `Re-Size BAR Support`）、纯 UEFI、C2 封装限制与 ASPM 优化均已默认生效，**默认负压为 `0 mV` 零风险起步**；
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
| :--- | :--- | :--- |
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关；排障时设为 `禁用` 可一键旁路 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 建议从 `-50 mV` 起步烤机（`5 mV` 步进，范围 `5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA（`5 mV` 步进，范围 `5–110 mV`） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 运行前自动探测 `0x80000310`，若零售步进屏蔽则安全跳过（`5–110 mV`） |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压必看：`偏移符号` 必须选择 `[-]`（负压降压）！** 填 `[+]` 无效，请务必确认符号为 `[-]`。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Windows 11 微码安全旁路与验证 ReBAR
- 进入 Windows 后，右键以管理员身份运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 按 `Y` 启用微软签名微码旁路（再次运行可查看状态或按 `R` 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
- 本版采用官方原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，直接在 Windows 下使用 GPU-Z 查看 `Resizable BAR` 显示 `Enabled` 即可。

---

## ❓ 常见问题与回退

- **Q：刷完开机黑屏进不去系统，或老显卡无画面显示怎么办？**
  - 若使用无 GOP 支持的老显卡且刷入了 `[1]` 甜点默认版，默认关闭 CSM 可能导致无法点亮。可先尝试清 CMOS 后用现代亮机卡进 BIOS 开启 `CSM Support`，或重新运行刷写脚本选择 **`[2]` 原版默认版（`MGD3ZH_DEF_8M.bin`）**。
  - 若因降压过多导致无法自检，只需**清 CMOS** 即可恢复默认 `0 mV` 零偏移。

- **Q：进系统后 GPU-Z 显示 `Resizable BAR: Disabled` 怎么办？**
  - 请进 BIOS 确认 `Above 4G Decoding` 与 `Re-Size BAR Support` 均为 `启用`，且 `CSM Support` 为 `禁用`。
  - 同时确认 Windows 系统盘为 GPT 分区、以纯 UEFI 模式启动，且显卡本身支持 ReBAR 并已安装最新驱动。

- **Q：怎么回退到刷机前或官方原厂底包？**
  - **退回刷机前备份**：使用刷机时自动生成的 `BACKUP_BIOS_PRE_MGD3.BIN`，在管理员命令行中执行 `fptw64.exe -f BACKUP_BIOS_PRE_MGD3.BIN -bios`。
  - **退回官方原厂底包**：将 [`bak/X9MPS007.bin`](bak/X9MPS007.bin) 复制到目录并执行 `fptw64.exe -f X9MPS007.bin`（或使用编程器烧录该 16 MB 原厂底包）。
  - **恢复 Win11 原版微码**：再次运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 按 `R` 即可无损还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - 来源：<https://www.jginyue.com.cn/public/upload/0f/aa2669f2a5699785579ea50132c4b5.rar>，套件内原厂未鸡血底包 `原版BIOS\EFI\BOOT\X9MPS007.bin`，`$FID = X9MPS007`，SMBIOS `JGINYUE / X99M GAMING D3/ARGB / V3.1 / MB-202603182026` / `5.11` / `03/18/2026`。
   - `MGD3ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，Flash Descriptor / IFD + Intel ME）与官方 `X9MPS007.bin` 逐字节一致，完整保留原厂 NVRAM 分区 `FV[0]`（`0x800000–0x83FFFF`）；
   - 后 8 MB BIOS 区完整保留原厂 `DAF4BF89` SMBIOS 静态数据（`JGINYUE / X99M GAMING D3/ARGB / V3.1 / MB-202603182026`）、开机 Logo、NCT5532D SmartFan 智能温控、NVMe 协议栈、TPM 2.0 及原厂板载网卡 / ARGB / 音频驱动。
2. **中英对照与批注菜单 + 同源 SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE`（`B1DA0ADF`，165 条）、`Setup`（`899407D7`，679 条左栏 + 155 条帮助）与 `Platform`（`abbce13d`，4,310 条左栏 + 868 条帮助）三大核心交互模块，保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行置顶 `[Original English Name]` 对照并在超频、调压、C-State、Above 4G、ReBAR、CSM、S3 与 ASPM 选项附 `[本固件]` 实效说明；
   - 在保留原厂 `AMITSE` 执行代码的前提下嵌入 `SimSun 16px` 1bpp `SimpleFont` 点阵字库（`103` 窄 + `811` 宽，共 `914` 字形），经校验**全固件 0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` v5 全动态菜单联动鸡血 + IA / CLR / SA 三路独立负压引擎（取代官方套件固定 `Ser8989_DXETurboHack`）**
   - 官方压缩包内附带的“鸡血BIOS”使用固定不可调的 `Ser8989_DXETurboHack`，无法通过 BIOS 菜单调节倍频或独立负压。本固件以原厂未鸡血 `X9MPS007.bin` 为基底，针对本板 `Platform` `IntelSetup` 结构体（总长 **`0x17EC`** 字节：`OverClocking Feature = 0x163F`、`PL1/PL2 = 0x13D6/0x13DD`、`Core Max OC Ratio = 0x1661`、`Core Voltage Offset = 0x1665 / Prefix = 0x1667`、`CLR Max OC Ratio = 0x169C`、`CLR Voltage Offset = 0x16A0 / Prefix = 0x16A2`、`SA Voltage Offset = 0x16A5 / Prefix = 0x16A7`、`CLR Min Ratio = 0x17C8`）注入精准匹配的 `A134C001-0001-4C34-9A00-000000000001` v5 动态 DXE 驱动（完整保留原厂未改动的 `PpmInitialize`）；
   - **总开关与三路独立调压**：`超频功能总开关`（`0x163F`）默认开启（设为禁用可一键跳过）；通过 `MSR 0x150` Plane 0 / Plane 2 / Plane 3 独立下发 IA 核心、CLR 环形总线与 SA 负压（Domain 3 先以 `0x80000310` 探测再写 `0x80000311`，`5–110 mV`，`5 mV` 步进，默认 `0 mV` 零风险起步）；
   - **SDM 硬件微码门控 + IFR PL1/PL2 & PCU CSR 功耗墙同步**：通过 `wrmsr(0x8B,0) → cpuid(1) → rdmsr(0x8B)` 自检，仅在 `CPUID == 0x306F2` 且无微码加载时执行 Haswell-EP 全核睿频解锁（插 E5 v4 时自动跳过倍频解锁），读取 IFR PL1/PL2（`0`/未启用回退 `205 W / 230 W`）同步写入 `MSR 0x610` 与 PCU CSR `0x0A0040E8/EC`，最终置位 `MSR 0x194[20]` (`OC_LOCK`)。
4. **解锁隐藏超频菜单（保留原厂已开放内存时序）**
   - 本板原厂 `Platform` IFR 已原生开放 `页面策略` (`Page Policy`, `0x007D`)、`内存训练` (`Memory Training`, `0x007E`) 与 `内存时序与电压手动调节` (`Memory Timings & Voltage Override`, `0x0081`)，因此保持原厂布局不变（`$SPF` 偏移零改动）；
   - 解除 Xeon E5 非 K 处理器下对 **`超频功能总开关` (`OverClocking Feature`, `0x03F0`)**（`EQ(Q=0x13FD, 0x00) → 0xFF`）与 **`至尊版 (XE) 倍频限制` (`XE Ratio Limit`, `0x0381`)**（`TRUE → FALSE`）的 `SUPPRESS_IF` 隐藏限制。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，保留 `MPDT`）**
   - 同步官方鸡血包的干净微码布局：从 `FV[2]` 微码区 `17088572`（`0xE93978`）中移除 Haswell-EP **`0x000306F2 rev 0x3D`**（`0x8400` B），将 `0x000406F0` 与 **`0x000406F1 rev 0x0B000038`（Broadwell-EP E5 v4 正式版）** 前移对齐并同步更新 `FIT[1..3]`（`0xD90000`），**完整保留末尾 `MPDT` 结构（`0xEB3994`）** 与 `0x000306F1` 微码。
6. **官方原生 `PciBus` Resizable BAR 开箱启用（免 `ReBarDxe` 与 `ReBarState.exe`）**
   - 经核验，本板原厂 `PciBus`（`3C1DE39F`）已原生内置 PCIe ExtCap `0x15` Resizable BAR 引擎（与 `Angxun-X99-XD3` 逐字节一致），直接绑定 `Setup[0x0048]` (`Above 4G Decoding`) 与 `Setup[0x0049]` (`Re-Size BAR Support`)；
   - 现已默认启用 `Above 4G Decoding` 与 `Re-Size BAR Support` 并禁用 `CSM`，**清 CMOS 后开箱自动开启原生 Resizable BAR，无需运行 `ReBarState.exe`**。
7. **四重默认存储全同步（`FV_NVRAM StdDefaults`、`9221315B`、`FE612B72 ($SPF)` 与 `Setup/Platform` IFR）**
   - `Above 4G Decoding = Enabled`（`0x0048 = 1`）、`Re-Size BAR Support = Enabled`（`0x0049 = 1`）、`CSM Support = Disabled`（`0x0075 = 0`）
   - `OverClocking Feature = Enabled`（`0x163F = 1`）、`Overclocking Lock = Disable`（`0x13FD = 1`，原厂反向定义）
   - `CPU C State = Enable`（`0x0069 = 1`）、`Package C State limit = C2 state`（`0x006C = 1`）、`CPU C3 report = Disable`（`0x006D = 0`）、`CPU C6 report = Disable`（`0x006E = 0`）
   - `PCH DMI ASPM = Disabled`（`0x01B5 = 0`）、`PCIe Root Port 1~8 L1 Substates = Disabled`（`0x0281–0x0288 = 0`）、`ACPI Sleep State = Disabled`（`0x002A = 0`）、`MemTest = Disable`（`0x11EF = 0`）、`Command Timing = Auto`（`0x1245 = 0`）

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

> **`bak/` 文件夹说明**：本主板 `bak/` 文件夹内的 [`X9MPS007.bin`](bak/X9MPS007.bin) 即为对应 **精粤 X99M GAMING D3/ARGB** 主板用于本次魔改作为基底的官方原厂 BIOS 文件（16 MB 完整原片，同时用于前 8 MB 一致性对比与原厂回退）。

```text
Jingyue-X99M-GAMING-D3-ARGB/
├─ MGD3ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ MGD3ZH_DEF_8M.bin                   # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ MGD3ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ MGD3ZH_DEF.ROM                      # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_MGD3_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_MGD3_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_MGD3.bat / X_MGD3_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # 本说明文档
└─ bak/
   └─ X9MPS007.bin                     # 本主板原厂基底 BIOS 文件（X99M GAMING D3/ARGB，2026-03-18，16MB）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`MGD3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows 下 `-bios` 首选） | `c04cfd984112723b4eab6a5c00281d1c` | `e9c477bf44b03db181f573bbfa59f5e3528503d43b3016ca178a36e14d85c9b0` |
| **`MGD3ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `4ce2b431708e511eef3180b26fbfac9b` | `c69b82a5ebdfacca0c66d5bbad8153dccd095c61f5f3b6b3277d1c720b904bf6` |
| **`MGD3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `670389b379b4692a3edbe9cc3d9b9b88` | `1b64205602c63f65a389f9d577020636f01df7e9fd33894c69713080f5ce313e` |
| **`MGD3ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `aaa5db41755d897fc29f6960f1bafb19` | `c48582e305fef674cee5c8ed9fdb25b8e1fa973162e3aeb1231899241a084750` |
| [`bak/X9MPS007.bin`](bak/X9MPS007.bin) | `16,777,216` | 官方原厂 16MB 底包（`X9MPS007`，2026-03-18） | `b62f01a279a195a18cd700e56e66a5ba` | `9d52305975bcf093741eb7f0c39bfa95cabd12c3d3ab3f82f8ae7ab9b68713fd` |

</details>
