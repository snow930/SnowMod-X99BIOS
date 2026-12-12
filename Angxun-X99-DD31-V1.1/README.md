# 昂迅 X99-DD31 V1.1 双路（定制版 BIOS）

> **适用主板**：昂迅 X99-DD31 V1.1 双路（16 MB SPI Flash） ｜ **验证状态**：✅ 社区已实测
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/X99-DD31-flash-kit.zip)

基于昂迅官网 **X99-DD31 V1.1** 官方“高跑分互刷”版 BIOS [`bak/X9D31005.bin`](bak/X9D31005.bin)（`2026-01-23`），按 [X99-TF V3R 魔改版](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) 体系深度定制，完整保留原厂 IFD/ME、高跑分原厂调校参数、开机 LOGO 与 TPM 1.2/2.0 协议栈；已由社区网友在**双路 E5-2696 v3** 实机验证通过（双路全核 3.6 GHz + `-70 mV` 负压稳定生效）。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；嵌入同源 `SimSun 16px` 点阵字库，全固件 0 缺字。
- **双路全动态 E5 v3 鸡血 + IA/CLR 独立负压**：内置 `A134C001` 主引擎与 `Dd31MpAll` 双路伴随驱动，插双颗 CPU 时自动同步两路核心睿频、功耗墙与 IA/CLR 独立负压（`20–110 mV`）；单路自动跳过远端同步，插 E5 v4 自动保留调压并跳过倍频解锁。
- **官方原生 Resizable BAR**：原厂 `PciBus` 已原生支持 ReBAR，固件内默认启用 `Above 4G` 与 `Resizable BAR` 并关闭 `CSM`，无需运行 `ReBarState.exe`，清 CMOS 后依然有效。
- **开箱即用稳定性调优**：默认开启超频总开关、默认负压 `0 mV` 零风险起步，封装 C 状态默认设为 `C2` 并关闭 `C3/C6` 防止低负载掉压冻屏，同时解锁隐藏超频与内存菜单；另附原版默认版镜像兼容无 GOP 老显卡。
- **Win11 24H2/25H2 微码安全旁路**：配套 `WIN11_MCUPDATE_TOGGLE.bat`，采用微软原厂 WHQL 签名文件占位替代，避免直接删文件引发的开机修复循环。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **核对主板型号与硬件规格**：请务必确认主板为 **昂迅 X99-DD31 V1.1 双路（16 MB SPI Flash）** 后再刷写，切勿跨不同版型盲刷。
> 2. **刷机时按显卡选择 `[1]` 或 `[2]`**：运行刷写脚本时会提示选择版本——主流支持 UEFI GOP 的显卡 + GPT 系统盘请选 **`[1]` 甜点默认版**（`DD31ZH_8M.bin`，默认关 CSM、直接开原生 ReBAR，已统一升级至 **`SnowMod v5.1`**，搭载 `A134C001` v5.1 + [`src/Dd31MpAll.efi`](src/Dd31MpAll.efi) + `A134S3Pei`，支持 IA/CLR/SA 三路 `5–110 mV` 负压、`PL1/PL2 = Auto` 按出厂熔丝 TDP 运行与 S3 唤醒保活）；若使用老显卡、矿卡、无 GOP 显卡或不确定兼容性，请先选 **`[2]` 原版默认版**（`DD31ZH_DEF_8M.bin`，保留全部魔改功能但保持原厂默认开启 CSM，确保先安全点亮画面）。
> 3. **优先仅刷 8 MB BIOS 区**：推荐优先运行 **`FLASH_WINDOWS_DD31_BIOS_ONLY.bat`**（自动备份原片至 `BACKUP_BIOS_PRE_DD31.BIN`），不动主板原厂 IFD/ME 与网卡 MAC，风险更低、也方便随时回退。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）

1. 将解压后的 `Angxun-X99-DD31-V1.1` 文件夹放到**纯英文短路径**下（例如 `D:\DD31\`）。
2. 右键 **`FLASH_WINDOWS_DD31_BIOS_ONLY.bat`** → **以管理员身份运行**（脚本会自动备份 `BACKUP_BIOS_PRE_DD31.BIN`）。
3. 按提示输入 **`1`**（甜点默认版 `DD31ZH_8M.bin`）或 **`2`**（原版默认版 `DD31ZH_DEF_8M.bin`），FPT 提示确认时按 **`Y`** 等待完成即可。

> **备用方式**：如需写入完整 16 MB 镜像，可运行 **`FLASH_WINDOWS_DD31_FULL.bat`** 刷入 `DD31ZH.ROM`；DOS 下可将文件复制到 FreeDOS U 盘根目录后运行 **`X_DD31.bat`** 并按 `Y`。

### 第 2 步：清 CMOS & 按需调降压

1. 刷写完成后关机断电清一次 CMOS，或重启进 BIOS 加载 **优化默认值（Load Optimized Defaults）** 并保存重启。
2. 此时 `超频功能总开关`、`大于 4G 地址解码`、`Resizable BAR 支持`、`CSM 关闭`、`封装 C2 限制 / C3 关闭 / C6 关闭` 均已默认生效，默认负压为 `0 mV`（可先稳妥进入系统后再微调）。
3. 按需进入 **`Intel 平台设置 → 超频设置`** 调整降压与倍频（双路主板下只需在菜单里调一次，[`Dd31MpAll`](src/README.md) 会在每次开机时自动将相同设置同步至两颗 CPU）：

| BIOS 菜单路径（`Intel 平台设置 → 超频设置`） | 推荐值 | 说明 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 动态鸡血与调压总开关；设为 `禁用` 可一键跳过全部修改 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；长时满载降温可按需手动限频 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 建议从 `-50 mV` 起步做烤机稳定性测试（有效范围 `20–110 mV`，`5 mV` 步进） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` 或 `29`（默认 `0` = 自动上限） | 高负载下退 1~2 档可显著提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 建议避免缓存降压过深报 WHEA（有效范围 `20–110 mV`，`5 mV` 步进） |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅负压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> 调节电压时，**`偏移符号` 必须选择 `[-]`**！本固件仅处理负压，选 `[+]` 会被直接忽略（不会加压，也不会生效）。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第 3 步：开启 Win11 微码开关（仅 E5 v3 鸡血需要）

> 若你使用的是 **E5 v4 处理器**，无需运行微码旁路脚本，可跳过此步直接进系统验证。

1. 进入 Windows 后，右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`**，按 **`Y`** 启用微软签名微码旁路（**切勿手动直接删除 `System32\mcupdate_GenuineIntel.dll`**）。
2. 重启电脑，打开 **HWiNFO / CPU-Z / GPU-Z** 确认双路全核睿频、IA/CLR 负压与 Resizable BAR 均已生效（无需运行 `ReBarState.exe`）。

---

## ❓ 常见问题与回退

- **Q：刷完后黑屏、进不去系统或一直进 BIOS 怎么办？**
  - 请先关机断电清一次 CMOS。
  - 若使用老显卡 / 矿卡 / 无 GOP 显卡导致关 CSM 后黑屏，请重刷并选择 **`[2]` 原版默认版**（`DD31ZH_DEF_8M.bin`），它默认保持 CSM 开启以便安全亮机。
  - 若进不了 Windows 而是回到 BIOS，通常是因为原系统盘为 **MBR 分区**而甜点版默认关闭了 CSM：可在 BIOS 中临时重新开启 CSM，或将系统盘无损转为 GPT 分区。
- **Q：进系统后 GPU-Z 里 Resizable BAR 仍然显示 `Disabled` 怎么办？**
  - 请确认显卡与驱动支持 ReBAR（如 RTX 30/40、RX 6000/7000、Intel Arc 等），且系统为纯 UEFI 引导（`CSM` 已关闭、系统盘为 GPT 分区）。
  - 检查 BIOS 中 `大于 4G 地址解码` 与 `Resizable BAR 支持` 均为 `启用`；本版为原生 ReBAR，无需且不要再运行 `ReBarState.exe`。
- **Q：怎么回退到刷机前或官方原厂底包？**
  - **回退到刷机前备份（推荐）**：以管理员身份打开命令行进入套件目录，使用自动生成的备份文件执行 `fptw64.exe -f BACKUP_BIOS_PRE_DD31.BIN -bios`。
  - **回退到官方原厂底包**：将 [`bak/X9D31005.bin`](bak/X9D31005.bin) 复制到套件根目录并执行 `fptw64.exe -f X9D31005.bin`。
  - **还原 Win11 原版 Intel 微码**：再次运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可一键无损恢复。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于昂迅官网 **X99-DD31 V1.1** 官方“高跑分互刷”版 BIOS `X9D31005.bin`（`X99DD31V1.1_005_高跑分互刷_2026-1-23`，`$FID = X9D31005`，SMBIOS `INTEL / X99-DD31 / V1.1 / MB-202601232026`，构建日期 `01/23/2026`，来源：<http://angxunmb.com/web/userfiles/download/X99DD31V1.1_005_-E9-AB-98-E8-B7-91-E5-88-86-E4-BA-92-E5-88-B7_2026-1-23.rar>），按 [X99-TF V3R 魔改版](../Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md) 体系深度定制，完整保留原厂 IFD/ME、SMBIOS/DMI、开机 LOGO、高跑分原厂调校参数、TPM 1.2/2.0 协议栈及原生 `PciBus` Resizable BAR。

1. **原厂基底 + 完整保留高跑分硬件配置与 DMI/IFD/ME**：
   - `DD31ZH.ROM` 前 8 MB（Flash Descriptor / IFD + Intel ME）与官网原版 `X9D31005.bin` 逐字节一致；
   - 后 8 MB BIOS 区完整保留原厂 `DAF4BF89` SMBIOS 静态数据（`INTEL / X99-DD31 / V1.1 / MB-202601232026`）、`Logo.bmp`、TPM 1.2 / 2.0 协议栈、原版高跑分内存/PCIe 默认参数及全部原厂 UEFI 驱动，并随附官方原版 `fparts.txt`（9,413 字节）。
2. **中英对照与批注菜单 + 同源 16px 点阵字库**：
   - 基于原厂英文 `AMITSE`（169 条，含 `<F7>` 启动菜单热键提示）、`Setup`（975 条）与 `Platform`（5,721 条）完整汉化，右栏帮助首行置顶 `[Original English Name]` 英文原名对照，并在关键超频、调压、C-State、Above 4G、ReBAR 与 CSM 选项中补充 `[本固件]` 实际生效说明；
   - 在保留原厂 `AMITSE` 执行代码的前提下嵌入同源 `SimSun 16px` 1bpp 点阵字库（`103` 窄 + `811` 宽，共 `914` 字形），经校验覆盖全部 3 个模块全部词条，**全固件 0 缺字**。
3. **`A134C001` + `Dd31MpAll` 双路全动态菜单联动鸡血与 IA/CLR 独立负压引擎**：
   - 精准匹配 X99-DD31 专属 `IntelSetup` 结构体（`DataSize = 0x17EC`、`OverClocking Feature = 0x163F`、`Core Max OC Ratio = 0x1661`、`Core Voltage Offset = 0x1665/0x1667`、`CLR Max OC Ratio = 0x169C`、`CLR Voltage Offset = 0x16A0/0x16A2`、`CLR Min Ratio = 0x17C8`），主引擎注入至 `FV_MAIN`（GUID `A134C001-0001-4C34-9A00-000000000001`，8M `0x3D4218`），并内置双路同步伴随驱动 `Dd31MpAll`（GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`，同位于 `FV_MAIN` 8M `0x3D4E50`，包含 `0x13 DXE_DEPEX`、无尾填充精确 `FFS.Size` 及低基址可重定位 `PE32`，在 DXE 阶段 `A134C001` 之后、`ExitPmAuth` 锁死之前通过 `EFI_MP_SERVICES_PROTOCOL` 自动识别双路物理插槽，单路自动跳过、双路同步执行 Socket 1 的 `MSR 0x150` FIVR 负压邮箱指令及全核睿频/Ring/功耗墙/`OC_LOCK`）；源码见 [`src/`](src/README.md)；
   - **注意本固件的 MP Services GUID 与 EDK2 上游不同**：本固件使用 `{3FDDA605-A76E-4F46-AD29-12F4531B3D08}`（`CpuDxe` 的 DEPEX 依赖它，全片 7 处），而非 EDK2 的 `…3B3C08`（全片 0 处）。驱动采用双 GUID 探测（先 `…3D08` 后回退 `…3C08`），只硬编码 `…3C08` 会导致 `LocateProtocol` 返回 `EFI_NOT_FOUND` 而静默退出；
   - **诊断变量**：驱动每次运行会写 NV 变量 `Dd31Dig`（1 字节）与 `Dd31Log`（96 字节硬件 MSR 前后对照遥测），`Dd31Dig = 0x11` 表示双路均已同步成功，其余状态值见 [`src/README.md`](src/README.md)；
   - **总闸门**：绑定 `超频功能总开关`（`OverClocking Feature`，`0x163F`，已默认 `启用`），设为 `禁用` 即可一键跳过全部调压与鸡血修改；
   - **IA / CLR 独立负压**：动态读取核心与环形总线偏移设置，独立写入 `MSR 0x150` Plane 0 / Plane 2（仅处理负偏移 `20–110 mV`，`5 mV` 步进，默认 `0 mV` 零风险）；
   - **SDM 标准硬件自检**：严格按 `wrmsr(0x8B, 0) → cpuid(1) → rdmsr(0x8B)` 检测，仅当 `CPUID == 0x306F2` 且 `MSR 0x8B == 0` 时执行 Haswell-EP 全核睿频解锁；更换 E5 v4 等带微码 CPU 时自动跳过倍频解锁，仅保留动态调压；
   - **全核与 Ring 倍频联动 + 智能功耗墙放宽 (`MSR 0x610`)**：自动识别硬件熔丝最高单核睿频与最大 Ring 倍频，支持 `Core Max OC Ratio` / `CLR Max OC Ratio` / `CLR Min Ratio` 动态联动，未锁定时自动将默认 TDP 平滑放宽至 `PL1 = 220W / PL2 = 250W`（同时保留更高的手动设置或锁定限制）；最后置位 `MSR 0x194` bit 20 (`OC_LOCK`)。
4. **解锁隐藏超频与内存菜单（`Platform` IFR）**：
   - 解除 Xeon E5 非 K 处理器下对 **`超频设置`（`OverClocking Feature`，Form `0x03F0`）** 的 `SUPPRESS_IF` 隐藏限制，确保至强处理器可直接进入核心/环形总线倍频与调压菜单；
   - 同步解除 **`页面策略 / 内存训练`（`Page Policy / Memory Training`）** 与 **`XE 倍频限制`（`XE Ratio Limit`）** 的隐藏限制。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插）**：
   - 从 `FV_BB` 微码区（`17088572`）与 FIT 表（`0xFFD90000`）中**仅彻底移除 `0x000306F2` rev `0x0000003D`**（Haswell-EP 正式版微码），完整保留 `0x000306F1`（`0x80000013`）、`0x000406F0`（`0x00000014`）、**`0x000406F1` rev `0x0B000038`（Broadwell-EP E5 v4 正式版）** 及 `MPDT` 尾表。
6. **官方原生 Resizable BAR（免 `ReBarDxe` 与 `ReBarState.exe`）**：
   - 经逐字节比对核验，原厂 `PciBus`（`3C1DE39F`，MD5 `ba7f04274d6e581953dca896c52339bb`）原生内置 PCIe Extended Capability `0x15` Resizable BAR 引擎（联动 `Setup[0x0048] Above 4G Decoding` 与 `Setup[0x0049] Re-Size BAR Support`）；
   - 已将 `大于 4G 地址解码`、`Resizable BAR 支持` 默认设为 **`启用`**、`CSM 兼容支持` 默认设为 **`禁用`**，清 CMOS 后开箱生效，**无需再运行 `ReBarState.exe`**。
7. **四处开箱即用默认值全同步**（`FV_NVRAM (StdDefaults)`、`9221315B`、`FE612B72 ($SPF)` 及 `Setup`/`Platform` IFR）：
   - `OverClocking Feature = Enabled`（`0x163F = 1`）、`Overclocking Lock = Disable`（`0x13FD = 1`）
   - `CPU C State = Enable`（`0x0069 = 1`）、`Package C State limit = C2 state`（`0x006C = 1`）、`CPU C3 report = Disable`（`0x006D = 0`）、`CPU C6 report = Disable`（`0x006E = 0`）
   - `Above 4G Decoding = Enabled`（`0x0048 = 1`）、`Re-Size BAR Support = Enabled`（`0x0049 = 1`）、`CSM Support = Disabled`（`0x0075 = 0`）
   - `ACPI Sleep State (S3) = Disabled`（`0x002A = 0`）
8. **原版默认版（`DD31ZH_DEF_8M.bin` / `DD31ZH_DEF.ROM`）**：
   - 完整保留全部魔改功能（中英对照与批注界面 + SimSun 16px 字库、`A134C001`/双路调压、微码精简、原生 ReBAR、隐藏菜单解锁与品牌印记），同时将四重默认存储**全量恢复为原厂默认设置**（默认开启 CSM、关闭 Above 4G/ReBAR 等），专为**关闭 CSM 后无法显示的老显卡 / 无 GOP 显卡**提供开箱兼容。
9. **Windows 11 24H2 / 25H2 微软签名级微码安全旁路 (`WIN11_MCUPDATE_TOGGLE.bat`)**：
   - 原位使用微软原生 WHQL 签名的 `mcupdate_AuthenticAMD.dll` 占位替代 `mcupdate_GenuineIntel.dll`（自动双备份并恢复 `TrustedInstaller` 权限），避免直接删/改名导致的开机修复循环。

### 社区实机验证案例

以下为社区用户实机刷写后的典型双路配置与实测结果（感谢 B站 `@隔壁小点` 协助反馈与全程复测）：

| 项目 | 实机情况 |
|---|---|
| 主板与镜像 | 昂迅 **X99-DD31 V1.1**，`DD31ZH.ROM` / `DD31ZH_8M.bin`（`2bd3fe4` 版 `Dd31MpAll`） |
| 处理器配置 | **双路 Intel Xeon E5-2696 v3**，BIOS 关闭 3 个核心（单颗 15C/30T，双路共 30C/60T） |
| 降压设置 | 负压 `-70 mV` |
| 系统与负载 | Proxmox VE，`stress-ng --cpu 30 --taskset 0-29 --timeout 20s` + `turbostat` |
| 固件诊断状态 | `dmpstore -guid 425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E` → `Dd31Dig = 0x11`（双路均完成同步） |
| **Socket 0 实测** | CPU 0–14 / 30–44 满载 `Bzy_MHz` 约 **`3,472–3,497 MHz`**，封装温度 `PkgTmp 58°C` |
| **Socket 1 实测** | CPU 15–29 / 45–59 满载 `Bzy_MHz` 约 **`3,549–3,599 MHz`（稳定跑满 3.6 GHz）**，封装温度 `PkgTmp 54°C` |

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Angxun-X99-DD31-V1.1/
├─ DD31ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ DD31ZH_DEF_8M.bin                   # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ DD31ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ DD31ZH_DEF.ROM                      # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_DD31_BIOS_ONLY.bat    # Windows 首选：自动提权 + 备份 + 仅刷 8MB BIOS 区
├─ FLASH_WINDOWS_DD31_FULL.bat         # Windows 备用：自动提权 + 备份 + 16MB 整片刷写
├─ X_DD31.bat / X_DD31_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat           # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                           # 本说明文档
└─ bak/
   └─ X9D31005.bin                     # 官方原厂 X99-DD31 V1.1 (2026-01-23) 底包备份（16MB）
```

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`DD31ZH_8M.bin`** | 8,388,608 | `a501e5c86d0cbdb25055e1de0081123a` | `f825e1da884409aac24345e60fd83f23ab6e54110fa4a453f079dfc77fd23516` |
| **`DD31ZH_DEF_8M.bin`** | 8,388,608 | `9ba4880ca8e42e2f1c3eea0da275d70f` | `0075285c9d8574d12fbdbf2a55c719dcea2ae3070c1afc268a0c3b82c8db1829` |
| **`DD31ZH.ROM`** | 16,777,216 | `33a4d2e479810a4137336c9892865ce7` | `856fe5fe6705e90af6d0f6a66f1bc56787953b9545bed7e21560222413354bbb` |
| **`DD31ZH_DEF.ROM`** | 16,777,216 | `c549ed9486b0cd0737b53cb14724bc70` | `08034fda5c0dc01a481218bb76a1c52f86f4ada1e54a69d13472d83890fd1660` |
| [`bak/X9D31005.bin`](bak/X9D31005.bin) | 16,777,216 | `5782d68006bc1cf2a19d79864dd55338` | `f1ce7916baea89fed55af963fe91571c1d1ab38e18a971051067e12c6498fa5b` |

</details>
