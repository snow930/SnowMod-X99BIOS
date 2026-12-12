# 科脑 KOENAO ZX-99EV3 V2.0（定制版 BIOS）

> **适用主板**：科脑 KOENAO `ZX-99EV3 V2.0`（C612，4×DDR4 2+2 布局，`$FID = 99EV3408`，AMI 5.11 `2024-08-29`，SIO `NCT5532D`，16 MB SPI Flash）
> **验证状态**：⚠️ 暂未实机测试（已完成完整固件结构、校验和、字库、`$SPF`/NVAR 四重默认值与指令级静态审计，尚待实机上电反馈）
> **快速入口**：[📦 下载一键刷写套件 (Koenao-X99-EV3-V2.0-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/Koenao-X99-EV3-V2.0-flash-kit.zip) · [📄 原厂 16MB 底包备份](bak/ZX-99EV3_V2.0.rom)

基于科脑 `ZX-99EV3 V2.0` 原厂 16 MB 固件 [`bak/ZX-99EV3_V2.0.rom`](bak/ZX-99EV3_V2.0.rom) 深度定制（不同于早期 [`Koenao-X99-EV3/`](../Koenao-X99-EV3/README.md) 的 `V1.51 / A9EV3403` 与 [`Koenao-X99-EV3-V1.23/`](../Koenao-X99-EV3-V1.23/README.md) 的 `V1.23`，请勿混刷）。**不用手动外挂 EFI 驱动**，刷完即可在全中文界面里直接调核心/缓存/SA 三路降压与全核鸡血，并原生支持 ReBAR 开箱即用。

---

## ✨ 刷完能带来什么？

- ⚡ **E5 v3 全核鸡血 + 三路独立降压（v5）**：内置 `A134C001` v5 鸡血引擎并应用 `PpmInitialize` 三点防覆写补丁，支持 **核心（IA）/ 缓存（CLR）/ 系统代理（SA）** 三路独立 `[-]` 负压（`5–110 mV`），并同步 IFR PL1/PL2 与 PCU CSR 功耗墙；完整保留原厂 `FV_BB` 与 E5 v4 `0x0406F1 rev 0x0B000036` 微码。
- 🌐 **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；从零构建 `915` 字形（`103` 窄 + `812` 宽）`SimSun 16px` 点阵字库，全固件 **0 缺字**，并定制 SnowMod 品牌印记与 `568×151` 灰度开机 Logo。
- 🚀 **原厂原生 ReBAR 开箱即用**：完整保留原厂原生 `PciBus` ReBAR 引擎（`Setup[0x1D]` / `Setup[0x1E]`）并默认开启，清 CMOS 后自动生效，**无需运行 `ReBarState.exe`**。
- 🔓 **解锁隐藏超频与内存菜单**：解除 `超频设置`（`0x03F0`）、`页面策略`（`0x007D`）、`内存训练`（`0x007E`）与 `XE 倍频限制`（`0x0381`）隐藏限制，并在 `内存设置` 中补全 **`内存时序与电压手动调节`（`0x0081`）** 入口及 `$SPF` 偏移同步。
- 🛡️ **开箱甜点调优 + 双版选择**：甜点版默认关闭 CSM、OpROM 统一为 UEFI、封装 C 状态设为 `C2`、禁用 `C3/C6` 与 `PCH DMI ASPM`；另提供 **`EV3V2ZH_DEF`** 原版默认伴随版，兼容无 GOP 老显卡与双卡亮机排查。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **未实机测试提醒 & 核对型号**：本固件 **⚠️ 暂未实机测试**（已完成全部校验和、LZMA 流、点阵字库、`UEFIExtract` 与 `ifrextractor` 静态审计，尚待实机反馈）。刷前请核对主板型号为 **科脑 `ZX-99EV3 V2.0`（`$FID = 99EV3408` / `NCT5532D`）**，切勿与 `V1.51` / `V1.23` 混刷。
> 2. **刷写时选 `[1]` 还是 `[2]`？（双卡 / 老卡用户必看）**：
>    - **`[1]` 甜点默认版（`EV3V2ZH_8M.bin` / `EV3V2ZH.ROM`，现代支持 UEFI GOP 显卡推荐）**：默认关闭 CSM、开启 Above 4G 与原生 ReBAR，并启用鸡血/C-State/ASPM 调优。
>    - **`[2]` 原版默认版（`EV3V2ZH_DEF_8M.bin` / `EV3V2ZH_DEF.ROM`，老显卡 / 双卡兼容）**：保留全部魔改功能及中英对照菜单，仅将四重默认存储恢复为原厂默认（开启 CSM、关闭 Above 4G/ReBAR），**专为关闭 CSM 黑屏的老显卡 / 无 GOP 亮机卡（如老款 R5 240 / R9 等）准备**。
>    - **双卡（如 `CMP 40HX + R5 240`）插槽提示**：刷完清 CMOS 后请**将带视频输出口的亮机卡（`R5 240`）插在 1 号主 PCIe 插槽、`CMP 40HX` 无输出矿卡插在副槽**；若 `R5 240` 不支持纯 UEFI GOP 导致甜点版黑屏，请改刷 **`[2]` 原版默认版**（或借支持 GOP 的显卡进 BIOS 开启 CSM）。
> 3. **优先仅刷 8 MB BIOS 区**：解压到纯英文短路径后，右键以管理员身份运行 **`FLASH_WINDOWS_EV3_V2_BIOS_ONLY.bat`**（自动校验 `8388608` 字节、备份原片并在刷后回读校验，完全不动 IFD/ME）。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入 BIOS
- **Windows 推荐（仅刷 8 MB BIOS 区）**：解压到纯英文短路径（如 `C:\EV3V2\`），右键 **`FLASH_WINDOWS_EV3_V2_BIOS_ONLY.bat`** → **以管理员身份运行**，按提示选择 `1` 或 `2` 并确认 `Y`。
- **整片 16 MB / DOS 刷写**：Windows 整片刷写可用 `FLASH_WINDOWS_EV3_V2_FULL.bat`；DOS 启动盘可用 `X_EV3_V2.bat`（或已备份时用 `X_EV3_V2_NOBACKUP.bat`）。

### 第二步：清 CMOS 与新手调压推荐
1. 刷完重启请**断电清 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认 + **`F4`** 保存重启）。
2. 默认负压为 `0 mV` 零风险起步；如需降压降温，进入 **`Intel 平台设置 → 超频设置`**：

| 设置项（`Intel 平台设置 → 超频设置`） | 怎么填（新手推荐） | 大白话说明 |
|---|---|---|
| `超频功能总开关` | `启用`（已默认开启） | 鸡血与调压总开关 |
| `核心最大超频倍频` | `0`（自动满血）或按需限频 | `0` 自动解锁全核最高睿频 |
| `核心电压偏移` / `偏移符号` | `40` ~ `60` / **`[-]`** | 支持 `5–110 mV` 负压，建议从 `-40 mV` 起步烤机 |
| `环形总线电压偏移` / `偏移符号` | `30` ~ `45` / **`[-]`** | 缓存降压保守一些以防 WHEA 报错（`5–110 mV`） |
| `Uncore (SA) 电压偏移` / `偏移符号` | `0` 或 `20` ~ `30` / **`[-]`** | 系统代理独立负压，大内存/四通道建议保守或留 `0` |

> [!WARNING]
> **调压时 `偏移符号` 必须选 `[-]`（负号）！** 填 `[+]` 不会生效。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Win11 微码安全旁路
- 运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`Y`** 启用微软签名微码旁路（按 `R` 可随时还原，**切勿直接删除 `System32\mcupdate_GenuineIntel.dll`**）。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂硬件基座 & SnowMod 三层品牌印记**
   - 前 8 MB IFD/ME（`0x000000..0x7FFFFF`）与整个 `FV_BB`（`0xDA0000..0xFFFFFF`）与原厂 [`bak/ZX-99EV3_V2.0.rom`](bak/ZX-99EV3_V2.0.rom) 逐字节一致；完整保留 `NCT5532D` Super I/O、板载网卡/声卡驱动与静态 SMBIOS (`DAF4BF89`)。
   - `AMITSE.efi` (`B1DA0ADF`) 顶/底栏 PE 与 `.rsrc` 更新为 `SnowMod-X99BIOS`（重算 PE CheckSum）；开机 Logo (`7BB28B99`) 更新为匹配原厂 `568×151 1bpp` 灰度 BMP；注入 `SnowModBrandDxe` (`5A90D301`, `SnowMod-EV3-V2.1`) 更新 SMBIOS Type 0/1/2/11。
2. **`A134C001` v5 + `PpmInitialize` 三点防覆写**
   - 针对本板 `IntelSetup`（总长 `0x17CA`：`OverClocking Feature=0x161E`、`Core Max OC=0x1640`、`Core Offset/Prefix=0x1644/0x1646`、`CLR Max OC=0x167B`、`CLR Offset/Prefix=0x167F/0x1681`、`CLR Min=0x17A6`、`SA Offset/Prefix=0x1684/0x1686`、`PL1=0x13B5/0x13B7`、`PL2=0x13BB/0x13BC`）注入 `A134C001` v5（`VariableWrite AND CpuCsrAccess` DEPEX）。
   - `PpmInitialize` (`3FFCAE95`) 精确匹配并修补 3 处 `1.0x/1.2x` 功耗墙覆写与 `ExitPmAuth` `0x0A0040EC[31]` 锁死。
3. **原生 ReBAR + IFR 解锁与 `$SPF` 偏移平移 + 四重默认值**
   - 原厂 `PciBus` (`3C1DE39F`) 已内置原生 ReBAR（ExtCap `0x15 @ 0xD6C2`，读取 `Setup[0x1D]` / `Setup[0x1E]`），保持零改动。
   - 解锁 `0x03F0`（`12 06 D4 13 00 00 → FF 00`）、`0x007D`、`0x007E`、`0x0381`，并在 `Form 0x0004` 插入 15 字节 `EFI_IFR_REF` 打开 **`0x0081`（内存时序与电压手动调节）**，同步将 `$SPF` (`FE612B72`) 中 2,111 个 Platform IFR 指针与长度表 (`0x761BC`) 平移 `+15` 字节。
   - **`SnowMod-EV3-V2.1` 修复记录**：恢复 `$SPF` (`FE612B72`) 内部缺失的 `0x18` Freeform Subtype GUID 节头与 `0x15` UI 节封装并写入精确 LZMA 解压长度，同步修正 `A134C001` 小端序 `DEPEX` 与活跃 NVRAM 尾节点。
   - 同步 `FV[0]/FV[1] StdDefaults` 及活跃 `Setup`/`IntelSetup` 尾节点（精确跳过 6 字节副 `Setup`）、`9221315B`、`$SPF` 与 `Setup/Platform` IFR（甜点版开启 `Above 4G` / `Re-Size BAR`、关闭 `CSM`、OpROM `UEFI`、开启 `OverClocking Feature`、禁用 `Overclocking Lock`、预设 `C2` 与禁用 `C3/C6`/`PCH DMI ASPM`）。
4. **原厂微码核查**
   - 原厂 `FV_BB` 与 `FIT` 已不含 `0x000306F2` 微码，仅含 `0x000406F0`、`0x000406F1 rev 0x0B000036`（E5 v4）、`0x000306F0`、`0x000306F1` 与 `MPDT`，直接完整保留。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Koenao-X99-EV3-V2.0/
├─ EV3V2ZH_8M.bin                      # 甜点版 8MB 纯 BIOS 区（Windows -bios 首选）
├─ EV3V2ZH_DEF_8M.bin                  # 原版默认版 8MB 纯 BIOS 区（老显卡/双卡兼容）
├─ EV3V2ZH.ROM                         # 甜点版 16MB 完整镜像
├─ EV3V2ZH_DEF.ROM                     # 原版默认版 16MB 完整镜像
├─ FLASH_WINDOWS_EV3_V2_BIOS_ONLY.bat  # Windows 首选：提权 + 备份 + 8MB 校验 + -bios 刷写 + 回读校验
├─ FLASH_WINDOWS_EV3_V2_FULL.bat       # Windows 备用：16MB 整片刷写
├─ X_EV3_V2.bat / X_EV3_V2_NOBACKUP.bat # DOS 刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat           # Win11 微码旁路开关
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ src/                                # SnowModBrandDxe.c / .efi
├─ README.md
└─ bak/
   └─ ZX-99EV3_V2.0.rom                # 原厂 16MB 底包（$FID = 99EV3408）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`EV3V2ZH.ROM`** | `16,777,216` | 甜点版 16MB 完整镜像 | `e29516a7621d5889ef83568baba7dec6` | `7f340860fbffe62d93c0fa2eac0669c1ca57375c6c38c4700c19ee68589947aa` |
| **`EV3V2ZH_8M.bin`** | `8,388,608` | 甜点版 8MB 纯 BIOS Region | `bfffc21d1d73d0a08cf8a2cd83f43fb8` | `3b90281a9a430fd0c08152adcb80e840bdbcb5fe74ca70d17ade3195fb53e0d5` |
| **`EV3V2ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（老显卡兼容） | `51f3e350eea8f349e9d2ee4f46698072` | `30c4b7f558578cb39cf0c1a557b1443dd2239cffa6327c63e40e05d2d60a2002` |
| **`EV3V2ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（老显卡兼容） | `b777bbd35908d4f8c9895f733e77f033` | `760e8c277fbc957a2f2364aff1fa5f08d0ed8db7cde7e2d143e82ad454f617e8` |
| [`bak/ZX-99EV3_V2.0.rom`](bak/ZX-99EV3_V2.0.rom) | `16,777,216` | 原厂 16MB 底包（`99EV3408`） | `57df71ed31e82dfde4d856b25106b397` | `1dbdc07afb687ae321a6a3710f63772370552630f679a4070b0d4e82dd5fb33c` |

</details>
