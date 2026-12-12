# 科脑 KOENAO ZX-X99D3 V2.0（`X99D3201` 定制版 BIOS）

> **适用主板**：科脑 KOENAO `ZX-X99D3 V2.0`（`$FID = X99D3201`，2025-10-13 原厂版本，C612 芯片组 / DDR3 四通道 / SIO `NCT6796D`，16 MB SPI Flash）
> **验证状态**：⚠️ 暂未实机测试（已完成完整固件结构、校验和、字库、`$SPF`/NVAR 四重默认值与指令级静态审计，尚待实机上电反馈）
> **快速入口**：[📦 下载一键刷写套件 (Koenao-ZX-X99D3-V2.0-X99D3201-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/Koenao-ZX-X99D3-V2.0-X99D3201-flash-kit.zip) · [📄 原厂 16MB 底包备份](bak/ZX99D3.rom) · [🔗 需求来源 Issue #10](https://github.com/snow930/SnowMod-X99BIOS/issues/10)

基于 [Issue #10](https://github.com/snow930/SnowMod-X99BIOS/issues/10) 用户提供的科脑 `ZX-X99D3 V2.0` 原厂 16 MB 实机备份 [`bak/ZX99D3.rom`](bak/ZX99D3.rom)（`$FID = X99D3201`，2025-10-13）深度定制。**不用手动外挂 EFI 驱动**，刷完即可在全中文界面里直接调核心/缓存/SA 三路降压与全核鸡血，并原生支持 ReBAR 开箱即用。

> [!NOTE]
> 仓库另有一套基于 **2026-09-17 公包（`$FID = JX9D3205`）** 制作的 [`Koenao-ZX-X99D3-V2.0`](../Koenao-ZX-X99D3-V2.0/README.md)。如您的主板原厂 BIOS 为 **2025-10-13（`X99D3201`）**，建议优先刷写本目录针对原机底包定制的 **`XD3201ZH`** 系列固件。

---

## ✨ 刷完能带来什么？

- ⚡ **E5 v3 全核鸡血 + 三路独立降压（v5）**：内置 `A134C001` v5 鸡血引擎并应用 `PpmInitialize` 三点防覆写补丁，支持 **核心（IA）/ 缓存（CLR）/ 系统代理（SA）** 三路独立 `[-]` 负压（`5–110 mV`），并同步 IFR PL1/PL2 与 PCU CSR 功耗墙；同时保留 E5 v4 `0x0406F1 rev 0x0B000036` 微码。
- 🌐 **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；从零构建 `904` 字形 `SimSun 16px` 点阵字库，0 缺字、0 术语黑名单词，并定制 `SnowMod-X99BIOS` 顶底栏与 SMBIOS 品牌印记。
- 🚀 **原厂原生 ReBAR 开箱即用**：保留原厂原生 `PciBus` ReBAR 引擎（`Setup[0x36]` / `Setup[0x37]`）并默认开启，清 CMOS 后自动生效，**无需运行 `ReBarState.exe`**。
- 🔓 **解锁隐藏超频与内存菜单**：解除 `超频设置`（`0x03F0`）、`页面策略`（`0x007D`）、`内存训练`（`0x007E`）与 `XE 倍频限制`（`0x0381`）隐藏限制，并在 `内存设置`（`0x0004`）中插入 **`内存时序与电压手动调节`（`0x0081`）** 入口及 `$SPF` 2,111 处指针同步。
- 🛡️ **开箱甜点调优 + 双版选择**：甜点版默认关闭 CSM、OpROM 统一为 UEFI、封装 C 状态设为 `C2`、禁用 `C3/C6` 与 `PCH DMI ASPM`；另提供 **`XD3201ZH_DEF`** 原版默认伴随版，兼容 **CMP 40HX 等无 GOP 矿卡 / 老显卡**。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **未实机测试提醒 & 核对型号**：本固件 **⚠️ 暂未实机测试**（已完成全部校验和、LZMA 流、点阵字库、四重默认存储与 `audit-ffs` 静态审计，尚待实机反馈）。刷前请核对主板型号为 **科脑 `ZX-X99D3 V2.0`（`$FID = X99D3201` / `NCT6796D`）**。
> 2. **刷写时选 `[1]` 还是 `[2]`？**：
>    - **`[1]` 甜点默认版（`XD3201ZH_8M.bin` / `XD3201ZH.ROM`，现代 UEFI 显卡推荐）**：默认关闭 CSM、开启 Above 4G 与原生 ReBAR，并启用鸡血/C-State/ASPM 调优。
>    - **`[2]` 原版默认版（`XD3201ZH_DEF_8M.bin` / `XD3201ZH_DEF.ROM`，老显卡 / 矿卡混插兼容）**：保留全部魔改功能及中英对照菜单，仅将四重默认存储恢复为原厂默认（开启 CSM、关闭 Above 4G/ReBAR），**专为关闭 CSM 黑屏的老显卡 / 无 GOP 显卡 / CMP 矿卡首槽亮机准备**。
>    - 💡 **双卡混插提示**（如 `R5 240 + CMP 40HX`）：使用甜点版关 CSM 时请将带 UEFI GOP 的亮机卡插在第一条主 PCIe x16 槽，40HX 插副槽；40HX 因 VBIOS 本身不支持 ReBAR，GPU-Z 提示不支持属正常现象，且 40HX 魔改解锁驱动的代码 43 问题属显卡端驱动补丁限制。
> 3. **优先仅刷 8 MB BIOS 区**：解压到纯英文短路径后，右键以管理员身份运行 **`FLASH_WINDOWS_XD3201_BIOS_ONLY.bat`**（自动校验 `8388608` 字节、备份原片并在刷后回读校验，不动 IFD/ME）。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入 BIOS
- **Windows 推荐（仅刷 8 MB BIOS 区）**：解压到纯英文短路径（如 `C:\XD3201\`），右键 **`FLASH_WINDOWS_XD3201_BIOS_ONLY.bat`** → **以管理员身份运行**，按提示选择 `1` 或 `2` 并确认 `Y`。
- **整片 16 MB / DOS 刷写**：Windows 整片刷写可用 `FLASH_WINDOWS_XD3201_FULL.bat`；DOS 启动盘可用 `X_XD3201.bat`（或已备份时用 `X_XD3201_NOBACKUP.bat`）。

### 第二步：清 CMOS 与新手调压推荐
1. 刷完重启请**断电清 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认 + **`F4`** 保存重启）。
2. 默认负压为 `0 mV` 零风险起步；如需降压降温，进入 **`Intel 平台设置 → 超频设置`**：

| 设置项（`Intel 平台设置 → 超频设置`） | 怎么填（新手推荐） | 大白话说明 |
|---|---|---|
| `超频功能总开关` | `启用`（已默认开启） | 鸡血与调压总开关 |
| `核心最大超频倍频` | `0`（自动满血）或按需限频 | `0` 自动解锁全核最高睿频 |
| `核心电压偏移` / `偏移符号` | `40` ~ `60` / **`[-]`** | 支持 `5–110 mV` 负压，建议从 `-40 mV` 起步烤机 |
| `环形总线电压偏移` / `偏移符号` | `30` ~ `45` / **`[-]`** | 缓存降压保守一些以防 WHEA 报错（`5–110 mV`） |
| `Uncore (SA) 电压偏移` / `偏移符号` | `0` 或 `20` ~ `30` / **`[-]`** | 系统代理独立负压，DDR3 四通道建议保守或留 `0` |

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

1. **原厂硬件基座 & SnowMod 品牌印记**
   - 前 8 MB IFD/ME（`0x000000..0x7FFFFF`）与原厂 [`bak/ZX99D3.rom`](bak/ZX99D3.rom) 逐字节一致；完整保留 `NCT6796DPeiInit`、`GenericSio`、`SioDxeInit`、板载网卡/声卡驱动与静态 SMBIOS (`DAF4BF89`)。
   - `AMITSE.efi` (`B1DA0ADF`) 顶/底栏 PE 与 `.rsrc` 更新为 `SnowMod-X99BIOS`（重算 PE CheckSum）；注入 `SnowModBrandDxe` (`5A90D301`, `SnowMod-XD3201-V11`) 更新 SMBIOS Type 0/1/2 Str 3/11（保留 Type 2 Str 1/2）。
2. **`A134C001` v5 + `PpmInitialize` 三点防覆写**
   - 针对本板 `IntelSetup`（总长 `0x17CA`：`OverClocking Feature=0x161E`、`Core Max OC=0x1640`、`Core Offset/Prefix=0x1644/0x1646`、`CLR Max OC=0x167B`、`CLR Offset/Prefix=0x167F/0x1681`、`CLR Min=0x17A6`、`SA Offset/Prefix=0x1684/0x1686`、`PL1=0x13B5/0x13B7`、`PL2=0x13BB/0x13BC`）注入 `A134C001` v5（`VariableWrite AND CpuCsrAccess` DEPEX）。
   - `PpmInitialize` (`3FFCAE95`) 精确命中并修补 3 处 `1.0x/1.2x` 功耗墙覆写与 `ExitPmAuth` `0x0A0040EC[31]` 锁死。
3. **原生 ReBAR + IFR 解锁与 `$SPF` 偏移平移 + 四重默认值**
   - 原厂 `PciBus` (`3C1DE39F`) 已内置原生 ReBAR（读取 `Setup[0x36]/[0x37]`），保持零改动。
   - 解锁 `0x03F0`、`0x007D`、`0x007E`、`0x0381`，并在 `Form 0x0004` 插入 15 字节 `EFI_IFR_REF` 打开 **`0x0081`（内存时序与电压手动调节）**，同步将 `$SPF` (`FE612B72`) 中 2,111 个 Platform IFR 指针与长度表 (`0x7D23C..0x7D264`) 平移 `+15` 字节。
   - 同步 `FV[0]` + `FV[1]` `StdDefaults`（主/备双 NVRAM 镜像）及 `FV[1]` 活跃 `Setup`/`IntelSetup` 链表尾节点（确保刷后首次不清空 CMOS 开机即生效）+ `9221315B`（跳过 6 字节副 `Setup`）+ `$SPF`（含 `ReBAR` `ndef=2`、`CSM/Storage/Video` `ndef=1` 显式表项）+ `Setup/Platform` IFR（含显式 `0x5B` `EFI_IFR_DEFAULT`、反向 `Overclocking Lock = 1` 与 `OpROM = UEFI`）。
4. **精准微码清理**
   - 移除 `0x000306F2 rev 0x43`，保留 `0x0406F0`、`0x0406F1 rev 0x0B000036`（E5 v4）、`0x0306F0`、`0x0306F1` 与 `MPDT` (`0xEDF7F0`)，清除 `FIT[5]`。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Koenao-ZX-X99D3-V2.0-X99D3201/
├─ XD3201ZH_8M.bin                      # 甜点版 8MB 纯 BIOS 区（Windows -bios 首选）
├─ XD3201ZH_DEF_8M.bin                  # 原版默认版 8MB 纯 BIOS 区（老显卡/矿卡兼容）
├─ XD3201ZH.ROM                         # 甜点版 16MB 完整镜像
├─ XD3201ZH_DEF.ROM                     # 原版默认版 16MB 完整镜像
├─ FLASH_WINDOWS_XD3201_BIOS_ONLY.bat   # Windows 首选：提权 + 备份 + 8MB 校验 + -bios 刷写 + 回读校验
├─ FLASH_WINDOWS_XD3201_FULL.bat        # Windows 备用：16MB 整片刷写
├─ X_XD3201.bat / X_XD3201_NOBACKUP.bat # DOS 刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat            # Win11 微码旁路开关
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md
└─ bak/
   └─ ZX99D3.rom                        # 原厂 16MB 备份底包（$FID = X99D3201，2025-10-13）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`XD3201ZH.ROM`** | `16,777,216` | 甜点版 16MB 完整镜像 | `3b3a7019d04a8b3ab378a36405b5d5b6` | `78fe7fcd15fccce0eaddd05e349dc2108f088b06c9d34f4dbf4aefdeb1af4a23` |
| **`XD3201ZH_8M.bin`** | `8,388,608` | 甜点版 8MB 纯 BIOS Region | `ff51b464fdc75f6975614be6f8af4304` | `4e13ec016134be7593bb5c1ccc87d6f12becf24cc0bd52154971e346cd76f0ce` |
| **`XD3201ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（老显卡兼容） | `1cb5b21ff3361ca935a65a0b4593409f` | `adefe28571e79f9970780c29f4c575f5dbbcdce6fc418fa51dc409eb945c3e95` |
| **`XD3201ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（老显卡兼容） | `3326ba91edcfaad46c6bb45bcc254395` | `b857da55148b4d218e40722df806cf383ddf709e25b390305cc683dd6b851bf8` |
| [`bak/ZX99D3.rom`](bak/ZX99D3.rom) | `16,777,216` | 原厂 16MB 备份底包（`X99D3201`） | `3dc2fa7ca9cfd6b0e32feab217650893` | `d4f53b634dd4f627cd298f3c7f5d5e537d713907e671323496d054eae4218d85` |

</details>
