# 科脑 / PlexHD X99-EV3（定制版 BIOS）

> **适用主板**：科脑 / PlexHD / Atermiter `ZX-99EV3 V1.51`（`$FID: A9EV3403`，16 MB SPI Flash；经核对与早期 `V1.31 (KLX99109)` 硬件基座一致）
> **验证状态**：⚠️ 暂未实机测试（已完成完整固件结构、校验和、字库、`$SPF`/NVAR 默认值与指令级重定位静态校验，尚待实机上电反馈）
> **快速入口**：[📦 下载整合刷写包（Release Zip）](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/X99-EV3-flash-kit.zip) · [📄 官方原厂底包备份](bak/ZX-99EV3_V1.51.rom)

本定制版 BIOS 基于 e5450.com 收录的 **`ZX-99EV3 V1.51`（`$FID: A9EV3403`, Build `03/31/2023`）** 原厂 16 MB 底包 [`bak/ZX-99EV3_V1.51.rom`](bak/ZX-99EV3_V1.51.rom) 深度定制，提供**中英对照与批注菜单、E5 v3 动态全核睿频与核/环/SA 三路独立降压（`A134C001` v5）、移植原生 Resizable BAR 以及隐藏超频与内存时序菜单全解锁**，同时完整保留原厂 IFD/ME、温控与网卡/声卡驱动。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；嵌入 `SimSun 16px` 点阵字库，零缺失字形。
- **E5 v3 动态全核鸡血 + 核/环/SA 三路独立降压**：注入 `A134C001` v5 DXE 驱动（保留原厂未改动的 `PpmInitialize`），自动解锁全核最高睿频并同步 IFR PL1/PL2 与 PCU CSR 功耗墙（默认 `PL1=220W / PL2=250W`），可在 BIOS 中直接设置 Core / Ring / SA 降压（`5–110 mV`）与倍频。
- **开箱支持原生 Resizable BAR（无需 `ReBarState.exe`）**：已移植实机验证的原生 ReBAR `PciBus` 驱动并与 `大于 4G 地址解码` 单开关联动，甜点版默认已开启纯 UEFI 与 ReBAR。
- **隐藏超频与 `0x0081` 内存时序全解锁**：开放超频设置、页面策略、内存训练、XE 倍频限制等隐藏子菜单，并新增直达 `Memory Timings & Voltage Override` 调节内存命令率与主副时序。
- **精准微码清理 & 稳定性调优**：移除 `0x000306F2` 微码同时保留 `MPDT` 及 E5 v4 支持，预设 C2 封装限制、关闭 ASPM / L1 Substates，兼顾鸡血降压高负载稳定性。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与硬件版本**：请务必确认主板为 **科脑 / PlexHD / Atermiter `ZX-99EV3`（`V1.51` / `A9EV3403` 基座，16 MB SPI Flash）**。本固件目前 **⚠️ 暂未实机测试**，刷写前务必保证供电稳定、勿在高负载下操作，并建议保留备份或编程器以防万一。
> 2. **按显卡新旧选择 `[1]` 甜点默认版或 `[2]` 原版默认版（`_DEF`）**：运行刷写脚本时需交互选择版本——**现代支持 UEFI GOP 的显卡请选 `[1]` 甜点默认版**（默认关闭 CSM、开启 Above 4G/ReBAR 与鸡血/C-State/ASPM 调优）；**老显卡 / 无 GOP 亮机卡请选 `[2]` 原版默认版（`EV3ZH_DEF_8M.bin` / `EV3ZH_DEF.ROM`）**，它会恢复默认开启 CSM、关闭 Above 4G/ReBAR 以防黑屏，同时完整保留中英对照与批注界面、鸡血调压、微码精简、原生 ReBAR 与菜单解锁等全部魔改功能。
> 3. **优先使用仅刷 8 MB BIOS 区脚本**：Windows 下强烈推荐优先运行 **`FLASH_WINDOWS_EV3_BIOS_ONLY.bat`**，仅覆盖 8 MB BIOS 区域，完全不动主板原厂 IFD 与 Intel ME 分区，安全性最高。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将整个 `Koenao-X99-EV3` 文件夹解压到**纯英文短路径**（例如 `D:\Koenao-X99-EV3`），右键 **`FLASH_WINDOWS_EV3_BIOS_ONLY.bat`** → **以管理员身份运行**。按提示选择 `[1]` 或 `[2]` 后，脚本会自动备份当前 8 MB BIOS 区为 **`BACKUP_BIOS_PRE_EV3.BIN`**，写入固件（当 FPT 询问是否继续时按 **`Y`**）。
- **其他刷写方式**：如需写入 16 MB 完整镜像，可运行 **`FLASH_WINDOWS_EV3_FULL.bat`**（备份 `BACKUP_PRE_EV3.BIN` 并刷入 `EV3ZH.ROM`）；DOS 下可将文件复制到 FAT32 DOS 启动 U 盘，引导后执行 `X_EV3.bat`（或已自行备份时使用 `X_EV3_NOBACKUP.bat`）。

### 第二步：清 CMOS 并按需调节降压 / 倍频
1. 刷写完成后关机断电清 CMOS（或进 BIOS 按 **`F3`** 加载优化默认值 + **`F4`** 保存退出）。
2. 此时超频总开关、原生 ReBAR（随 `大于 4G 地址解码` 开启）、纯 UEFI、C2 封装限制均已默认生效，且**默认负压为 `0 mV`** 零风险起步。
3. 如需调整降压或倍频，进入 **`Intel 平台设置 → 超频设置`** 参考下表微调：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 通俗说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 开启 E5 v3 动态全核鸡血与核/环调压 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | 解锁全核最高睿频；长时满载需降温可手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / `[-]` | 支持 `5–110 mV`（`5 mV` 步进），建议从 `-50 mV` 起步测试 |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下适当降 1~2 档有助于稳定 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 支持 `5–110 mV`（`5 mV` 步进），避免缓存降压过深报错 |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 支持 `5–110 mV`（`5 mV` 步进），运行前自动探测 `0x80000310` |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调整电压偏移时，下方`偏移符号`必须选择 `[-]`（负压降压）！填写 `[+]` 无效。**

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Windows 11 微码安全旁路
- Windows 11/10 用户如因系统自带 `mcupdate_GenuineIntel.dll` 自动加载 `306F2` 微码导致鸡血失效，请右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`Y`** 启用安全旁路（再次运行可查看状态或按 `R` 无损还原，**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
- 本版采用原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，进系统用 GPU-Z 查看 `Resizable BAR` 显示 `Enabled` 即可。

---

## ❓ 常见问题与回退

- **Q：刷完开机黑屏、进不去系统或老显卡不显示怎么办？**
  - 甜点默认版默认关闭 `CSM` 并开启 `Above 4G Decoding`，部分老显卡或无 UEFI GOP 的亮机卡无法在纯 UEFI 模式下亮屏。
  - 可先清 CMOS 或借支持 UEFI 的显卡进 BIOS 开启 `CSM 兼容支持`；或者重刷时直接选择 **`[2]` 原版默认版（`EV3ZH_DEF_8M.bin` / `EV3ZH_DEF.ROM`）**。
- **Q：为什么 BIOS 里“大于 4G 地址解码”下面没有单独的 `Re-Size BAR` 选项？GPU-Z 显示 `Disabled` 怎么办？**
  - **这是正常现象，并非漏加 ReBAR**：`ZX-99EV3 V1.51` 原厂菜单与 `$SPF` 中未预留独立的 `Re-Size BAR Support` 控件，因此在 `高级 → PCI 子系统设置` 中 **`大于 4G 地址解码` 下方直接就是 `SR-IOV 虚拟化支持`**。
  - 本固件已将原生 `Re-Size BAR` 直接绑定至 **`大于 4G 地址解码`（`Setup[0x17]`）单开关联动**（无需 `ReBarState.exe`）。只要确认 **`大于 4G 地址解码` = `启用`** 且 **`CSM 兼容支持` = `禁用`**，进系统用 GPU-Z 即可看到 `Resizable BAR: Enabled`；若个别老设备需要关闭 ReBAR，只需将 `大于 4G 地址解码` 改为 `禁用` 即可。
- **Q：怎么回退到刷机前或官方原厂底包？**
  - **回退到刷机前备份**：以管理员身份在当前目录执行 `fptw64.exe -f BACKUP_BIOS_PRE_EV3.BIN -bios` 即可还原 8 MB BIOS 区（若此前使用 `FULL` 脚本则备份为 `BACKUP_PRE_EV3.BIN`）。
  - **回退到官方原厂底包**：将 [`bak/ZX-99EV3_V1.51.rom`](bak/ZX-99EV3_V1.51.rom) 复制到同级目录并执行 `fptw64.exe -f ZX-99EV3_V1.51.rom`（或配合 CH341A / XGecu 等编程器写入）。
  - **恢复 Windows 原版 Intel 微码**：再次以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 并按 **`R`** 即可无损还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂硬件基座完整保留（含 `V1.31` / `V1.51` 对比说明）**
   - 经核对早期 `V1.31 (KLX99109)` 与最新 `V1.51 (A9EV3403)` 的 IFD 分区、Intel ME (`11.0.9.1`)、`NCT5532D` Super I/O、声卡 `Azalia` 与 `IntelSetup (0x17CA)` 硬件基座一致，且 `V1.51` 新增了 Realtek UEFI UNDI 驱动（`8D59EBC8`）并更新了固件结构，故统一基于最新 `V1.51` 原厂底包 [`bak/ZX-99EV3_V1.51.rom`](bak/ZX-99EV3_V1.51.rom) 定制。
   - 完整保留原厂 `0x000000..0x7FFFFF`（IFD + Intel ME）、`FV_NVRAM` 边界结构、板载 SMBIOS/DMI (`DAF4BF89`)、开机 Logo (`Logo.bmp`)、`NCT5532D` SmartFan 温控、Realtek UEFI UNDI (`8D59EBC8`) 及原厂声卡/USB/NVMe 驱动；仅重打包 `FV_MAIN` (`0x890000..0xD90000`)、清理 `0x306F2` 微码 (`FV_BB` + `FIT`) 并同步更新默认存储。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE` (`B1DA0ADF`, 152 条)、`Setup` (`899407D7`, 左栏 471 条 / 帮助 111 条) 与 `Platform` (`ABBCE13D`, 左栏 4,080 条 / 帮助 862 条)，保留 `[Original English Name]` 英文原名对照与 `[本固件]` 实效说明。
   - 在 `AMITSE` 中从零构建嵌入 **SimSun 16px 1bpp `SimpleFontPkg`**（`narrow=103`, `wide=796`，共 `899` 个字形），经独立校验覆盖全固件全部字符，**0 缺失字形**、**0 机翻黑名单词**。
3. **动态全核睿频解锁（`A134C001` v5 E5 v3 鸡血 DXE 驱动）**
   - 针对本板 `Platform` `IntelSetup` 变量结构（总长 **`0x17CA`** 字节，对应 `OverClocking Feature @0x161E`、`PL1/PL2 @0x13B5/0x13BC`、`Core Max OC Ratio @0x1640`、`Core Voltage Offset @0x1644`/`Prefix @0x1646`、`CLR Max OC Ratio @0x167B`、`CLR Voltage Offset @0x167F`/`Prefix @0x1681`、`SA Voltage Offset @0x1684`/`Prefix @0x1686`、`CLR Min Ratio @0x17A6`）注入精确匹配的 `A134C001-0001-4C34-9A00-000000000001` v5 DXE 驱动（保留原厂未改动的 `PpmInitialize`）。
   - 当识别到 `0x306F2`（Haswell-EP E5 v3）且 `MSR 0x8B == 0`、开启 `超频功能总开关` 时，自动解锁单核最高全核睿频，同步 IFR PL1/PL2（`0`/未启用回退 `205W / 230W`）至 `MSR 0x610` 与 PCU CSR `0x0A0040E8/EC`，并动态下发 IA / CLR / SA 三路独立负压（`5–110 mV`，`5 mV` 步进，Domain 3 先以 `0x80000310` 探测，默认 `0 mV` 零风险起步）。
4. **精准微码清理与兼容性保留**
   - 从 `FV_BB` 微码区 (`0xEC0360..0xEC8B60`) 与 `FIT[5]` (`0xD90050`) 移除 Haswell-EP `0x000306F2 rev 0x43` 微码，**完整保留末尾 `MPDT` 结构** (`0xEC8B60`) 及 `0x000406F1 rev 0x0B000036`（Broadwell-EP E5 v4）、`0x000406F0`、`0x000306F0`、`0x000306F1` 微码。
5. **移植原生 Resizable BAR `PciBus` 引擎（与`大于 4G 地址解码`单开关联动，免 `ReBarState.exe`）**
   - 从本仓库实机验证的 [`Huananzhi-X99-TF-V3.0-ReBAR-Native/`](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) 移植官方原生 ReBAR `PciBus` (`3C1DE39F`) 模块并完成针对本板 `Setup (0x4F)` / `IntelSetup (0x17CA)` 结构的二进制偏移重定位；
   - 将 `Re-Size BAR Support` 直接绑定至 **`大于 4G 地址解码`（`Setup[0x17]`）**，默认启用 `Above 4G Decoding` 并默认禁用 `CSM Support`，开机即自动激活原生 Resizable BAR。
6. **隐藏超频与内存时序菜单全部解锁**
   - 解锁 `OverClocking Feature`（超频设置）、`Page Policy`（页面策略）、`Memory Training`（内存训练）与 `XE Ratio Limit`（XE 倍频限制）隐藏子菜单。
   - 在 `Memory Configuration` 内保留原版 `Memory Map` 的同时，新增直达 **`Memory Timings & Voltage Override` (`0x0081`)** 入口，可在 BIOS 中直接调节内存命令率 (1N/2N/3N)、主时序 (`tCL`/`tRCD`/`tRP`/`tRAS`)、副时序与内存电压；同步修正 `$SPF` (`FE612B72`) 内全部 `2,113` 处后移的 `Platform` 控件 IFR 偏移（`+15` 字节）。
   - **`SnowMod-EV3-V2` 修复记录**：同步修复 `$SPF + 0x75E54` 处 `Platform` FormSet 包长度（`206978 → 206993`，`+15`）、`A134C001` 小端序 `DEPEX`、清理无效 PAD GUID、`FV_MAIN` `17088572` 16 字节对齐及活跃 NVRAM 尾节点全同步。
7. **四重默认存储全同步（含原厂活跃链表尾节点 & 稳定性预设）**
   - 同步更新 `FV_NVRAM StdDefaults`（含活跃 NVRAM 链表尾节点 `Setup @0x80AB07` / `IntelSetup @0x810D74`）、`9221315B`、`FE612B72 ($SPF)` 与 `Setup`/`Platform` IFR 默认选项标志：
     - 甜点默认版：`Above 4G Decoding = Enabled`（联动开启原生 ReBAR）、`CSM Support = Disabled`、`Storage / Video / Other PCI OpROM = UEFI`、`ACPI Sleep State = Suspend Disabled`、`OverClocking Feature = Enabled`、`Overclocking Lock = Disable`、`CPU C State = Enable`、`Package C State limit = C2 state`、`CPU C3 report = Disable`、`CPU C6 report = Disable`、`PCH DMI ASPM = Disabled`、`PCIe Root Port 1~8 L1 Substates = Disabled`、`MemTest = Disable`、`Command Timing = Auto`。
     - 原版默认版（`EV3ZH_DEF_*`）：四重默认存储全量恢复为原厂默认设置（默认开启 CSM、关闭 Above 4G/ReBAR 等），完整保留上述全部魔改功能。
8. **致谢**
   - 感谢 [e5450.com](https://e5450.com/socket-2011-3/plexhd-x99/) 收录并提供 `ZX-99EV3` 全系列原厂固件与硬件资料。
   - 延续本仓库 [SnowMod-X99BIOS](https://github.com/snow930/SnowMod-X99BIOS) 的中英对照与批注汉化、字体嵌入、鸡血驱动与原生 ReBAR 移植标准构建规范。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Koenao-X99-EV3/
├─ EV3ZH_8M.bin                         # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ EV3ZH_DEF_8M.bin                     # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ EV3ZH.ROM                            # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ EV3ZH_DEF.ROM                        # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_EV3_BIOS_ONLY.bat      # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区
├─ FLASH_WINDOWS_EV3_FULL.bat           # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_EV3.bat / X_EV3_NOBACKUP.bat       # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
└─ bak/
   └─ ZX-99EV3_V1.51.rom                # 原厂 ZX-99EV3 V1.51 16MB 底包（A9EV3403）
```

| 文件 | 大小 | 说明 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| [`bak/ZX-99EV3_V1.51.rom`](bak/ZX-99EV3_V1.51.rom) | `16,777,216` 字节 (`16MB`) | 原厂 `ZX-99EV3 V1.51` 16MB 底包备份（`A9EV3403`） | `a7030e1c38acf8245fcc83eb81bfcaa6` | `375734107e30855a40ab459a4d63aeda12cb10788d9ebc22f7767f0487a6d756` |
| `EV3ZH.ROM` | `16,777,216` 字节 (`16MB`) | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `20f1b93ec532b58c96c8c742b86845c6` | `ac7b4aa9a22245a1b761b7d82d24b34a0b06e97c3599e5753f76c574926e17bd` |
| `EV3ZH_DEF.ROM` | `16,777,216` 字节 (`16MB`) | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `c1b6e3383c6b70cfe959b5994d478f67` | `6b968b1343757640bae5c844caff10c7c66cd43d566fea1607123edb63555dbc` |
| `EV3ZH_8M.bin` | `8,388,608` 字节 (`8MB`) | 魔改 8MB 纯 BIOS 区（`0x800000..0xFFFFFF`，Windows 下 FPT `-bios` 推荐） | `18d22cdf3714cc4e431438ea19886afa` | `d288873c719bfab6e86df71aa61ee6ef0ab06716d7e6a923807589a0da3c291c` |
| `EV3ZH_DEF_8M.bin` | `8,388,608` 字节 (`8MB`) | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `2a0d695d7bf3f371f0d80c97307daef2` | `44f84451ea13d0b2831891fcd822048d5433d545c60f966b43f93ee4be9a3000` |

</details>
