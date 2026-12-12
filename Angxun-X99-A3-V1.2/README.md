# 昂迅 ANGXUN X99-A3 V1.2（定制版 BIOS）

> **适用主板**：昂迅 ANGXUN `X99-A3 V1.2`（`$FID = X99A3004`，2024-03-14，SMBIOS `INTEL / X99-A3 / V1.2`，SIO `NCT5532D`，16 MB SPI Flash）
> **验证状态**：⚠️ 暂未实机测试（已完成完整固件结构、校验和、字库、`$SPF`/NVAR 四重默认值与指令级静态审计，尚待实机上电反馈）
> **快速入口**：[📦 下载一键刷写套件 (Angxun-X99-A3-V1.2-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/Angxun-X99-A3-V1.2-flash-kit.zip) · [📄 原厂 16MB 底包备份](bak/X99A3004.bin)

基于昂迅 `X99-A3 V1.2` 原厂 16 MB 底包 [`bak/X99A3004.bin`](bak/X99A3004.bin) 深度定制。**不用手动外挂 EFI 驱动**，刷完即可在全中文界面里直接调核心/缓存/SA 三路降压与全核鸡血，并原生支持 ReBAR 开箱即用。

---

## ✨ 刷完能带来什么？

- ⚡ **E5 v3 全核鸡血 + 三路独立降压（v5）**：内置 `A134C001` v5 鸡血引擎并应用 `PpmInitialize` 三点防覆写补丁，支持 **核心（IA）/ 缓存（CLR）/ 系统代理（SA）** 三路独立 `[-]` 负压（`5–110 mV`），并同步 IFR PL1/PL2 与 PCU CSR 功耗墙；同时保留 E5 v4 `0x0406F1 rev 0x0B000038` 微码。
- 🌐 **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；从零构建 `920` 字形 `SimSun 16px` 点阵字库，0 缺字、0 术语黑名单词，并定制 SnowMod 品牌印记与 `568×151 4bpp` 图形 Logo。
- 🚀 **原厂原生 ReBAR 开箱即用**：保留原厂原生 `PciBus` ReBAR 引擎（`Setup[0x47]` / `Setup[0x48]`）并默认开启，清 CMOS 后自动生效，**无需运行 `ReBarState.exe`**。
- 🔓 **解锁隐藏超频与内存菜单（含防灰显）**：同步解除 `超频设置`（`0x03F0`）外层 `SuppressIf` 与内层 `GrayOutIf (0x13D5==1)` 灰显门控，解锁 `页面策略`（`0x007D`）、`内存训练`（`0x007E`）与 `XE 倍频限制`（`0x0381`）（原厂已在 `Form 0x0004` 开放 `0x0081` 时序电压菜单）。
- 🛡️ **开箱甜点调优 + 双版选择**：甜点版默认关闭 CSM、OpROM 统一为 UEFI、封装 C 状态设为 `C2`、禁用 `C6` / `PCH DMI ASPM` / `PCIe RP1~8 L1 Substates`；另提供 **`A3V12ZH_DEF`** 原版默认伴随版，兼容无 GOP 老显卡。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **未实机测试提醒 & 核对型号**：本固件 **⚠️ 暂未实机测试**（已完成全部校验和、LZMA 流、点阵字库、`audit-ffs` 与 `capstone` 反汇编审计，尚待实机反馈）。刷前请核对主板型号为 **昂迅 `X99-A3 V1.2`（`$FID = X99A3004` / `NCT5532D`）**。
> 2. **刷写时选 `[1]` 还是 `[2]`？**：
>    - **`[1]` 甜点默认版（`A3V12ZH_8M.bin` / `A3V12ZH.ROM`，现代显卡推荐）**：默认关闭 CSM、开启 Above 4G 与原生 ReBAR，并启用鸡血/C-State/ASPM/L1 调优。
>    - **`[2]` 原版默认版（`A3V12ZH_DEF_8M.bin` / `A3V12ZH_DEF.ROM`，老显卡兼容）**：保留全部魔改功能及中英对照菜单，仅将四重默认存储恢复为原厂默认（开启 CSM、关闭 Above 4G/ReBAR），**专为关闭 CSM 黑屏的老显卡 / 无 GOP 显卡准备**。
> 3. **优先仅刷 8 MB BIOS 区**：解压到纯英文短路径后，右键以管理员身份运行 **`FLASH_WINDOWS_A3V12_BIOS_ONLY.bat`**（自动校验 `8388608` 字节、备份原片并在刷后回读校验，不动 IFD/ME）。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入 BIOS
- **Windows 推荐（仅刷 8 MB BIOS 区）**：解压到纯英文短路径（如 `C:\A3V12\`），右键 **`FLASH_WINDOWS_A3V12_BIOS_ONLY.bat`** → **以管理员身份运行**，按提示选择 `1` 或 `2` 并确认 `Y`。
- **整片 16 MB / DOS 刷写**：Windows 整片刷写可用 `FLASH_WINDOWS_A3V12_FULL.bat`；DOS 启动盘可用 `X_A3V12.bat`（或已备份时用 `X_A3V12_NOBACKUP.bat`）。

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
   - 前 8 MB IFD/ME（`0x000000..0x7FFFFF`）与原厂 [`bak/X99A3004.bin`](bak/X99A3004.bin) 逐字节一致；完整保留 `NCT5532DPeiInit`、`GenericSio`、`SioDxeInit`、板载网卡/声卡驱动与静态 SMBIOS (`DAF4BF89`)。
   - `AMITSE.efi` (`B1DA0ADF`) 顶/底栏 PE 与 `.rsrc` 更新为 `SnowMod-X99BIOS`（重算 PE CheckSum）；开机 Logo (`7BB28B99`) 重渲染为匹配原厂的 `568×151 4bpp` 纯黑底灰度 BMP；注入 `SnowModBrandDxe` (`5A90D301`, `SnowMod-X99A3V12-V10`) 更新 SMBIOS Type 0/1/2 Str 3/11（保留 Type 2 Str 1/2）。
2. **`A134C001` v5 + `PpmInitialize` 三点防覆写**
   - 针对本板 `IntelSetup`（总长 `0x17CB`：`OverClocking Feature=0x161E`、`Core Max OC=0x1640`、`Core Offset/Prefix=0x1644/0x1646`、`CLR Max OC=0x167B`、`CLR Offset/Prefix=0x167F/0x1681`、`CLR Min=0x17A7`、`SA Offset/Prefix=0x1684/0x1686`、`PL1=0x13B5/0x13B7`、`PL2=0x13BB/0x13BC`）注入 `A134C001` v5（`VariableWrite AND CpuCsrAccess` DEPEX）。
   - `PpmInitialize` (`3FFCAE95`) 精确命中并修补 3 处 `1.0x/1.2x` 功耗墙覆写与 `ExitPmAuth` `0x0A0040EC[31]` 锁死。
3. **原生 ReBAR + IFR 解锁与四重默认值**
   - 原厂 `PciBus` (`3C1DE39F`) 已内置原生 ReBAR（ExtCap `0x15 @ 0xD73E`，读取 `Setup[0x47]/[0x48]`），保持零改动。
   - 同步解除 `0x03F0`（含 `GrayOutIf 0x13D5==1`）、`0x007D`、`0x007E`、`0x0381` 限制（`0x0081` 原厂已开放）。
   - 同步 `FV[0] StdDefaults` + `9221315B`（精确跳过 6 字节副 `Setup`）+ `$SPF`（含 `ReBAR` `ndef=2`、`CSM/Storage/Video` `ndef=1` 显式表项，以及 `PCIe RP1~8 L1 Substates`）+ `Setup/Platform` IFR（含反向 `Overclocking Lock = 1` 与 `OpROM = UEFI`）。
4. **精准微码清理**
   - 移除 `0x000306F2 rev 0x3D`，保留 `0x0306F1`、`0x0406F0`、`0x0406F1 rev 0x0B000038`（E5 v4）与 `MPDT`，同步更新 `FIT[2..3]` 并清除 `FIT[4]`。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Angxun-X99-A3-V1.2/
├─ A3V12ZH_8M.bin                       # 甜点版 8MB 纯 BIOS 区（Windows -bios 首选）
├─ A3V12ZH_DEF_8M.bin                   # 原版默认版 8MB 纯 BIOS 区（老显卡兼容）
├─ A3V12ZH.ROM                          # 甜点版 16MB 完整镜像
├─ A3V12ZH_DEF.ROM                      # 原版默认版 16MB 完整镜像
├─ FLASH_WINDOWS_A3V12_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 8MB 校验 + -bios 刷写 + 回读校验
├─ FLASH_WINDOWS_A3V12_FULL.bat         # Windows 备用：16MB 整片刷写
├─ X_A3V12.bat / X_A3V12_NOBACKUP.bat   # DOS 刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat            # Win11 微码旁路开关
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md
└─ bak/
   └─ X99A3004.bin                      # 原厂 16MB 底包（$FID = X99A3004）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`A3V12ZH.ROM`** | `16,777,216` | 甜点版 16MB 完整镜像 | `67ac006d5a6c3d5348a35ba548032bf5` | `43f0a0e101685ce6af90ae9b052a53f1c28daa56065864d405ff267941fc9798` |
| **`A3V12ZH_8M.bin`** | `8,388,608` | 甜点版 8MB 纯 BIOS Region | `b1356e145e3346cc930ddbdacd3664d7` | `eabd07acb79918c1a1f01aea0078be6b278879ba9b22f8b9350fbd1e1e202162` |
| **`A3V12ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（老显卡兼容） | `e5b8df4a2fefb0cd271a9566188ce484` | `bdc7ba8beb403816889be8f00b8a62e3ad76aa9b3a9a85f6cbe03b990896dbbf` |
| **`A3V12ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（老显卡兼容） | `14eecf2789fd5dae4a61523ef5ded50f` | `d2178ee7d73168362d8dd56eb1eadee6489c8188a7ba5bf8a51b36bb6f474f76` |
| [`bak/X99A3004.bin`](bak/X99A3004.bin) | `16,777,216` | 原厂 16MB 底包（`X99A3004`） | `b905e3141015e644b5e69a55966e4e72` | `135693ec1a413adb0b81ef979b67857c40ee8e94eae8e09ff793dcf8541641e0` |

</details>
