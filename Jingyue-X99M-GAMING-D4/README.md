# 精粤 JGINYUE X99M GAMING D4（定制版 BIOS）

> **适用主板**：精粤 JGINYUE X99M GAMING D4（LGA2011-3 DDR4，16MB SPI 芯片，`$FID = X9MPA002`）｜**验证状态**：⚠️ 暂未实机测试  
> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/X99M-GAMING-D4-flash-kit.zip)

基于精粤官网 `X99M GAMING D4` 官方套件 `JGINYUE_X99M.bin`（`$FID = X9MPA002`，SMBIOS `JGINYUE / X99M GAMING D4 / V1.0 / MB-202410092024`，2024-10-09）深度定制，完整保留原厂 IFD/ME、硬件驱动与原厂板卡型号。追求**免外挂工具、开箱即用**：刷入后即可在 BIOS 的中英对照与批注菜单中直接调节 IA/CLR/SA 三路负压与全核鸡血，并原生支持 Resizable BAR。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，全固件 0 缺字。
* **E5 v3 全核鸡血 + IA/CLR/SA 独立降压**：免外挂 EFI 驱动，内置`A134C001` v5 引擎（配合 `PpmInitialize` 3 点安全补丁防止锁死功耗墙与倍频），直接在 BIOS 中调节核心（IA）、缓存（CLR）、非核心（SA）负压（`5–110 mV`，`5 mV` 步进）与功耗墙/倍频，默认 `0 mV` 零风险起步；插 E5 v4 也可直插使用。
* **原厂原生 ReBAR 开箱即用（免工具）**：保留原厂原生 `PciBus` ReBAR 引擎，默认开启 `大于 4G 地址解码` 与 `Resizable BAR 支持` 并关闭 `CSM`，清 CMOS 后直接生效，**不需要再运行 `ReBarState.exe`**。
* **解锁隐藏菜单 + 开箱稳定性优化**：解锁 `超频设置`、`页面策略`、`内存训练`、`XE 倍频限制`（及 `内存时序与电压手动调节`），默认调优 C-State（C2 封装限制、关闭 C3/C6）、关闭 PCIe ASPM/L1 节能与 MemTest 快速开机，降低降压待机冻屏及掉卡风险。
* **配套 Win11 防蓝屏微码开关**：附带微软签名级微码旁路脚本，完美适配 Win11 24H2 / 25H2。

---

## ⚠️ 刷前必看（3 条红线）

> [!CAUTION]
> 1. **核对主板型号与未实测提示**：本固件**仅限 DDR4 内存版精粤 X99M GAMING D4（`$FID = X9MPA002`）**；DDR3 版本请使用 [`Jingyue-X99M-GAMING-D3-ARGB/`](../Jingyue-X99M-GAMING-D3-ARGB/README.md)，切勿混刷！ 本固件 **⚠️ 暂未实机测试**（已完成全部 FV/FFS 校验和、LZMA 流回环、点阵字库、四重默认存储、原厂 IFD/ME 逐字节一致校验及 `audit-ffs` DXE 审计，尚待实机反馈），首次刷写请务必保留备份并建议备好编程器。
> 2. **刷写前先选对版本（脚本会让你二选一）**：
>    * 选 **`[1]` 甜点默认版**（`MGD4ZH_8M.bin`）：显卡支持纯 UEFI/GOP 且系统为 GPT 分区，选这个**开箱即开原生 ReBAR**。
>    * 选 **`[2]` 原版默认版**（`MGD4ZH_DEF_8M.bin`）：**老显卡、矿卡、无 GOP 显卡，或不确定自己显卡/系统支不支持纯 UEFI**，强烈选这个！全部魔改功能都在，只是默认保留原厂 CSM 开启，**保证先安全亮机不黑屏**，进 BIOS 后再按需调整。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（例如 `C:\MGD4\`），优先运行 **`FLASH_WINDOWS_MGD4_BIOS_ONLY.bat`** 仅刷后 8MB，不动原厂 IFD/ME，风险最低且自带回读校验。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入固件

1. 将目录解压到**纯英文短路径**（如 `C:\MGD4\`）。
2. 右键 **`FLASH_WINDOWS_MGD4_BIOS_ONLY.bat`** → **以管理员身份运行**。
3. 按提示输入 **`1`**（甜点版）或 **`2`**（原版默认版），核对主板信息后输入 **`Y`**；脚本会先自动备份原 BIOS 为 `BACKUP_BIOS_PRE_MGD4.BIN`（校验 `8,388,608` 字节），再写入固件（FPT 提示时按 **`Y`**）并自动回读比对校验。
   * 如需整片 16MB 刷写可用 `FLASH_WINDOWS_MGD4_FULL.bat`；DOS 环境可引导进 FreeDOS 运行 `X_MGD4.bat`。

### 第二步：清 CMOS 并按需调节降压

1. 刷完重启后**清一次 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认值再按 **`F4`** 保存重启）。
2. 默认状态下负压为 **`0 mV`** 零风险起步。进入 **`Intel 平台设置 → 超频设置`** 按需调节：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 新手推荐值 | 大白话作用 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；想降温降噪可手动填倍频封顶 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 从 `-50 mV` 起步烤机测试（`5 mV` 步进，范围 `5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 大内存建议别拉太低，避免报 WHEA 报错（`5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / **`[-]`** | 运行前自动探测 `0x80000310`，若零售步进屏蔽则安全跳过 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅降压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压前必看：`偏移符号` 必须选 `[-]`（负号，本固件已预设）！** 切勿改成 `[+]`（引擎会安全跳过正压）；`A134C001` v4 有效降压范围为 `5–110 mV`（`5 mV` 步进）。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Win11 微码安全旁路与验证

1. 进 Windows 后右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`**，按 **`Y`** 启用微软签名微码旁路（**切勿直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win11 24H2/25H2 会进开机修复蓝屏循环）。
2. 本版已内置原生 `PciBus` ReBAR，**无需运行 `ReBarState.exe`**。重启电脑后，在 CPU-Z / HWiNFO / GPU-Z 中即可确认全核鸡血、负压与 `Resizable BAR = Enabled`。

---

## ❓ 常见问题与回退

**Q：刷完开机黑屏或老显卡无画面显示怎么办？**  
A：甜点版默认关闭了 CSM（纯 UEFI）。如果您使用的是不支持 UEFI GOP 的老旧显卡/矿卡，请改刷 **`[2]` 原版默认版（`MGD4ZH_DEF_8M.bin`）**，或临时用带 GOP 的显卡进入 BIOS 开启 `CSM 兼容支持`。

**Q：进系统后 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `大于 4G 地址解码` 与 `Resizable BAR 支持` 是否为启用、`CSM` 是否为禁用（本版无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
* **退回刷机前备份**（最推荐）：在纯英文目录中用管理员终端执行 `fptw64.exe -f BACKUP_BIOS_PRE_MGD4.BIN -bios`。
* **退回原厂 16MB 底包**：将 [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) 复制到当前目录后管理员终端执行 `fptw64.exe -f JGINYUE_X99M.bin`。
* **恢复 Win11 原版微码**：运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可一键还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于精粤官网 `X99M GAMING D4` 官方套件 `JGINYUE_X99M.bin`（`$FID = X9MPA002`，SMBIOS `JGINYUE / X99M GAMING D4 / V1.0 / MB-202410092024`，2024-10-09）深度定制（已完成全部 FV/FFS 校验和、LZMA 流回环、SimSun 16px 零缺字点阵、四重默认存储同步、`audit-ffs` 与原厂 IFD/ME 逐字节一致性校验）：

1. **原厂基底与 `SnowMod-X99BIOS` 品牌印记（IFD / ME / SMBIOS）**
   * `MGD4ZH.ROM` 与 `MGD4ZH_DEF.ROM` 前 8MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) 逐字节一致；
   * `AMITSE.efi` 顶底栏更新为 `SnowMod-X99BIOS`（保留 `%04x` / `%x.%02x.%04x` 格式符并重算 PE CheckSum），保留原厂开机 Splash Logo (`7BB28B99`)；
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) 在 `ReadyToBoot` 更新 Type 0（`SnowMod-MGD4-10` / `12/08/2026`）、Type 1、Type 2 Version（`V1.0 / SnowMod-V10`）与首条 Type 11 OEM 串，**完整保留 Type 2 原厂主板厂商与型号**。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   * 完整汉化 `AMITSE`、`Setup` 与 `Platform` 三大模块，保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行保留 `[Original English Name]` 对照并补充 `[本固件]` 实效说明；
   * 从零构建 **911 字形**（103 半角 + 808 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **`A134C001` v5 全动态鸡血 + IA/CLR/SA 独立负压 + `PpmInitialize` 3 点补丁**
   * 针对本板 `IntelSetup`（总长 **`0x17EC`** 字节：`OverClocking Feature = 0x163F`、`PL1/PL2 = 0x13D6/0x13DD`、`Core Max OC Ratio = 0x1661`、`Core Voltage Offset/Prefix = 0x1665/0x1667`、`CLR Max OC Ratio = 0x169C`、`CLR Voltage Offset/Prefix = 0x16A0/0x16A2`、`Uncore (SA) = 0x16A5/0x16A7`、`CLR Min Ratio = 0x17C8`）注入`A134C001` v5 驱动，支持全动态睿频解锁、PL1/PL2 IFR 读取与 IA / CLR / SA 三路 `[-]` 独立负压（`5–110 mV`，`5 mV` 步进），全部通过 `audit_dxe_driver.py audit-ffs` 审计；
   * 已对 **`PpmInitialize (3FFCAE95)`** 应用 3 点安全补丁并重算 PE OptionalHeader `CheckSum`，防止 `ExitPmAuth` 锁死功耗墙与 PCU CSR。
4. **隐藏超频菜单解锁（原厂已开放内存时序）**
   * 解除 Xeon E5 下 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)` 与 `XE Ratio Limit (0x0381)` 的 `SUPPRESS_IF` 隐藏限制；
   * 本板原厂 `Memory Timings & Voltage Override (0x0081)` 已原生开放，**未插入 15 字节 `EFI_IFR_REF`**，故 `$SPF (FE612B72)` 仅同步默认值而无需指针平移。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，保留 `MPDT`）**
   * 仅移除 Haswell-EP `0x000306F2 rev 0x3D`，紧凑前移保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**，完整保留末尾 `MPDT` 与全部非微码 `FIT` 条目。
6. **原厂原生 `PciBus` Resizable BAR 开箱启用（路径 A）**
   * 本板原厂 `PciBus (3C1DE39F)` 已原生内置 PCIe ExtCap `0x15` 引擎（`cmp word ptr [rsp + 0x34], 0x15`），分别读取 `Above 4G Decoding` 与 `Re-Size BAR Support`；
   * 四重默认存储已同步开启 `Above 4G` + `Re-Size BAR` 并禁用 `CSM`（含显式 `EFI_IFR_DEFAULT 0x5B` 与 `Storage/Video/Other PCI OpROM = UEFI`），清 CMOS 后无需 `ReBarState.exe`。
7. **四重默认存储全同步 + `_DEF` 原版默认伴随版**
   * 同步 NVRAM `StdDefaults`、`9221315B`、`FE612B72 ($SPF)`（含 `ndef > 0` 尾部 `DefaultId=0/1` 条目）与 `Setup/Platform IFR`（含 `CSM/Storage/Video` 显式 `EFI_IFR_DEFAULT 0x5B`）：`Above 4G Decoding = Enabled` (`0x0048=1`)、`Re-Size BAR Support = Enabled` (`0x0049=1`)、`CSM Support = Disabled` (`0x0075=0`)、`Storage/Video/Other PCI OpROM = UEFI` (`0x007B/0x007C/0x007D=1`)、`ACPI Sleep State = Suspend Disabled` (`0x002A=0`)、`OverClocking Feature = Enabled` (`0x163F=1`)、`Overclocking Lock = Disable`（反向逻辑 `RAW=1`，`0x13FD=1`）、`CPU C State = Enable` (`0x0069=1`)、`Package C State limit = C2` (`0x006C=1`)、`CPU C3/C6 = Disable` (`0x006D/0x006E=0`)、`PCH DMI ASPM = Disabled` (`0x01B5=0`)、`PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`)、`MemTest = Disable` (`0x11EF=0`)、`Command Timing = Auto` (`0x1245=0`)、`Bi-directional PROCHOT# = Bidirectional` (`0x13C8=2`)、`IA/CLR/SA Offset Prefix = [-]`；
   * **`MGD4ZH_DEF_8M.bin` / `MGD4ZH_DEF.ROM`**：完整保留全部魔改功能与汉化字库，仅将上述四重默认存储全量恢复为原厂默认设置。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Jingyue-X99M-GAMING-D4/
├─ MGD4ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ MGD4ZH_DEF_8M.bin                   # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ MGD4ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ MGD4ZH_DEF.ROM                      # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_MGD4_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_MGD4_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_MGD4.bat / X_MGD4_NOBACKUP.bat   # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
└─ bak/
   └─ JGINYUE_X99M.bin                 # 原厂 16MB 底包（$FID = X9MPA002）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`MGD4ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `be0284be992a91cdce8b1222c21d78aa` | `eef12ed4e94e66fe79653d5a6160c940763adea10e51161351e3d881da4fa88e` |
| **`MGD4ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `c60df857dee971c6bbf3a88aed13e840` | `116c0b4dbbe780f5e3cbb8d29562243c73183983bf8d6b8f9409c5fac497b828` |
| **`MGD4ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `72f9580d424df23b07e0a7b7b2aeade5` | `aa2e9af3ec12970785bcb859514844bae1af0057f6cf51d08760839018e1bc3f` |
| **`MGD4ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `ccdeb983aa87ce874ef7cd2aff421023` | `1e138a2d3c4c32c896ef932ca59661cdd7a96053a6093c8920efaf104850caf8` |
| [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) | `16,777,216` | 原厂 16MB 底包（`X9MPA002`，2024-10-09） | `01ca6353b7c48c2321721a9677221589` | `c26ee0fc1ef5e3e2bd7a1d072e1ae9636fcbe6fd2f6705abb71d394c44b9d450` |

</details>
