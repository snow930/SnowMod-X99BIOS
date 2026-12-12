# 精粤 JGINYUE X99-TI D3 PLUS（定制版 BIOS）

> **适用主板**：精粤 X99-TI D3 PLUS（`$FID = J99TI302`，2025-08-14 原BIOS版，单路 LGA2011-3 DDR3，16 MB SPI Flash）
>
> **兼容主板**：精粤 X99-TI **D4 PLUS**（可直接刷入本 D3 PLUS 固件正常使用，社区已实测）
>
> **验证状态**：`✅ 社区已实测`（同时已完成全部 FV/FFS 校验和、LZMA 回环、SimSun 16px 零缺字点阵、`$SPF` 偏移重定位、四重默认存储同步与原厂 IFD/ME 逐字节一致性校验）
>
> **社区实测来源**：B 站 [BV1bi1RzKEr2](https://www.bilibili.com/video/BV1bi1RzKEr2) 评论区反馈 —— X99-TI D3 PLUS（2 人成功）：@白马和我都老了、@crabhero 实测点亮可用；X99-TI D4 PLUS（1 人成功）：@白马和我都老了 实测直接刷入 TI D3 PLUS 固件正常使用。
>
> **快速入口**：[📦 下载一键刷写套件 (`X99-TI-D3-PLUS-flash-kit.zip`)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/X99-TI-D3-PLUS-flash-kit.zip)

基于精粤官网 **2025-08-14 版 X99-TI D3 PLUS 原厂底包** [`bak/J99TI302.bin`](bak/J99TI302.bin) 深度定制的开箱即用中英对照与批注菜单的全动态鸡血 BIOS。刷入后告别固定不可调的鸡血驱动，直接在中文 BIOS 菜单里自由调节核心与缓存负压、倍频与内存时序，并开箱支持原生 Resizable BAR。

---

## ✨ 刷完能带来什么？

- **全动态鸡血 + IA / CLR 两路独立降压**：用 `A134C001` 动态引擎取代固定参数的旧驱动，支持在菜单里分别对 **IA（CPU 核心）** 与 **CLR（环形总线/缓存）** 设置 `20–110 mV` 独立负压降压（默认 `0 mV` 起步），并自动放宽功耗墙；换插 E5 v4 处理器时也会自动跳过倍频解锁并保留降压功能。
- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；嵌入 `SimSun 16px` 点阵字库（0 缺字、0 空白点阵）。
- **原生 Resizable BAR 开箱即用（免工具）**：启用官方原厂 `PciBus` 原生 ReBAR，默认开启 `Above 4G Decoding` 与 `Re-Size BAR Support` 并关闭 `CSM`，清 CMOS 后直接生效，**不需要再运行 `ReBarState.exe`**。
- **解锁隐藏超频与内存时序菜单 + 稳定性调优**：解除 `超频功能总开关`、`页面策略`、`内存训练`、`XE 倍频限制` 的隐藏限制，并直接在内存配置内开放 **`内存时序与电压手动调节`**；默认开启 `C2` 封装状态并关闭 `C3/C6` 与多余 PCIe 节能，降低大幅降压轻载掉压冻屏概率。
- **完整保留原厂底层 + Win11 安全旁路脚本**：前 8 MB（IFD/ME）与官方底包逐字节一致，完整保留原厂安全启动、SmartFan 温控与板载网卡/Wi-Fi/声卡驱动；随附 `WIN11_MCUPDATE_TOGGLE.bat` 安全旁路系统微码更新。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与硬件规格**：本套件适用 **精粤 X99-TI D3 PLUS**（单路 LGA2011-3 DDR3，16 MB SPI Flash，底包 `J99TI302`），并兼容 **精粤 X99-TI D4 PLUS**（可直接刷入本固件正常使用，社区已实测）；切勿刷入其他型号，跨型号刷写前请务必留存原厂备份。
>    - **现代支持 UEFI 的显卡请选 `[1]`（甜点默认版）**，默认关闭 CSM 并开启 Above 4G/ReBAR 与鸡血能效优化；如果您使用的是**关闭 CSM 后无法显示的老显卡 / 无 GOP 亮机卡**，请选择 **`[2]`（原版默认版 `TID3ZH_DEF_8M.bin` / `TID3ZH_DEF.ROM`）**，它会完整保留 SimSun 16px 点阵字库、鸡血调压、菜单解锁等全部魔改功能，但恢复原厂默认开关（默认开启 CSM、关闭 Above 4G/ReBAR）。
> 3. **优先使用 8 MB 纯 BIOS 区刷写脚本（[`FLASH_WINDOWS_TID3_BIOS_ONLY.bat`](FLASH_WINDOWS_TID3_BIOS_ONLY.bat)）**：仅覆写后 8 MB BIOS 区，不动主板原厂前 8 MB IFD/ME 区域，风险最低，且自带硬件预检、自动备份与回读校验；请将目录解压到**纯英文短路径**（如 `D:\TID3\`）以管理员身份运行，刷写期间切勿断电。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 首选（仅刷 8 MB BIOS 区）**：将目录放到纯英文短路径下（如 `D:\TID3\`），右键 [`FLASH_WINDOWS_TID3_BIOS_ONLY.bat`](FLASH_WINDOWS_TID3_BIOS_ONLY.bat) → **以管理员身份运行**。按提示选 `[1]` 甜点默认版（或老显卡选 `[2]` 原版默认版），脚本会自动硬件预检、备份 `BACKUP_BIOS_PRE_TID3.BIN`、刷入 `TID3ZH_8M.bin` 并执行回读校验，FPT 提示时按 `Y`。
- **Windows 整片刷写（16 MB 备用）**：如需写入完整 16 MB 镜像，可运行 [`FLASH_WINDOWS_TID3_FULL.bat`](FLASH_WINDOWS_TID3_FULL.bat) 刷入 `TID3ZH.ROM`。
- **DOS 方式**：复制到 FreeDOS 启动 U 盘，引导进入 DOS 后运行 [`X_TID3.bat`](X_TID3.bat) 并按 `Y`。

### 第二步：清 CMOS 并按需调节降压与倍频
1. 刷写完成后重启并清 CMOS，或进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启；
2. 此时超频总开关、原生 Resizable BAR、纯 UEFI、C2 封装限制与 ASPM 优化均已默认生效，**默认负压为 `0 mV` 零风险起步**；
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
> **调压必看：`偏移符号` 必须选择 `[-]`（负压降压）！** 填 `[+]` 不仅无效，还可能引起异常，请务必确认符号设为 `[-]`。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Windows 11 微码安全旁路与验证 ReBAR
- 进入 Windows 后，右键以管理员身份运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 按 `Y` 启用微软签名微码旁路（再次运行可查看状态或按 `R` 无损还原；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
- 本版采用官方原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，直接在系统内用 GPU-Z 查看 `Resizable BAR` 显示 `Enabled` 即可。

---

## ❓ 常见问题与回退

- **Q：刷完开机黑屏进不去系统，或老显卡无画面显示怎么办？**
  - 若使用无 GOP 支持的老显卡且刷入了 `[1]` 甜点默认版，默认关闭 CSM 可能导致无法点亮。可先尝试清 CMOS 后用现代亮机卡进 BIOS 开启 `CSM Support`，或重新运行刷写脚本选择 **`[2]` 原版默认版（`TID3ZH_DEF_8M.bin`）**。
  - 若因降压过深无法自检开机，只需**清 CMOS** 即可恢复默认 `0 mV` 零偏移状态。

- **Q：进系统后 GPU-Z 显示 `Resizable BAR: Disabled` 怎么办？**
  - 请进 BIOS 确认 `Above 4G Decoding` 与 `Re-Size BAR Support` 均为 `启用`，且 `CSM Support` 为 `禁用`。
  - 同时确认 Windows 系统盘为 GPT 分区、以纯 UEFI 模式启动，且显卡自身支持 ReBAR 并已安装新版驱动。

- **Q：怎么回退到刷机前或官方原厂底包？**
  - **退回刷机前备份**：使用刷机时自动生成的 `BACKUP_BIOS_PRE_TID3.BIN`，在管理员命令行中执行 `fptw64.exe -f BACKUP_BIOS_PRE_TID3.BIN -bios`。
  - **退回官方原厂底包**：将 [`bak/J99TI302.bin`](bak/J99TI302.bin) 复制到当前目录并执行 `fptw64.exe -f J99TI302.bin`（或使用编程器烧录该 16 MB 原厂固件）。
  - **恢复 Win11 原版微码**：再次运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 按 `R` 即可无损还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂基底完整保留（IFD / ME / SMBIOS / 硬件驱动）**
   - 来源：<https://www.jginyue.com.cn/index/Article/show/cat_id/48/id/184>（`增加安全启动功能（原BIOS版本）`，底包 `J99TI302.bin`，`$FID = J99TI302`，SMBIOS `JGINYUE / X99-TI D3 PLUS / 5.11 / 08/14/2025`）。
   - `TID3ZH.ROM` 前 8 MB（`0x00000000–0x007FFFFF`，Flash Descriptor / IFD + Intel ME）与官方 `J99TI302.bin` 逐字节一致；
   - 后 8 MB BIOS 区完整保留原厂 `DAF4BF89` SMBIOS 静态数据（`JGINYUE / X99-TI D3 PLUS / 5.11 / 08/14/2025`）、开机 Logo、NCT5532D SmartFan 智能温控、NVMe 协议栈、Secure Boot 安全启动及原厂板载网卡 / Wi-Fi / 音频驱动，随附精粤官网套件原版 `fpt.exe` 与 `fparts.txt`。
2. **中英对照与批注菜单 + 同源 SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE`（`B1DA0ADF`，160 条）、`Setup`（`899407D7`，761 条）与 `Platform`（`abbce13d`，5,714 条）三大核心交互模块，保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行置顶 `[Original English Name]` 对照并在超频、调压、C-State、Above 4G、ReBAR 与 CSM 选项附 `[本固件]` 实效说明；
   - 在保留原厂 `AMITSE` 执行代码的前提下嵌入 `SimSun 16px` 1bpp `SimpleFont` 点阵字库（`103` 窄 + `807` 宽，共 `910` 字形，覆盖去重字符 `902` 个），经校验**全固件 0 缺字、0 空白点阵、0 术语黑名单命中**。
3. **`A134C001` 全动态菜单联动鸡血 + IA / CLR 独立负压引擎**
   - 针对本板 `Platform` `IntelSetup` 结构体（总长 **`0x17CA`** 字节：`OverClocking Feature = 0x161E`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset = 0x1644 / Prefix = 0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset = 0x167F / Prefix = 0x1681`、`CLR Min Ratio = 0x17A6`）注入 `A134C001-0001-4C34-9A00-000000000001` 动态 DXE 驱动（替代官方套件中固定不可调的 `Ser8989_DXETurboHack`）；
   - **总开关与独立调压**：`超频功能总开关`（`0x161E`）默认开启（设为禁用可一键跳过）；通过 `MSR 0x150` Plane 0 / Plane 2 独立下发 IA 核心与 CLR 环形总线负压（`20–110 mV`，`5 mV` 步进，默认 `0 mV` 零风险起步）；
   - **SDM 硬件微码门控 + 功耗墙放宽**：通过 `wrmsr(0x8B,0) → cpuid(1) → rdmsr(0x8B)` 自检，仅在 `CPUID == 0x306F2` 且无微码加载时执行 Haswell-EP 全核睿频解锁（插 E5 v4 时自动跳过倍频解锁），未锁定时自动放宽默认功耗墙至 `PL1 = 220 W / PL2 = 250 W` 并最终置位 `MSR 0x194[20]` (`OC_LOCK`)。
4. **解锁全部隐藏超频与内存时序菜单（`Platform` IFR）**
   - 解除 Xeon E5 处理器下对 **`超频功能总开关` (`OverClocking Feature`, `0x03F0`)**、**`页面策略` (`Page Policy`, `0x007D`)**、**`内存训练` (`Memory Training`, `0x007E`)** 及 **`至尊版 (XE) 倍频限制` (`XE Ratio Limit`, `0x0381`)** 的 `SUPPRESS_IF` 隐藏限制；
   - 在 `内存配置` (`0x0004`) 内直接插入 **`内存时序与电压手动调节` (`Memory Timings & Voltage Override`, `0x0081`)** 入口，可直接调节命令率 (`1N/2N/3N`)、主时序 (`tCL/tRCD/tRP/tRAS`)、副时序与内存电压，并同步将 `$SPF` (`fe612b72`) 内全部 `2,111` 处后移的 `Platform` IFR 偏移精确平移 `+15` 字节。
   - **`SnowMod-TID3-V2` 修复记录**：同步修复 `$SPF + 0x76E90` 处 `Platform` FormSet 包长度（`207012 → 207027`，`+15`）及精准 LZMA 解压长度（`_V5` 同步修复 `A134C001` DEPEX 与 PAD GUID）。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插）**
   - 从 `FV[2]` 微码区 `17088572`（`0xEA1BA8`）与 `FIT[5]`（`0xD90050`）中仅移除 Haswell-EP **`0x000306F2 rev 0x43`** 微码，完整保留末尾 `MPDT` 结构、`0x000306F0`、`0x000306F1`、`0x000406F0` 与 **`0x000406F1 rev 0x0B000036`（Broadwell-EP E5 v4 正式版）**。
6. **官方原生 Resizable BAR 开箱即用（免 `ReBarDxe` 与 `ReBarState.exe`）**
   - 经对比核验，本板原厂 `PciBus`（`3C1DE39F`）与原生 ReBAR 平台仅 `sizeof(Setup)` 一字节之差（`0x55` vs `0x56`），原生内置 PCIe Extended Cap `0x15` Resizable BAR 枚举，直接绑定 `Setup[0x001D]` (`Above 4G Decoding`) 与 `Setup[0x001E]` (`Re-Size BAR Support`)，清 CMOS 后自动生效，**无需运行 `ReBarState.exe`**。
7. **四重默认存储全同步（`FV_NVRAM StdDefaults`、`9221315B`、`FE612B72 ($SPF)` 与 `Setup/Platform` IFR）**
   - `Above 4G Decoding = Enabled` (`0x001D = 1`)、`Re-Size BAR Support = Enabled` (`0x001E = 1`)、`CSM Support = Disabled` (`0x0048 = 0`)
   - `OverClocking Feature = Enabled` (`0x161E = 1`)、`Overclocking Lock = Disable` (`0x13DC = 1`)
   - `CPU C State = Enable` (`0x0069 = 1`)、`Package C State limit = C2 state` (`0x006C = 1`)、`CPU C3 report = Disable` (`0x006D = 0`)、`CPU C6 report = Disable` (`0x006E = 0`)
   - `PCH DMI ASPM = Disabled` (`0x01B5 = 0`)、`PCIe Root Port 1~8 L1 Substates = Disabled` (`0x0281–0x0288 = 0`)、`ACPI Sleep State = Disabled` (`0x000A = 0`)、`MemTest = Disabled` (`0x11EF = 0`)、`Command Timing = Auto` (`0x1245 = 0`)

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Jingyue-X99-TI-D3-PLUS/
├─ TID3ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ TID3ZH_DEF_8M.bin                   # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ TID3ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ TID3ZH_DEF.ROM                      # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_TID3_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_TID3_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_TID3.bat / X_TID3_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # 本说明文档
└─ bak/
   └─ J99TI302.bin                     # 精粤官方原厂 X99-TI D3 PLUS (2025-08-14 原BIOS版) 16MB 底包备份
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`TID3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows 下 `-bios` 首选） | `4e0c8ba85f1cd1c7241fbb1180df292e` | `095a6f22acfb0d31e57c480616f3c57f83eea362e69893532579e0ea53d7c988` |
| **`TID3ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `511505394fd5ff68e3ee57eac2ec52d3` | `33dd8aafa3f4ae2501c810b0a49860d38f6a9e0a863b27498bc5ecf69a568355` |
| **`TID3ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `28dfa3fd5deebf7e922cf1b2647634ba` | `200243fbbd60fc879964cfd5389e05bdebe4e7256e7c4297c3158640c0e8cd09` |
| **`TID3ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `36a36c654b09bd780a8999a11fe4f6cb` | `27113791d22e19ad70aedf64c89ae2719ad00f97ada76d591e7749815dacb5dd` |
| [`bak/J99TI302.bin`](bak/J99TI302.bin) | `16,777,216` | 官方原厂 16MB 底包（`J99TI302`，2025-08-14） | `f6fe5d276a0d533bc4494b1c265683aa` | `ca3b97a78a903281a332311357864b1a2facd35bdb4649c156fcb9ea3e526a20` |

</details>
