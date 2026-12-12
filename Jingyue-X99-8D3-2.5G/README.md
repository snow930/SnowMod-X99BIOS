# 精粤 JGINYUE X99-8D3/2.5G 双路（定制版 BIOS）

> **适用主板**：精粤 X99-8D3/2.5G 双路主板（`$FID = J9984301`，2024-09-20，双路 Dual-Socket LGA2011-3 DDR3，16 MB SPI Flash）
>
> **验证状态**：`⚠️ 暂未实机测试`（已完成全部结构校验与双路伴随驱动编译校验，尚待实机上电反馈；建议刷写前自备编程器或保留原厂镜像应急）
>
> **快速入口**：[📦 下载一键刷写套件 (`X99-8D3-2.5G-flash-kit.zip`)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip)

基于精粤官方 **X99-8D3/2.5G（`J9984301`）** 原厂 16 MB 固件 [`bak/J9984301.bin`](bak/J9984301.bin) 深度定制的开箱即用中英对照与批注菜单的全动态鸡血 BIOS。刷入后无需外挂 EFI 驱动，直接在 BIOS 中文菜单里就能调节两颗 CPU 的核心、缓存与系统代理（IA/CLR/SA）三路独立负压降压，并自带原生 Resizable BAR。

---

## ✨ 刷完能带来什么？

- **双路全核鸡血 + IA / CLR / SA 三路独立降压**：内置 `A134C001` v5 主驱动与专属双路伴随驱动 [`src/J8d3MpAll.efi`](src/J8d3MpAll.efi)（保留原厂未改动的 `PpmInitialize`），自动把两颗 CPU（Socket 0 与 Socket 1）的倍频墙、功耗墙（含双路 PCU CSR `0x0A0040E8/EC`）以及 **IA（核心）/ CLR（环形总线/缓存）/ SA（非核心/系统代理）** 独立负压（`5` 至 `110 mV`）同步一致，告别外挂 EFI。
- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；嵌入 `SimSun 16px` 点阵字库，保留精粤双路专有风扇、双 2.5G 网卡与电源唤醒控制，所有提示文字 0 缺字显示。
- **原生 Resizable BAR 开箱即用（免工具）**：主板原厂 `PciBus` 已原生支持 Resizable BAR，本版默认启用 `Above 4G` 与 `Re-Size BAR Support` 并关闭 `CSM`，清 CMOS 后自动生效，**不需要再运行 `ReBarState.exe`**。
- **解锁隐藏菜单 + 降压防冻屏调优**：解锁被原厂隐藏的超频设置、内存页面策略/训练和 XE 倍频限制；默认设为封装 `C2` 状态并关闭 `C3/C6`，降低大幅降压后轻载待机掉压重启或冻屏的概率。
- **保留原厂底层 + Win11 防蓝屏脚本**：前 8 MB（IFD/ME）与官方原片逐字节一致，完整保留板载双 2.5G 网卡、声卡与智能温控；随附 `WIN11_MCUPDATE_TOGGLE.bat` 一键安全旁路系统热加载微码。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **本版本当前为 `⚠️ 暂未实机测试`**：请务必先核对主板确认为 **精粤 X99-8D3/2.5G 双路主板**（16 MB SPI Flash），切勿跨型号混刷；建议提前留存原厂备份或准备编程器以防万一。
> 2. **刷写脚本交互选择 `[1]` 甜点默认版 vs `[2]` 原版默认版（`_DEF`）**：运行刷写脚本时会提示选择版本——**现代支持 UEFI 的显卡请选 `[1]`（甜点默认版）**，默认关闭 CSM 并开启 Above 4G/ReBAR 与稳定性调优；如果您使用的是**关闭 CSM 后无法显示的老显卡 / 无 GOP 亮机卡**，请选择 **`[2]`（原版默认版 `8D3ZH_DEF_8M.bin` / `8D3ZH_DEF.ROM`）**，它会完整保留全部魔改功能与菜单解锁，但保留原厂默认开关（默认开启 CSM、关闭 Above 4G/ReBAR）。
> 3. **优先使用 8 MB 纯 BIOS 区刷写脚本（[`FLASH_WINDOWS_8D3_BIOS_ONLY.bat`](FLASH_WINDOWS_8D3_BIOS_ONLY.bat)）**：仅刷写后 8 MB BIOS 区，不动主板原厂前 8 MB IFD/ME 区域，风险最低且会自动备份当前固件；请将整个套件解压到**纯英文短路径**（如 `D:\8D3\`）再运行，刷写期间切勿断电。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 首选（仅刷 8 MB BIOS 区）**：将目录放到纯英文短路径（如 `D:\8D3\`），右键 [`FLASH_WINDOWS_8D3_BIOS_ONLY.bat`](FLASH_WINDOWS_8D3_BIOS_ONLY.bat) → **以管理员身份运行**。按提示选 `[1]` 甜点默认版（或老显卡选 `[2]` 原版默认版），脚本会自动备份当前 BIOS 到 `BACKUP_BIOS_PRE_8D3.BIN` 并写入 `8D3ZH_8M.bin`，当 FPT 询问是否继续时按 `Y`。
- **Windows 整片刷写（16 MB 备用）**：仅在明确需要整片覆写且 ME/IFD 未锁定时，运行 [`FLASH_WINDOWS_8D3_FULL.bat`](FLASH_WINDOWS_8D3_FULL.bat) 刷入 `8D3ZH.ROM`。
- **DOS 方式**：将文件复制到 FreeDOS 启动 U 盘，引导进入 DOS 后运行 [`X_8D3.bat`](X_8D3.bat) 并按 `Y`。

### 第二步：清 CMOS 并按需调节降压与倍频
1. 刷写完成后关机断电清 CMOS（抠电池或短接跳线），或开机进 BIOS 按 **`F3`** 加载优化默认值并按 **`F4`** 保存重启。
2. 开机后鸡血总开关、原生 ReBAR、纯 UEFI 及 C2 防掉压优化已全部默认生效，**此时默认负压为 `0 mV` 零风险起步**，可先确认双路系统稳定启动。
3. 按需进 BIOS 的 **`IntelRCSetup`（`Intel 平台设置 → 超频设置`）** 微调核心/缓存降压与倍频：

| BIOS 菜单路径 | 本版默认值 | 通俗说明与推荐调节范围 |
| :--- | :--- | :--- |
| `OverClocking Feature`（超频功能总开关） | **Enabled（启用）** | `A134C001` 与双路 `J8d3MpAll` 总开关；排障时设为 `Disabled` 即可一键关闭鸡血与调压 |
| `Core Voltage Offset`（核心电压偏移） | `0`（`-` 符号） | 建议从 `40`~`50`（即 `-40` 至 `-50 mV`）起步烤机，体质好可探至 `-5` 至 `-110 mV` |
| `CLR Voltage Offset`（环形总线/缓存电压偏移） | `0`（`-` 符号） | 控制三级缓存与环形总线电压，建议 `-30`~`-45 mV`，避免过低引起 WHEA 报错 |
| `Uncore / SA Voltage Offset`（非核心/系统代理电压偏移） | `0`（`-` 符号） | 建议 `0`~`-30 mV`（`5–110 mV`），运行前自动探测 `0x80000310`，若步进屏蔽则安全跳过 |
| `Package C State limit`（封装 C 状态限制） | **C2 state** | 兼顾待机节能与双路降压满载切换稳定性 |
| `CPU C3 / C6 report` | **Disabled（禁用）** | 防止深度休眠掉压导致双路平台轻载重启或冻屏 |
| `Above 4G Decoding` / `Re-Size BAR Support` | **Enabled（启用）** | 原生 `PciBus` 支持大显存显卡与 ReBAR，开箱生效 |
| `CSM Support`（兼容性支持模块） | **Disabled（禁用）** | 纯 UEFI 引导，避免 CSM 冲突导致 ReBAR 失效 |

> [!WARNING]
> **调压必看：`偏移符号`（Prefix）必须选择 `[-]`（负压）！** 保持默认或错选 `[+]` 不会产生降压效果，调节 `Core` 或 `CLR` 电压偏移时请务必确认符号为 `[-]`。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Windows 11 微码安全旁路与核验
- **Windows 11 用户**：右键以管理员身份运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat)，按 `Y` 启用微软签名级微码旁路（防止系统更新把 Haswell-EP `0x306F2` 微码热加载回来导致鸡血失效；**切勿直接手动删除 `System32\mcupdate_GenuineIntel.dll`**）。
- **ReBAR 说明**：本版使用原生 `PciBus` Resizable BAR，**无需再运行 `ReBarState.exe`**，进系统用 GPU-Z 查看 `Resizable BAR` 显示 `Enabled` 即可。

---

## ❓ 常见问题与回退

- **Q：刷完开机黑屏、无显示（尤其是老显卡）怎么办？**
  - 若使用无 GOP 支持的老显卡且刷入了 `[1]` 甜点默认版，默认关闭 CSM 可能导致无法点亮。可先尝试清 CMOS 后接现代亮机卡进 BIOS 开启 `CSM Support`，或使用编程器/在可显示环境下重新运行刷写脚本并选择 **`[2]` 原版默认版（`8D3ZH_DEF_8M.bin`）**。
  - 若是降压幅度过大（如 `-90 mV` 以上）导致无法自检，直接**清 CMOS** 即可恢复默认 `0 mV` 零偏移。

- **Q：进系统后 GPU-Z 显示 `Resizable BAR: Disabled` 怎么办？**
  - 请进 BIOS 确认 `Advanced / PCI Subsystem` 下的 `Above 4G Decoding` 与 `Re-Size BAR Support` 均为 `Enabled`，且 `Boot / CSM Configuration` 下的 `CSM Support` 为 `Disabled`。
  - 同时确认 Windows 系统盘为 GPT 分区、以纯 UEFI 模式启动，且显卡本身支持 ReBAR 并已安装最新驱动。

- **Q：怀疑鸡血或双路驱动兼容性问题如何快速排查？**
  - 可直接在 BIOS 中将 `OverClocking Feature` 设为 `Disabled`，`J8d3MpAll` 与 `A134C001` 会立即跳过写入；进阶用户也可读取 EFI 变量 `J8d3Dig` / `J8d3Log`（GUID `{425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E}`）查看启动期两路 MSR 执行状态。

- **Q：怎么回退到刷机前或官方原厂底包？**
  - **退回刷机前备份**：在管理员命令行中执行 `fptw64.exe -f BACKUP_BIOS_PRE_8D3.BIN -bios` 即可刷回刷写前自动保存的 8 MB BIOS 区。
  - **退回官方原厂底包**：将 [`bak/J9984301.bin`](bak/J9984301.bin) 复制到当前目录后执行 `fptw64.exe -f J9984301.bin`（或使用 `-bios` 刷写截取的后 8 MB），或在 DOS 下执行 `fpt.exe -f bak\J9984301.bin` 全片恢复；若已无法点亮，可使用 CH341A 等编程器烧录 16 MB [`bak/J9984301.bin`](bak/J9984301.bin)。
  - **恢复 Win11 原版微码**：再次以管理员身份运行 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) 并按 `R` 即可无损还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **双路全核睿频解锁 + 三路独立负压降压（`A134C001` v5 + `J8d3MpAll` v5）**
   - 移植并重编译偏移适配 `J9984301`（`IntelSetup` 长度 `0x17C5`，`OverClocking Feature` 偏移 `0x1619`，`PL1/PL2` 偏移 `0x13B0/0x13B7`，Core 偏移 `0x163F`/`0x1641`，CLR 偏移 `0x167A`/`0x167C`，SA 偏移 `0x167F`/`0x1681`）的超频解锁驱动 `A134C001` v5 与双路 Socket 1 同步伴随驱动 [`src/J8d3MpAll.efi`](src/J8d3MpAll.efi)（详见 [`src/README.md`](src/README.md)，完整保留原厂未改动的 `PpmInitialize`）。
   - 在主板固件使用的 `EFI_MP_SERVICES_PROTOCOL` GUID `{3FDDA605-A76E-4F46-AD29-12F4531B3D08}`（兼容回退 `…3C08`）上同步双路 Socket 0 / Socket 1 的 MSR `0x610`（PL1/PL2）、双路 PCU CSR `0x0A0040E8/EC`、`0x1AD..0x1AF`（倍频墙）、`0x620`（Ring 倍频）、`0x194` 与 Core/CLR/SA OC Mailbox 负压设置（`5` 至 `110 mV`，Domain 3 先以 `0x80000310` 探测）。
   - **已移除 `0x000306F2`（Haswell-EP）微码并同步更新 FIT 表**（保留 `0x406F1 rev 0x0B00002E`、`0x406F0`、`0x306F1`、`0x306F0`）；Windows 11 用户若需屏蔽系统热加载微码可配合 [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat)。
   - 诊断 EFI 变量：`J8d3Dig` / `J8d3Log`（GUID `{425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E}`）。
2. **原生 Resizable BAR + 纯 UEFI 开箱即用（免工具）**
   - 经反汇编确认原厂 `PciBus`（`3C1DE39F`）已原生内置 PCIe Ext Cap `0x15`（读取 `Setup+0x34` Above 4G 与 `Setup+0x35` Re-Size BAR Support），无需注入额外 `ReBarDxe` 或在系统下运行工具。
   - 默认值四路全同步（`FV_NVRAM` + `StdDefaults/9221315B` + `AMITSE $SPF` + `Setup`/`Platform` IFR）：**Above 4G Decoding = Enabled**、**Re-Size BAR Support = Enabled**、**CSM Support = Disabled**。
3. **中英对照与批注菜单 + SimSun 16px 字库**
   - 完整汉化 `AMITSE`（150 条）、`Setup`（836 条）与 `Platform`（5,852 条），保留并汉化精粤 X99-8D3/2.5G 专有菜单项（NCT5532D Super IO 智能风扇、新启动项策略、RTC 定时唤醒、PCH 断电后状态、双 2.5G 板载网卡 1/2 控制等）。
   - 向 `AMITSE` 注入合并自仓库全系 ROM 的 SimSun 16px 点阵字库（103 个半角 + 802 个全角字模，全串 0 缺字），并同步修正 `.rsrc` 与 `.reloc` PE 节表。
4. **解锁原厂隐藏菜单并优化默认能效/稳定性**
   - 解除 `Platform` 内 3 处 `SUPPRESS_IF` 隐藏限制：**OverClocking REF**、**Page Policy & Memory Training**、**XE Ratio Limit**。
   - 默认电源/超频策略：**Package C State limit = C2**、**CPU C3 report = Disabled**、**CPU C6 report = Disabled**、**Overclocking Lock = Disabled（允许解锁）**、**OverClocking Feature = Enabled**。
5. **前 8 MB 原厂结构零改动**
   - `8D3ZH.ROM` 前 8 MB（IFD / ME 区域 `0x000000..0x7FFFFF`）与 [`bak/J9984301.bin`](bak/J9984301.bin) 逐字节一致。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Jingyue-X99-8D3-2.5G/
├─ 8D3ZH_8M.bin                       # 后 8 MB 纯 BIOS 区域镜像（Windows 下推荐 -bios）
├─ 8D3ZH_DEF_8M.bin                   # 原版默认版 8MB 纯 BIOS 区（保持原厂默认，老显卡/无 GOP 兼容）
├─ 8D3ZH.ROM                          # 完整 16 MB 魔改镜像（编程器 / DOS 全片刷写）
├─ 8D3ZH_DEF.ROM                      # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_8D3_BIOS_ONLY.bat    # Windows 管理员推荐：备份 + 仅刷 8MB BIOS 区
├─ FLASH_WINDOWS_8D3_FULL.bat         # Windows 备用：整片 16MB 刷写
├─ X_8D3.bat / X_8D3_NOBACKUP.bat     # DOS / FreeDOS 整片 16MB 刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat          # Windows 11 一键禁用/恢复系统级 mcupdate_GenuineIntel.dll
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                          # 本说明文档
├─ src/                               # 双路伴随驱动源码与编译打包脚本
│  ├─ J8d3MpAll.efi                   # 双路 Socket 1 同步驱动（PE 校验和 0x0000708D）
│  ├─ J8d3MpAll.c / chkstk.asm / pack_ffs.py / README.md
└─ bak/
   └─ J9984301.bin                    # 精粤原厂 J9984301（2024-09-20）备份镜像（16MB）
```

| 文件 | 大小（字节） | MD5 | SHA-256 | 说明 |
| :--- | ---: | :--- | :--- | :--- |
| [`8D3ZH.ROM`](8D3ZH.ROM) | `16,777,216` | `da2ef6c2cad7a251c7979dee456033a4` | `8fc9ec720c8f8e032e6ebb66e3bc2b42efcd679b1724a1950a423271bf53ac6f` | 完整 16 MB 魔改镜像（编程器 / DOS 全片刷写） |
| [`8D3ZH_DEF.ROM`](8D3ZH_DEF.ROM) | `16,777,216` | `2770a541fad6407e0d14013a1d5dd272` | `bb6e8738127fdbf4f5d0c097c1ddba3b7dc16220bc66de8ccf1f7b51b2696758` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） |
| [`8D3ZH_8M.bin`](8D3ZH_8M.bin) | `8,388,608` | `892d32bfd5c26a6982738b6ad062cb79` | `2f58c116402eb76342539a419d349069867b7a8877cd729226f9ccf7f91c9137` | 后 8 MB 纯 BIOS 区域镜像（Windows 下推荐 `-bios`） |
| [`8D3ZH_DEF_8M.bin`](8D3ZH_DEF_8M.bin) | `8,388,608` | `86003eec4e3bbf2c594f1cf25d4d2806` | `b9053691d215284ea3e95c393c720aa67a6300e9a6f56e600091c88276d6eea4` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） |
| [`bak/J9984301.bin`](bak/J9984301.bin) | `16,777,216` | `e824f4e33f5718364b96df0311179707` | `8ec1eb8f3868b6058e61ad06cf05fde2f40a7adde92aa0b84d4a8757d8f5a07e` | 精粤原厂 `J9984301`（2024-09-20）备份镜像 |
| [`src/J8d3MpAll.efi`](src/J8d3MpAll.efi) | `7,680` | `4db194ba165200d679225c51da476f2a` | `7711455a6376ab7e4e3bfcfa613d212500a2d9b68632198c58bdefa1fb30eaed` | 双路 Socket 1 同步驱动（PE 校验和 `0x0000708D`） |

**配套脚本与工具说明**：
- [`FLASH_WINDOWS_8D3_BIOS_ONLY.bat`](FLASH_WINDOWS_8D3_BIOS_ONLY.bat)：**Windows 管理员推荐**（先备份原厂 BIOS 到 `BACKUP_BIOS_PRE_8D3.BIN`，再通过 `fptw64.exe -bios` 仅刷入 `8D3ZH_8M.bin` 或 `8D3ZH_DEF_8M.bin`，不触碰 ME/IFD）。
- [`FLASH_WINDOWS_8D3_FULL.bat`](FLASH_WINDOWS_8D3_FULL.bat)：Windows 下刷写完整 16 MB `8D3ZH.ROM` / `8D3ZH_DEF.ROM`（仅在 ME/IFD 解锁时适用，通常优先选 `_BIOS_ONLY`）。
- [`X_8D3.bat`](X_8D3.bat) / [`X_8D3_NOBACKUP.bat`](X_8D3_NOBACKUP.bat)：DOS / FreeDOS 下使用精粤原版 `fpt.exe` + `fparts.txt` 刷写 16 MB 镜像。
- [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat)：Windows 11 一键禁用/恢复系统级 `mcupdate_GenuineIntel.dll`（供 `0x306F2` Haswell-EP 处理器鸡血调试使用）。

</details>
