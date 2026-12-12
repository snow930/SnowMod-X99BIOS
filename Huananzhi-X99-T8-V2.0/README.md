# 华南金牌 X99-T8 GAMING V2.0（初版老款）（定制版 BIOS）

> **适用主板**：华南金牌 X99-T8 GAMING V2.0（初版老款）（LGA2011-3 DDR3，16MB SPI 芯片，`$FID = G3X99916`）｜**验证状态**：⚠️ 暂未实机测试  
> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/X99-T8-V2.0-flash-kit.zip)

基于华南金牌官网 `X99-T8` 官方包 `X99-T8V2.022-10-29.rar` 内 `99T8V20.bin`（`$FID = G3X99916`，SMBIOS `HUANANZHI / X99-T8 GAMING / V2.0 / HNZ-202210292022`，2022-10-29）深度定制，完整保留原厂 IFD/ME、硬件驱动与原厂板卡型号。追求**免外挂工具、开箱即用**：刷入后即可在 BIOS 的中英对照与批注菜单中直接调节 IA/CLR/SA 三路负压与全核鸡血，并原生支持 Resizable BAR。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，全固件 0 缺字。
* **E5 v3 全核鸡血 + IA/CLR/SA 独立降压**：免外挂 EFI 驱动，内置`A134C001` v5 引擎（配合 `PpmInitialize` 3 点安全补丁防止锁死功耗墙与倍频），直接在 BIOS 中调节核心（IA）、缓存（CLR）、非核心（SA）负压（`5–110 mV`，`5 mV` 步进）与功耗墙/倍频，默认 `0 mV` 零风险起步；插 E5 v4 也可直插使用。
* **自带原生 ReBAR（单开关联动，免工具）**：集成同源 `G3X99916`（`Huananzhi-X99-F8-V5.0`，`Setup=0x53`、`Above 4G = Setup[0x1E]`），绑定至 **`大于 4G 地址解码`**，清 CMOS 后开箱生效，**不需要运行 `ReBarState.exe`**（BIOS 菜单里没有独立 ReBAR 选项属正常设计）。
* **解锁隐藏菜单 + 开箱稳定性优化**：解锁 `超频设置`、`页面策略`、`内存训练`、`XE 倍频限制`（及 `内存时序与电压手动调节`），默认调优 C-State（C2 封装限制、关闭 C3/C6）、关闭 PCIe ASPM/L1 节能与 MemTest 快速开机，降低降压待机冻屏及掉卡风险。
* **配套 Win11 防蓝屏微码开关**：附带微软签名级微码旁路脚本，完美适配 Win11 24H2 / 25H2。

---

## ⚠️ 刷前必看（3 条红线）

> [!CAUTION]
> 1. **核对主板型号与未实测提示**：本固件**仅限老款 X99-T8 GAMING V2.0（`$FID = G3X99916`）**；后期 **V6.0（`$FID = X99T8...`）** 请使用 [`Huananzhi-X99-T8-V6.0/`](../Huananzhi-X99-T8-V6.0/README.md)，**严禁混刷！** 本固件 **⚠️ 暂未实机测试**（已完成全部 FV/FFS 校验和、LZMA 流回环、点阵字库、四重默认存储、原厂 IFD/ME 逐字节一致校验及 `audit-ffs` DXE 审计，尚待实机反馈），首次刷写请务必保留备份并建议备好编程器。
> 2. **刷写前先选对版本（脚本会让你二选一）**：
>    * 选 **`[1]` 甜点默认版**（`T8V20ZH_8M.bin`）：显卡支持纯 UEFI/GOP 且系统为 GPT 分区，选这个**开箱即开原生 ReBAR**。
>    * 选 **`[2]` 原版默认版**（`T8V20ZH_DEF_8M.bin`）：**老显卡、矿卡、无 GOP 显卡，或不确定自己显卡/系统支不支持纯 UEFI**，强烈选这个！全部魔改功能都在，只是默认保留原厂 CSM 开启，**保证先安全亮机不黑屏**，进 BIOS 后再按需调整。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（例如 `C:\T8V20\`），优先运行 **`FLASH_WINDOWS_T8V20_BIOS_ONLY.bat`** 仅刷后 8MB，不动原厂 IFD/ME，风险最低且自带回读校验。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入固件

1. 将目录解压到**纯英文短路径**（如 `C:\T8V20\`）。
2. 右键 **`FLASH_WINDOWS_T8V20_BIOS_ONLY.bat`** → **以管理员身份运行**。
3. 按提示输入 **`1`**（甜点版）或 **`2`**（原版默认版），核对主板信息后输入 **`Y`**；脚本会先自动备份原 BIOS 为 `BACKUP_BIOS_PRE_T8V20.BIN`（校验 `8,388,608` 字节），再写入固件（FPT 提示时按 **`Y`**）并自动回读比对校验。
   * 如需整片 16MB 刷写可用 `FLASH_WINDOWS_T8V20_FULL.bat`；DOS 环境可引导进 FreeDOS 运行 `X_T8V20.bat`。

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
A：甜点版默认关闭了 CSM（纯 UEFI）。如果您使用的是不支持 UEFI GOP 的老旧显卡/矿卡，请改刷 **`[2]` 原版默认版（`T8V20ZH_DEF_8M.bin`）**，或临时用带 GOP 的显卡进入 BIOS 开启 `CSM 兼容支持`。

**Q：为什么 BIOS 菜单里“大于 4G 地址解码”下面没有单独的 `Re-Size BAR` 选项？**  
A：这是**正常设计**，不是漏加！本板原厂菜单结构中没有预留独立的 ReBAR 控件。本固件已将原生 ReBAR 直接绑定到 **`大于 4G 地址解码`**（默认已开启，右侧帮助栏也有说明）：保持启用即自动开启 ReBAR；如需关闭 ReBAR，将 `大于 4G 地址解码` 设为 `禁用` 即可。

**Q：进系统后 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `大于 4G 地址解码` 是否为启用、`CSM` 是否为禁用（本版无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
* **退回刷机前备份**（最推荐）：在纯英文目录中用管理员终端执行 `fptw64.exe -f BACKUP_BIOS_PRE_T8V20.BIN -bios`。
* **退回原厂 16MB 底包**：将 [`bak/99T8V20.bin`](bak/99T8V20.bin) 复制到当前目录后管理员终端执行 `fptw64.exe -f 99T8V20.bin`。
* **恢复 Win11 原版微码**：运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可一键还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于华南金牌官网 `X99-T8` 官方包 `X99-T8V2.022-10-29.rar` 内 `99T8V20.bin`（`$FID = G3X99916`，SMBIOS `HUANANZHI / X99-T8 GAMING / V2.0 / HNZ-202210292022`，2022-10-29）深度定制（已完成全部 FV/FFS 校验和、LZMA 流回环、SimSun 16px 零缺字点阵、四重默认存储同步、`audit-ffs` 与原厂 IFD/ME 逐字节一致性校验）：

1. **原厂基底与 `SnowMod-X99BIOS` 品牌印记（IFD / ME / SMBIOS）**
   * `T8V20ZH.ROM` 与 `T8V20ZH_DEF.ROM` 前 8MB（`0x00000000–0x007FFFFF`，IFD + Intel ME）与 [`bak/99T8V20.bin`](bak/99T8V20.bin) 逐字节一致；
   * `AMITSE.efi` 顶底栏更新为 `SnowMod-X99BIOS`（保留 `%04x` / `%x.%02x.%04x` 格式符并重算 PE CheckSum），保留原厂开机 Splash Logo (`7BB28B99`)；
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) 在 `ReadyToBoot` 更新 Type 0（`SnowMod-T8V2010` / `12/08/2026`）、Type 1、Type 2 Version（`V2.0 / SnowMod-V10`）与首条 Type 11 OEM 串，**完整保留 Type 2 原厂主板厂商与型号**。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   * 完整汉化 `AMITSE`、`Setup` 与 `Platform` 三大模块，保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行保留 `[Original English Name]` 对照并补充 `[本固件]` 实效说明；
   * 从零构建 **921 字形**（103 半角 + 818 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **`A134C001` v5 全动态鸡血 + IA/CLR/SA 独立负压 + `PpmInitialize` 3 点补丁**
   * 针对本板 `IntelSetup`（总长 **`0x17CB`** 字节：`OverClocking Feature = 0x161E`、`PL1/PL2 = 0x13B5/0x13BC`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset/Prefix = 0x1644/0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset/Prefix = 0x167F/0x1681`、`Uncore (SA) = 0x1684/0x1686`、`CLR Min Ratio = 0x17A7`）注入`A134C001` v5 驱动，支持全动态睿频解锁、PL1/PL2 IFR 读取与 IA / CLR / SA 三路 `[-]` 独立负压（`5–110 mV`，`5 mV` 步进），全部通过 `audit_dxe_driver.py audit-ffs` 审计；
   * 已对 **`PpmInitialize (3FFCAE95)`** 应用 3 点安全补丁并重算 PE OptionalHeader `CheckSum`，防止 `ExitPmAuth` 锁死功耗墙与 PCU CSR。
4. **隐藏超频菜单解锁（原厂已开放内存时序）**
   * 解除 Xeon E5 下 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)` 与 `XE Ratio Limit (0x0381)` 的 `SUPPRESS_IF` 隐藏限制；
   * 本板原厂 `Memory Timings & Voltage Override (0x0081)` 已原生开放，**未插入 15 字节 `EFI_IFR_REF`**，故 `$SPF (FE612B72)` 仅同步默认值而无需指针平移。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，保留 `MPDT`）**
   * 仅移除 Haswell-EP `0x000306F2 rev 0x3D`，紧凑前移保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**，完整保留末尾 `MPDT` 与全部非微码 `FIT` 条目。
6. **原生 `PciBus` Resizable BAR 引擎（路径 B：与`大于 4G 地址解码`联动）**
   * 本板原厂 `PciBus (3C1DE39F)` 不含 PCIe ExtCap `0x15` 分支；已集成同源 `G3X99916`（`Huananzhi-X99-F8-V5.0`，`Setup=0x53`、`Above 4G = Setup[0x1E]`）并经 `capstone` 反汇编验证策略读取偏移；
   * 清 CMOS 后开箱默认开启 `Above 4G` 并禁用 `CSM`，进系统即可开启原生 ReBAR，无需运行 `ReBarState.exe`。
7. **四重默认存储全同步 + `_DEF` 原版默认伴随版**
   * 同步 NVRAM `StdDefaults`、`9221315B`、`FE612B72 ($SPF)`（含 `ndef > 0` 尾部 `DefaultId=0/1` 条目）与 `Setup/Platform IFR`（含 `CSM/Storage/Video` 显式 `EFI_IFR_DEFAULT 0x5B`）：`Above 4G Decoding = Enabled`（`0x001E=1`，联动开启原生 ReBAR）、`CSM Support = Disabled` (`0x004A=0`)、`Storage/Video/Other PCI OpROM = UEFI` (`0x0050/0x0051/0x0052=1`)、`ACPI Sleep State = Suspend Disabled` (`0x000A=0`)、`OverClocking Feature = Enabled` (`0x161E=1`)、`Overclocking Lock = Disable`（反向逻辑 `RAW=1`，`0x13DC=1`）、`CPU C State = Enable` (`0x0069=1`)、`Package C State limit = C2` (`0x006C=1`)、`CPU C3/C6 = Disable` (`0x006D/0x006E=0`)、`PCH DMI ASPM = Disabled` (`0x01B5=0`)、`PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`)、`MemTest = Disable` (`0x11EF=0`)、`Command Timing = Auto` (`0x1245=0`)、`Bi-directional PROCHOT# = Bidirectional` (`0x13A7=2`)、`IA/CLR/SA Offset Prefix = [-]`；
   * **`T8V20ZH_DEF_8M.bin` / `T8V20ZH_DEF.ROM`**：完整保留全部魔改功能与汉化字库，仅将上述四重默认存储全量恢复为原厂默认设置。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Huananzhi-X99-T8-V2.0/
├─ T8V20ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ T8V20ZH_DEF_8M.bin                   # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ T8V20ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ T8V20ZH_DEF.ROM                      # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_T8V20_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_T8V20_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_T8V20.bat / X_T8V20_NOBACKUP.bat   # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
└─ bak/
   └─ 99T8V20.bin                 # 原厂 16MB 底包（$FID = G3X99916）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`T8V20ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `c91d29cf2890d604c2a72443da78d563` | `906342bad00e8b6ca947fe05894ac3a52acbc451ae0338a26b33249ee60fabd6` |
| **`T8V20ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `563f80d97c35b0704f52aef1d09abd0f` | `49c7e7f1313a3d0ecc8641383b44bc14d03128731a4df08a0cd50c926b631f21` |
| **`T8V20ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `f0672ff53622a5de3e3585b8e1122113` | `66a1bd76a526603dee51c12d7f78c5cde7ad91788b3e5bf729c284c6ecde15aa` |
| **`T8V20ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `125db48061540afda8e52897761b2035` | `92716056a277c3b10043c435ab9a7116e56d9c310811ebb4fe1e5066654de6a3` |
| [`bak/99T8V20.bin`](bak/99T8V20.bin) | `16,777,216` | 原厂 16MB 底包（`G3X99916`，2022-10-29） | `e7da87f3e6b5e0ec13e3a4ab79463ec8` | `e370d4da0ca59751286ae1ceb8af6076ad2d7ca171af326eed2c362ddb23aaa7` |

</details>
