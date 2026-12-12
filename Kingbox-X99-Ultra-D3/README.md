# 黑金刚 KINGBOX X99Ultra-D3（定制版 BIOS）

> **适用主板**：黑金刚 KINGBOX X99Ultra-D3（含 `KINGBOX X99Ultra-V2.0-D3`，`$FID = X9UD3001`，SMBIOS `KINGBOX / X99Ultra-D3`，8 MB 纯 BIOS Region）
> **验证状态**：⚠️ 暂未实机测试
> **快速入口**：[📦 下载一键刷写套件 (Kingbox-X99-Ultra-D3-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D3/Kingbox-X99-Ultra-D3-flash-kit.zip)

基于黑金刚 X99Ultra-D3 原厂 8 MB 纯 BIOS Region 底包 [`bak/X9UD3001_8M.rom`](bak/X9UD3001_8M.rom) 深度定制（经逐 FFS 模块比对，`KINGBOX X99Ultra-V2.0-D3` 2026-04-24 8 MB 提取包与 `X9UD3001` 全部 310 个模块代码完全一致，仅 SMBIOS 日期不同，可直接通用本固件）。**不用手动外挂 EFI 驱动**，刷完即可在全中文界面里直接调核心/缓存/SA 三路降压与全核鸡血，并原生支持 ReBAR 开箱即用。

## ✨ 刷完能带来什么？

- ⚡ **E5 v3 全核鸡血 + 三路独立降压（v5）**：内置 `A134C001` v5 鸡血引擎，支持 **核心（IA）/ 缓存（CLR）/ 系统代理（SA）** 三路独立负压（`5–110 mV`），并同步放宽功耗墙；同时保留 E5 v4 微码，插 v4 CPU 也能正常使用。
- 🌐 **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；重做 913 字形 `SimSun 16px` 点阵字库，无乱码、无缺字、无术语错译，并保留 SnowMod 图形 Logo 与三层品牌印记。
- 🚀 **原厂原生 ReBAR 开箱即用**：保留原厂原生 `PciBus` ReBAR 引擎并默认开启，清 CMOS 后自动生效，**不需要运行 `ReBarState.exe`**。
- 🔓 **解锁隐藏超频菜单（含防灰显）**：解除 `超频设置` 隐藏与灰显限制，同步开放 `页面策略`、`内存训练`、`XE 倍频限制` 等进阶菜单。
- 🛡️ **开箱甜点调优 + 8 MB 纯区安全刷写**：默认关闭 CSM、优化 C2 状态与 PCIe ASPM/L1 稳定性；因为原厂底包为 8 MB 纯 BIOS Region，本套件只刷写 8 MB BIOS 区，完整保留你主板原有的 IFD 与 ME。

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **未实机测试提醒 & 核对型号**：本固件 **⚠️ 暂未实机测试**（已完成全部校验和、LZMA 流、点阵字库、`audit-ffs` 与 `capstone` 反汇编审计，尚待实机反馈）。刷写有风险，请务必确认主板为 **黑金刚 KINGBOX X99Ultra-D3 / X99Ultra-V2.0-D3（`$FID = X9UD3001`）**，并在刷前准备好稳定电源。
> 2. **刷写时选 `[1]` 还是 `[2]`？**：运行脚本时会让你选择版本：
>    - **`[1]` 甜点默认版（`KBD3ZH_8M.bin`，现代显卡推荐）**：默认关闭 CSM、开启 Above 4G 与原生 ReBAR，并启用鸡血/C-State/ASPM 调优。
>    - **`[2]` 原版默认版（`KBD3ZH_DEF_8M.bin`，老显卡兼容）**：保留全部魔改功能及中英对照与批注菜单，但把默认设置恢复为原厂默认（默认开启 CSM、关闭 Above 4G/ReBAR），**专为关闭 CSM 后黑屏的老显卡 / 无 GOP 显卡准备**。
> 3. **仅提供 8 MB BIOS 区镜像（绝对不动 IFD/ME）**：本板原厂底包为 8 MB 纯 BIOS Region（不含 IFD/ME/GbE），因此本套件**仅提供 8 MB 镜像（`KBD3ZH_8M.bin` / `KBD3ZH_DEF_8M.bin`）与 `-bios` 刷写脚本**。请解压到纯英文短路径后，右键以管理员身份运行 **`FLASH_WINDOWS_KBD3_BIOS_ONLY.bat`**（会自动校验 `8388608` 字节、备份原片并在刷后回读校验）。

## 🚀 三步刷写与上手

### 第一步：一键刷入 BIOS

1. 将套件解压到**纯英文短路径**（例如 `C:\KBD3\`，避免中文路径导致 FPT 工具报错）。
2. 右键 **`FLASH_WINDOWS_KBD3_BIOS_ONLY.bat`** → 选择 **以管理员身份运行**。
3. 根据你的显卡选择 **`1`**（甜点默认版，现代显卡推荐）或 **`2`**（原版默认版，老显卡防黑屏），确认主板型号后输入 **`Y`**；脚本会先备份当前 8 MB BIOS 区到 `BACKUP_BIOS_PRE_KBD3.BIN` 并核对字节大小，随后开始刷写（FPT 提示是否继续时按 **`Y`**）并自动回读校验。（DOS 启动盘环境可用 `X_KBD3_BIOS_ONLY.bat`。）
4. 校验通过后按提示重启电脑。

### 第二步：清 CMOS 与新手调压推荐

1. 重启后请**清一次 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认值，再按 **`F4`** 保存并重启），确保四重默认设置全部生效。
2. 默认状态下负压为 `0 mV` 零风险，鸡血总开关、C2 防掉压与原生 ReBAR（甜点版）均已生效。
3. 如需降压降温或手动限制倍频，进入 BIOS：**`Intel 平台设置 → 超频设置`**：

| 设置项（`Intel 平台设置 → 超频设置`） | 怎么填（新手推荐） | 大白话说明 |
|---|---|---|
| `超频功能总开关` | `启用`（已默认开启） | 鸡血与调压总开关，想暂时关闭调压和鸡血时禁用即可 |
| `核心最大超频倍频` | `0`（自动满血）或按需填倍频 | `0` 自动解锁全核最高睿频；嫌满载温度高可手动调低 |
| `核心电压偏移` / `偏移符号` | `40` ~ `60` / **`[-]`** | 建议 Core 从 `-40 mV` 起步烤机，逐级加压验证（`5–110 mV`） |
| `环形总线电压偏移` / `偏移符号` | `30` ~ `45` / **`[-]`** | 缓存降压别太激进以免报 WHEA 蓝屏（`5–110 mV`） |
| `Uncore (SA) 电压偏移` / `偏移符号` | `0` 或 `20` ~ `30` / **`[-]`** | SA（非核心/系统代理）单独降压，大内存/四通道建议保守或留 `0` |
| `封装 C 状态限制` / `C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅降压后轻重负载切换瞬间冻屏重启 |

> [!WARNING]
> **调压时 `偏移符号` 必须选 `[-]`（负号）！** 本固件已将默认符号预设为 `[-]`，请勿改为 `[+]`，每次调低电压后务必烤机验证稳定性。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Win11 微码安全旁路

1. 进入 Windows 后，双击（或右键以管理员身份运行） **`WIN11_MCUPDATE_TOGGLE.bat`**，按 **`Y`** 启用微软签名微码旁路（防止 Win11 24H2/25H2 系统自动更新微码导致鸡血失效；**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
2. 本版使用原厂原生 `PciBus` ReBAR 引擎，**无需运行 `ReBarState.exe`**。
3. **重启电脑**，打开 HWiNFO / CPU-Z / GPU-Z 即可查看全核睿频、三路负压与 ReBAR 状态。

## ❓ 常见问题与回退

**Q：刷完开机黑屏、风扇转但显示器没画面怎么办？**
- 如果用的是老显卡或无 GOP 显卡，关闭 CSM 后会无法显示。请先尝试断电扣电池清 CMOS；若依然黑屏，可临时换亮机卡或用编程器刷入 **`[2]` 原版默认版（`KBD3ZH_DEF_8M.bin`）**（默认开启 CSM），或者进 BIOS 手动把 `CSM` 改回 `Enabled`。

**Q：进系统后 GPU-Z 显示 ReBAR 是 Disabled 怎么办？**
- 本版使用原生 ReBAR，不需要 `ReBarState.exe`。如果你选的是 `[2]` 原版默认版（`_DEF`），进 BIOS 开启 `Above 4G Decoding` 与 `Re-Size BAR Support` 并关闭 `CSM` 即可；如果选 `[1]` 仍显示禁用，请清一次 CMOS 或在 BIOS 内按 `F3` 载入优化默认再按 `F4` 保存。

**Q：怎么回退到刷机前或官方原厂底包？**
1. **方式一（还原刷机前备份）**：在纯英文目录中用管理员终端执行：
   `fptw64.exe -f BACKUP_BIOS_PRE_KBD3.BIN -bios`
2. **方式二（刷回原厂 8 MB 底包）**：使用 [`bak/X9UD3001_8M.rom`](bak/X9UD3001_8M.rom)（可将其复制到当前目录，或直接指定路径），**务必带上 `-bios` 参数**：
   `fptw64.exe -f X9UD3001_8M.rom -bios`
3. **还原 Win11 原版微码**：运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可一键无损恢复。

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于黑金刚 **X99Ultra-D3** 原厂 8 MB 纯 BIOS Region 底包 [`bak/X9UD3001_8M.rom`](bak/X9UD3001_8M.rom)（`$FID = X9UD3001`，不含 IFD/ME/GbE）深度定制。已完成全部 FV/FFS 校验和、233 路 LZMA 流、SimSun 16px 零缺字点阵、四重默认存储同步、`audit-ffs` 与 `capstone` 反汇编审计。

1. **原厂基底保留与 SnowMod 三层品牌印记**
   - 完整保留原厂静态 SMBIOS (`DAF4BF89`)、SIO 监控 (`GenericSio` / `SioDxeInit` / `NCT5532DPeiInit`) 与原生 `PciBus`；
   - `AMITSE.efi` 顶底栏更新为 `SnowMod-X99BIOS`（重算 PE CheckSum 并保留 `%04x` / `%x.%02x.%04x`）；开机 Logo (`7BB28B99`) 将 `brand_logo.bmp` 等比超采样重渲染为匹配原厂规格的 **`1920×1080 24bpp BI_RGB`** 纯黑底 SnowMod 图形 Logo；
   - `SnowModBrandDxe` (`5A90D301`) 在 `ReadyToBoot` 更新 Type 0（`SnowMod-X99BIOS (AMI)` / `SnowMod-X99D3-V10` / `12/05/2026`）、Type 1（`X99Ultra-D3 (SnowMod-X99BIOS)`）、Type 2 Version（`V1.0 / SnowMod-V10`）与首条 Type 11 OEM 串，**保留 Type 2 原厂厂商与型号（`KINGBOX / X99Ultra-D3`）**。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   - `Setup` 左栏 `678` / 帮助 `155`、`Platform` 左栏 `4310` / 帮助 `868`、`AMITSE` `160` 条全部汉化；
   - 从零构建 **913 字形**（103 半角 + 810 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **`A134C001` v5 全动态鸡血 + 三路负压 + PCU CSR RAPL 同步 + `PpmInitialize` 解耦**
   - 针对本板 `IntelSetup`（总长 **`0x17EC`**，`OverClocking Feature = 0x163F`、`Core Max OC Ratio = 0x1661`、`Core Voltage Offset/Prefix = 0x1665/0x1667`、`CLR Max OC Ratio = 0x169C`、`CLR Voltage Offset/Prefix = 0x16A0/0x16A2`、`CLR Min Ratio = 0x17C8`、`Uncore(SA) Voltage Offset/Prefix = 0x16A5/0x16A7`、`PL1 = 0x13D6`、`PL2 = 0x13DD`）注入单路 `A134C001` v5 驱动（标准双 GUID DEPEX：`665E3FF6... AND 0067835F...`）；
   - 支持 IA / CLR / SA（`0x80000310` 探测后写 `0x80000311`）三路独立 `[-]` 负压（`5–110 mV`），`RUN_BUSY` 轮询；`MSR 0x610` 与 PCU CSR `0x0A0040E8/EC` RMW（205W/230W 兜底 + 300W/350W 钳位，禁设 Lock）+ `PpmInitialize` 三点补丁（零售 E5 v3 仍受 `pcode` 熔丝上限约束，`[待实机验证]`）。
4. **隐藏超频菜单解锁（含防灰显）与原厂原生 ReBAR**
   - 同步解除 `OverClocking Feature (0x03F0)` 外层 `SuppressIf (0x13FD==0)` 与内层 `GrayOutIf (0x13FC==1)`，并解锁 `Page Policy`、`Memory Training`、`XE Ratio Limit`；`Form 0x0081` 原厂已开放，`$SPF (FE612B72)` 仅同步 19 项默认值，无需指针平移；
   - 原厂 `PciBus (3C1DE39F)` 已内置原生 ExtCap `0x15` ReBAR（`@0xD736` 读取 `Setup[0x48]/[0x49]`），保持 `PciBus` 零改动，默认开启 `Above 4G` + `Re-Size BAR Support` 并禁用 `CSM`。
5. **精准微码清理与四重默认同步**
   - 移除 `0x000306F2 rev 0x3D`，保留 `0x0306F1`、`0x0406F0` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**、`MPDT` 与 `FIT`（保持 `C_V=0`）；
   - 同步 `FV[0]` + `FV[1]` `StdDefaults` + `9221315B` + `$SPF` + `Setup/Platform IFR`：特别将**反向逻辑 `Overclocking Lock (0x13FD)` 由原厂 `0` 修正为 `1 (Disabled)`**，其余甜点值（C2、C3/C6 关、ASPM/L1 关、`Above 4G/ReBAR` 开、CSM 关、四路 Prefix=`[-]`）全部对齐；
   - **原版默认版（`KBD3ZH_DEF_8M.bin`）**：完整保留全部魔改功能，同时将四重默认存储全量恢复为原厂默认设置（默认开启 CSM、关闭 Above 4G/ReBAR 等）。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Kingbox-X99-Ultra-D3/
├─ KBD3ZH_8M.bin                        # 魔改 8MB 纯 BIOS 区（Windows/DOS -bios 刷写）
├─ KBD3ZH_DEF_8M.bin                    # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_KBD3_BIOS_ONLY.bat     # Windows 首选：提权 + 备份 + 8MB 校验 + -bios 刷写 + 回读校验
├─ X_KBD3_BIOS_ONLY.bat                 # DOS：备份 + fpt -f KBD3ZH_8M.bin -bios
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
└─ bak/
   └─ X9UD3001_8M.rom                   # 原厂 8MB BIOS Region 底包（$FID = X9UD3001）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`KBD3ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS Region（`fptw64 -bios` 刷写） | `8b474b635a5ca2a1a3fcdcaed88af86a` | `5af490d63791d23e66990806194aa1724837ab057b00399cc7a467879784b646` |
| **`KBD3ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `bc07e955e7863bf9a36948c4e920bb4b` | `bfb3cff7647d310a16793578a81830ce9796ae605ee8ddb6c52a61b4fb27215d` |
| [`bak/X9UD3001_8M.rom`](bak/X9UD3001_8M.rom) | `8,388,608` | 原厂 8MB BIOS Region 底包（`X9UD3001`） | `16b067c34990fb37c9f388746562ebfe` | `f50cbd2f949932242b8eda6783fc5c119efd8d1482b2a0f6521558a1203cd9f0` |

</details>
