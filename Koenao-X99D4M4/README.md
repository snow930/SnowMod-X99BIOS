# 科脑 KOENAO X99D4M4（定制版 BIOS）

> **适用主板**：科脑 KOENAO X99D4M4（`ZX-X99D4M4 V1.13` / `$FID: X99M4004`，16 MB SPI Flash）
> **验证状态**：⚠️ 暂未实机测试（已完成完整固件结构、校验和、字库、`$SPF`/NVAR 默认值与指令级重定位静态校验，尚待实机上电反馈）
> **快速入口**：[📦 下载整合刷写包（Release Zip）](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip) · [📄 官方原厂底包备份](bak/X99D4M4.ROM)

本定制版 BIOS 基于 e5450.com 收录的 **KOENAO (科脑) X99D4M4 (`ZX-X99D4M4 V1.13`, `$FID: X99M4004`, Build `10/30/2023`)** 原厂 16 MB 底包 [`bak/X99D4M4.ROM`](bak/X99D4M4.ROM) 制作，实现**中英对照与批注菜单、E5 v3 全核鸡血与核/环/SA 三路独立降压（`A134C001` v5）、原生 Resizable BAR 开箱启用以及隐藏超频与内存时序菜单全解锁**，同时完整保留原厂 IFD/ME 与板载驱动。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `SimSun 16px` 点阵字库，0 缺失字形。
- **E5 v3 全核鸡血 + 核/环/SA 降压直调**：注入 `A134C001` v5 DXE 驱动（保留原厂未改动的 `PpmInitialize`），自动应用 BIOS 中设置的 Core / Ring / SA 三路负压（`5–110 mV`）与最高/最低倍频并同步 IFR PL1/PL2 及 PCU CSR 功耗墙，在 BIOS 界面直接调校无需反复重刷。
- **原生 Resizable BAR 开箱即用（无需 `ReBarState.exe`）**：保留原厂已原生内置 Resizable BAR 枚举逻辑的 `PciBus` 模块，甜点版默认已开启 `Above 4G` 与 `Re-Size BAR Support` 并关闭 `CSM`。
- **隐藏超频与 `0x0081` 内存时序全解锁**：开放超频总开关、页面策略、内存训练、XE 倍频限制等隐藏子菜单，并在 `Intel 平台设置 → 内存配置` 新增直达 **`内存时序与电压手动调节`** 菜单（进入后将 `DIMM 配置文件` 从 `禁用` 改为 `手动` 即可展开命令率、主副时序与内存电压调节）。
- **精准微码清理 & 电源稳态调优**：移除 `0x000306F2` 微码并保留 `MPDT` 与 E5 v4 `0x406F1` 支持，预设 C2 封装限制与关闭 ASPM / L1 Substates / S3 休眠，降低高负载降压掉驱动风险。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与硬件版本**：请务必确认主板为 **科脑 KOENAO X99D4M4（`ZX-X99D4M4 V1.13` / `X99M4004`，16 MB SPI Flash）**。本固件目前 **⚠️ 暂未实机测试**，刷写前务必保证供电稳定、勿在高负载下操作，并建议做好备份或准备编程器。
> 2. **按显卡新旧选择 `[1]` 甜点默认版或 `[2]` 原版默认版（`_DEF`）**：运行刷写脚本时需交互选择版本——**现代支持 UEFI GOP 的显卡请选 `[1]` 甜点默认版**（默认关闭 CSM、开启 Above 4G/ReBAR 与鸡血/C-State/ASPM 调优）；**老显卡 / 无 GOP 亮机卡请选 `[2]` 原版默认版（`D4M4ZH_DEF_8M.bin` / `D4M4ZH_DEF.ROM`）**，它会恢复默认开启 CSM、关闭 Above 4G/ReBAR 以防黑屏，同时完整保留中英对照与批注界面、鸡血调压、微码精简、原生 ReBAR 与菜单解锁等全部魔改功能。
> 3. **优先使用仅刷 8 MB BIOS 区脚本**：Windows 下强烈推荐优先运行 **`FLASH_WINDOWS_D4M4_BIOS_ONLY.bat`**，仅覆盖 8 MB BIOS 区域，完全不动主板原厂 IFD 与 Intel ME 分区，安全性最高。

---

## 🚀 三步刷写与上手

### 第一步：刷入固件
- **Windows 推荐方式（仅刷 8 MB BIOS 区）**：将整个 `Koenao-X99D4M4` 文件夹解压到**纯英文路径**（例如 `D:\Koenao-X99D4M4`），右键 **`FLASH_WINDOWS_D4M4_BIOS_ONLY.bat`** → **以管理员身份运行**。按提示选择 `[1]` 或 `[2]` 后，脚本会自动备份当前 8 MB BIOS 区为 **`BACKUP_BIOS_PRE_D4M4.BIN`**，写入固件（当 FPT 询问确认时按 **`Y`**）。
- **其他刷写方式**：如需写入 16 MB 完整镜像，可运行 **`FLASH_WINDOWS_D4M4_FULL.bat`**（备份 `BACKUP_PRE_D4M4.BIN` 并刷入 `D4M4ZH.ROM`）；DOS 下可将文件复制到 FAT32 DOS 启动 U 盘，引导后执行 `X_D4M4.bat`（或已自行留存备份时使用 `X_D4M4_NOBACKUP.bat`）。

### 第二步：清 CMOS 并按需调节降压 / 倍频
1. 刷写完成后关机断电清 CMOS（或进 BIOS 按 **`F3`** 加载优化默认值 + **`F4`** 保存退出）。
2. 此时超频总开关、原生 ReBAR（`Above 4G` / `Re-Size BAR`）、纯 UEFI 与 C2 封装限制均已默认生效，可在 BIOS 内直接按需调校。
3. 进入 **`Intel 平台设置 → 超频设置`** 参考下表微调（如 `-20/-45/-70 mV` 等逐步测试稳定性）：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 通俗说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 开启 E5 v3 动态全核鸡血与核/环调压 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | 解锁全核最高睿频；长时满载需降温可手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `45` ~ `70` / `[-]` | 建议从 `-45 mV` / `-50 mV` 起步烤机测试 |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下适当降 1~2 档有助于稳定 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / `[-]` | 避免缓存降压过深报 WHEA 错 |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / `[-]` | 支持 `5–110 mV`（`5 mV` 步进），运行前自动探测 `0x80000310` |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调整电压偏移时，下方`偏移符号`必须选择 `[-]`（负压降压）！填写 `[+]` 无效。**

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Windows 11 微码安全旁路
- Windows 11/10 用户如因系统自带 `mcupdate_GenuineIntel.dll` 自动重刷 `306F2` 微码导致鸡血失效，请右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`Y`** 启用安全旁路（再次运行可查看状态或按 `R` 无损还原，**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
- 本版采用官方原生 `PciBus` Resizable BAR，**无需运行 `ReBarState.exe`**，进系统直接用 GPU-Z 查看 `Resizable BAR` 状态即可。

---

## ❓ 常见问题与回退

- **Q：进 BIOS 后找不到内存时序调节选项，或点进去只有频率没有 `tCL/tRP/tRCD/tRAS` 怎么办？**
  - 完整菜单路径为：**`Intel 平台设置 → 内存配置 → 内存时序与电压手动调节`**（位于顶部 `Intel 平台设置` 页签下，不在 `高级` 或 `超频设置` 内）。
  - 进入 `内存时序与电压手动调节` 后，默认只会显示 `DIMM 配置文件 [禁用]` 和 `内存频率 [自动]`；请先将第一行的 **`DIMM 配置文件` 从 `禁用` 改为 `手动`**，下方 `内存电压`、`命令时序 (1N/2N/3N)` 及 `CAS 延迟 (tCL)`、`tRP`、`tRCD`、`tRAS` 等主副时序选项才会展开显示。
- **Q：刷完开机黑屏、进不去系统或老显卡不显示怎么办？**
  - 甜点默认版默认关闭 `CSM` 并开启 `Above 4G` / `Re-Size BAR`，部分老显卡或无 UEFI GOP 固件的亮机卡无法在纯 UEFI 模式下亮屏。
  - 可清 CMOS 或暂换支持 UEFI 的显卡进 BIOS 开启 `CSM 兼容支持`；也可以重刷时直接选择 **`[2]` 原版默认版（`D4M4ZH_DEF_8M.bin` / `D4M4ZH_DEF.ROM`）**。
- **Q：进系统后 GPU-Z 显示 `Resizable BAR: Disabled` 怎么办？**
  - 请确认使用的是甜点默认版，并进入 BIOS 检查 `大于 4G 地址解码 (Above 4G Decoding)` 与 `Re-Size BAR Support` 均为 **`启用`**，且 `CSM 兼容支持` 为 **`禁用`**。
  - 同时确认显卡与驱动支持 Resizable BAR，且系统盘为 GPT 分区纯 UEFI 模式引导（本板无需运行 `ReBarState.exe`）。
- **Q：怎么回退到刷机前或官方原厂底包？**
  - **回退到刷机前备份**：以管理员身份在当前目录执行 `fptw64.exe -f BACKUP_BIOS_PRE_D4M4.BIN -bios` 即可还原 8 MB BIOS 区（若此前使用 `FULL` 脚本则备份为 `BACKUP_PRE_D4M4.BIN`）。
  - **回退到官方原厂底包**：将 [`bak/X99D4M4.ROM`](bak/X99D4M4.ROM) 复制到同级目录并执行 `fptw64.exe -f X99D4M4.ROM`（或配合 CH341A / XGecu 等编程器写入）。
  - **恢复 Windows 原版 Intel 微码**：再次以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 并按 **`R`** 即可无损还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂硬件基座完整保留**
   - 完整保留原厂 `0x000000..0x7FFFFF`（IFD + Intel ME）、板载 SMBIOS/DMI (`DAF4BF89`)、开机 Logo (`Logo.bmp`) 及原厂声卡/网卡/USB/芯片组驱动；仅重打包 `FV_MAIN` (`0x890000..0xD90000`) 与清理微码 (`FV_BB` + `FIT`)、更新默认配置 (`FV_NVRAM`)。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   - 完整汉化 `AMITSE` (`B1DA0ADF`)、`Setup` (`899407D7`)、`Platform` (`ABBCE13D`) 三大交互模块，保留 `[Original English Name]` 对照与 `[本固件]` 默认值说明。
   - 在 `AMITSE` 中嵌入从本仓库字体池提取的 **SimSun 16px 1bpp `SimpleFontPkg`**（`narrow=95`, `wide=791`），覆盖全部 `886` 个独立显示字符，**0 缺失字形**。
3. **动态全核睿频解锁（`A134C001` v5 E5 v3 鸡血 DXE 驱动）**
   - 针对本板 `Platform` `IntelSetup` 变量结构（总长 **`0x17CA`** 字节，对应 `OverClocking Feature @0x161E`、`PL1/PL2 @0x13B5/0x13BC`、`Core Max OC Ratio @0x1640`、`Core Voltage Offset @0x1644`/`Prefix @0x1646`、`CLR Max OC Ratio @0x167B`、`CLR Voltage Offset @0x167F`/`Prefix @0x1681`、`SA Voltage Offset @0x1684`/`Prefix @0x1686`、`CLR Min Ratio @0x17A6`）重定位并注入 `A134C001-0001-4C34-9A00-000000000001` v5 DXE 驱动（保留原厂未改动的 `PpmInitialize`）。
   - 当识别到 `0x306F2`（Haswell-EP E5 v3）且开启 `OverClocking Feature` 时，自动应用 BIOS 中设定的 IA / CLR / SA 三路负压（`5–110 mV`，Domain 3 先以 `0x80000310` 探测）、IFR PL1/PL2 + PCU CSR `0x0A0040E8/EC` 功耗墙及最高/最低倍频限制，可在 BIOS 界面直接修改，无需重新刷写 BIOS。
4. **微码清理与兼容性保留**
   - 从 `FV_BB` 微码区 (`17088572`, `0xEC0320..0xEC8B20`) 与 `FIT[5]` (`0xD90050`) 移除 Haswell-EP `0x000306F2 rev 0x00000043` 微码（完整保留末尾 `MPDT` 结构），使 E5 v3 动态鸡血可直接生效。
   - 保留 `0x000406F1 rev 0x0B000036`（Broadwell-EP E5 v4 正常支持）、`0x000406F0`、`0x000306F0`、`0x000306F1`。
5. **原生 Resizable BAR 开箱即用（无需 ReBarState）**
   - 本板原厂 `PciBus` (`3C1DE39F`) 已原生内置 PCIe Extended Cap `0x15` (Resizable BAR) 枚举逻辑，并直接绑定 `Setup[0x001D]` (`Above 4G Decoding`) 与 `Setup[0x001E]` (`Re-Size BAR Support`)。
   - 本固件保持原厂原生 `PciBus` 不做第三方替换，无需注入 `ReBarDxe`，也**无需运行 `ReBarState.exe`**，默认即启用 `Above 4G Decoding`、`Re-Size BAR Support` 并默认禁用 `CSM Support`（纯 UEFI 引导）。
6. **隐藏超频与内存时序菜单全部解锁**
   - 解锁 `OverClocking Feature`（超频总开关）、`Page Policy`、`Memory Training` 与 `XE Ratio Limit` 隐藏子菜单。
   - 在 `Memory Configuration` (`0x0004`) 内保留原版 `Memory Map` (`0x008A`) 的同时，新增直达 **`Memory Timings & Voltage Override` (`0x0081`)** 入口，可在 BIOS 中直接调节内存命令率 (1N/2N/3N)、主时序 (`tCL`/`tRCD`/`tRP`/`tRAS`)、副时序与内存电压（进入该菜单后需先将 **`DIMM 配置文件`** 从 `禁用` 改为 `手动` 才会展开各项时序与电压选项）；同步修正 `$SPF` (`FE612B72`) 内全部 `2,111` 处后移的 `Platform` 控件 IFR 偏移（`+15` 字节）及 `$SPF + 0x762A4` 处的 `Platform` FormSet 包长度（`0x32882 → 0x32891`）。
   - **`SnowMod-D4M4-V2` 修复记录**：修复 `$SPF + 0x762A4` 长度未同步导致无法进 BIOS 设置、恢复原厂未改动 `PpmInitialize` 并清除错误 `00000000` PAD 填充、修复 `FV[2]` 内 `17088572` 16 字节对齐与 `A134C001` 小端序 `DEPEX`。
7. **四重默认存储全同步（含电源管理稳定性预设）**
   - 同步更新 `FV_NVRAM StdDefaults`、`9221315B`、`FE612B72 ($SPF)` 与 `Setup`/`Platform` IFR 默认选项标志：
     - 甜点默认版：`Above 4G Decoding = Enabled`、`Re-Size BAR Support = Enabled`、`CSM Support = Disabled`、`OverClocking Feature = Enabled`、`Overclocking Lock = Disabled`、`Package C State limit = C2 state`、`CPU C3 report = Disabled`、`CPU C6 report = Disabled`、`PCH DMI ASPM = Disabled`、`PCIe ASPM / L1 Substates = Disabled`、`S3 Suspend = Disabled`（降低鸡血降压高负载或浅休眠掉驱动风险）。
     - 原版默认版（`D4M4ZH_DEF_*`）：四重默认存储全量恢复为原厂默认设置（默认开启 CSM、关闭 Above 4G/ReBAR 等），完整保留上述全部魔改功能。
8. **致谢**
   - 感谢 [e5450.com](https://e5450.com/socket-2011-3/envinda-x99d4m4/) 收录并提供该主板原厂固件与芯片规格资料。
   - 延续本仓库 [SnowMod-X99BIOS](https://github.com/snow930/SnowMod-X99BIOS) 的中英对照与批注汉化、字体嵌入与鸡血/原生 ReBAR 标准构建规范。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Koenao-X99D4M4/
├─ D4M4ZH_8M.bin                        # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ D4M4ZH_DEF_8M.bin                    # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ D4M4ZH.ROM                           # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ D4M4ZH_DEF.ROM                       # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_D4M4_BIOS_ONLY.bat     # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区
├─ FLASH_WINDOWS_D4M4_FULL.bat          # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_D4M4.bat / X_D4M4_NOBACKUP.bat     # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # 本说明文档
└─ bak/
   └─ X99D4M4.ROM                       # 官方/原厂 16MB 完整底包备份（X99M4004）
```

| 文件 | 大小 | 说明 | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| [`bak/X99D4M4.ROM`](bak/X99D4M4.ROM) | `16,777,216` 字节 (`16MB`) | 官方/原厂 16MB 完整底包备份（`X99M4004`） | `be54a67067be40407e3c471a7e393621` | `383d618828c9de9202b06f4d3247f1a583b6cc3a45ce16514092ddd2ba40d522` |
| `D4M4ZH.ROM` | `16,777,216` 字节 (`16MB`) | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `48ca3dbc72c21d0aa0c27147e633c7a5` | `d7c2302eb4c7cfcc2a731c58496d5ffda086fd1793bdbe11f529ca38f861700c` |
| `D4M4ZH_DEF.ROM` | `16,777,216` 字节 (`16MB`) | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `1c3f6454f3e85d22a63701281795a96b` | `145d14859458eec258b9071cdc5a0c82f4c9ead745f493c62fa8ea65208fb5d5` |
| `D4M4ZH_8M.bin` | `8,388,608` 字节 (`8MB`) | 魔改 8MB 纯 BIOS 区（`0x800000..0xFFFFFF`，Windows 下 FPT `-bios` 推荐） | `56345f60be08c4616cafb03e5474a7ca` | `14ef8c264e074621940ce2b2728457ea658de54c42cc869cd439c8ab76388a26` |
| `D4M4ZH_DEF_8M.bin` | `8,388,608` 字节 (`8MB`) | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `144745aaaae891d30733afe0e899e4b4` | `f3c22eecd7a2fcaccb5a782cf9e6e5acbfa1ce5112a0068e646d924cdff226c2` |

</details>
